"""หน้า /report — ผู้เล่นส่ง console.txt + อาการ ได้เลขคิว แล้วกลับมาเช็คคำตอบด้วยเลขคิว

GET  /report                       หน้าแจ้งปัญหา (หน้าตาอยู่ใน assets/report_page.html)
POST /api/report                   ส่งเรื่อง → {code, status, queue_pos, queue_total, answer?}
GET  /api/report/<code>            เช็คสถานะ / คำตอบ ด้วยเลขคิว (ไม่ต้องล็อกอิน)
GET  /api/report/admin/pending     (Bearer REPORT_ADMIN_TOKEN) เรื่องที่ยังรอตอบ พร้อม log ที่ตัดข้อมูลส่วนตัวแล้ว
POST /api/report/admin/answer      (Bearer REPORT_ADMIN_TOKEN) {code, answer, status?} ใส่คำตอบ

ด่านแรก: เทียบ log กับ known_errors.json (ของที่เคยเจอและแก้แล้ว) ถ้าตรงตอบสำเร็จรูปทันที ไม่เรียก AI
รูปแบบรายการ: [{"id": "...", "title": "...", "all": ["regex", ...], "answer": "ข้อความตอบ"}]
 - ตรงก็ต่อเมื่อ regex ใน "all" เจอครบทุกตัว (เจอบางส่วน = ไม่ตรง)
 - คำตอบต้องคนเขียนและตรวจแล้วเท่านั้น

ข้อมูลส่วนตัวใน log (SteamID, IP, ชื่อโฟลเดอร์ผู้ใช้, อีเมล) ถูกตัดทิ้งฝั่งเซิฟก่อนเก็บเสมอ
และเก็บเฉพาะบรรทัด error + บรรทัดรอบๆ ไม่เก็บทั้งไฟล์
"""
import hashlib
import os
import hmac
import json
import logging
import re
import secrets
import time
from collections import deque
from datetime import datetime, timezone
from pathlib import Path

from urllib.parse import urlsplit

from aiohttp import web

log = logging.getLogger("cookiecheetah.report")

PAGE_FILE = Path(__file__).resolve().parent / "assets" / "report_page.html"
KNOWN_FILE = Path(__file__).resolve().parent / "known_errors.json"

MAX_JSON = 160 * 1024        # ตัวเรื่อง (log ที่ตัดแล้วฝั่งเบราว์เซอร์ + ฟอร์ม)
MAX_CONSOLE_KEEP = 48 * 1024  # เก็บ log ที่ตัดแล้วไม่เกินนี้
MAX_ERR_LINES = 400
MAX_DETAILS = 2000
CODE_RE = re.compile(r"^ckt-\d{4}-[a-z2-9]{4}$")
TOPICS = {  # หัวข้อตรงกับหน้าเว็บ (TOPIC_FORMS)
    "cant-join": "เข้าเซิร์ฟไม่ได้ / ค้างหน้าโหลด",
    "crash": "เกมค้าง / เด้งหลุดระหว่างเล่น",
    "mod-bug": "ม็อดบั๊ก / ไอเทมหรือรถผิดปกติ",
    "other": "ปัญหาอื่นๆ / สอบถามแอดมิน",
}
SUBMIT_PER_HOUR = 5
SUBMIT_PER_DAY = 12
LOOKUP_PER_MIN = 40
SUBMIT_ALL_PER_HOUR = 120   # ทั้งเว็บรวมกัน
MAX_OPEN_PER_USER = 3       # เรื่องที่ยังรอตอบต่อคน

# ---------------------------------------------------------------- ตัดข้อมูลส่วนตัว + คัดเฉพาะบรรทัด error

_REDACT = (
    (re.compile(r"\b7656119\d{10}\b"), "[steamid]"),
    (re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}(?::\d{2,5})?\b"), "[ip]"),
    (re.compile(r"(?i)([A-Z]:[\\/]+Users[\\/]+)[^\\/\s\"']+"), r"\1[user]"),
    (re.compile(r"(/(?:Users|home)/)[^/\s\"']+"), r"\1[user]"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "[email]"),
)
_ERR_LINE = re.compile(
    r"(?i)\b(error|severe|exception|stack\s*trace|traceback|attempted index|luaerror|nullpointer|"
    r"java\.lang\.|zombie\.[a-z]+\.|callframe|failed to load|cannot find|not found|missing|"
    r"could not|mod .*(?:not|missing)|require)\b|ERROR:|SEVERE:|-----------------------------------------")
_CONTINUATION = re.compile(r"^\s+|^\s*at\s|^\s*function:|^\s*stack trace|^Callframe|^\s*\.\.\.")


def redact(text: str) -> str:
    for pattern, repl in _REDACT:
        text = pattern.sub(repl, text)
    return text


def extract_errors(text: str) -> tuple:
    """คืน (ข้อความที่คัดแล้ว ตัดข้อมูลส่วนตัวแล้ว, จำนวนบรรทัด error)"""
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    keep, hits, last = [], 0, -10
    for i, raw in enumerate(lines):
        line = raw.rstrip()
        if not line:
            continue
        if _ERR_LINE.search(line):
            hits += 1
            start = max(0, i - 1)  # บรรทัดก่อนหน้า 1 บรรทัดให้รู้บริบท
            for j in range(max(start, last + 1), i + 1):
                if lines[j].strip():
                    keep.append(lines[j].rstrip())
            last = i
        elif i - last <= 6 and _CONTINUATION.search(line):  # ท้าย stack trace
            keep.append(line)
            last = i
        if len(keep) >= MAX_ERR_LINES:
            break
    out = redact("\n".join(keep))[:MAX_CONSOLE_KEEP]
    return out, hits


def load_known() -> list:
    try:
        raw = json.loads(KNOWN_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    out = []
    for item in raw if isinstance(raw, list) else []:
        try:
            pats = [re.compile(p, re.I) for p in item["all"]]
            if pats and item.get("answer"):
                out.append({"id": str(item.get("id", "")), "title": str(item.get("title", "")),
                            "pats": pats, "answer": str(item["answer"])})
        except (KeyError, TypeError, re.error):
            log.warning("known_errors.json: รายการเสีย ข้ามไป: %r", item)
    return out


def match_known(console: str, known: list):
    """ตรงต่อเมื่อเจอครบทุก regex ของรายการนั้น — ไม่ตรงบางส่วนนับว่าไม่ตรง"""
    if not console:
        return None
    for item in known:
        if all(p.search(console) for p in item["pats"]):
            return item
    return None


# ---------------------------------------------------------------- เก็บข้อมูล

SCHEMA = """
CREATE TABLE IF NOT EXISTS reports(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT NOT NULL UNIQUE,
    topic TEXT NOT NULL,
    details TEXT NOT NULL,
    form TEXT NOT NULL DEFAULT '{}',
    console TEXT NOT NULL DEFAULT '',
    err_lines INTEGER NOT NULL DEFAULT 0,
    ip_hash TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'waiting',   -- waiting | working | answered
    answer TEXT NOT NULL DEFAULT '',
    answered_by TEXT NOT NULL DEFAULT '',
    auto_id TEXT NOT NULL DEFAULT '',          -- ไม่ว่าง = ตอบอัตโนมัติจาก known_errors.json
    created_at TEXT NOT NULL,
    answered_at TEXT
);
CREATE INDEX IF NOT EXISTS idx_reports_status ON reports(status, id);
"""
# เครื่องหมายว่า log มาจากเซิฟ Cookie: ชื่อม็อด/Workshop ID ที่ client พิมพ์ลง console.txt ตอนเข้าเซิฟเรา
# ต้องเจอ >= MARKERS_NEEDED ตัวที่ต่างกัน ปรับได้ด้วย env REPORT_MARKERS (คั่นด้วยจุลภาค) · ยืนยันรูปแบบบรรทัดจริงกับ console.txt ผู้เล่นก่อนเปิดใช้
DEFAULT_MARKERS = ["CookieServerPatch", "CookieMission", "CookieMastery", "CookieCheetahTiles",
                   "3834423124", "3819725271", "3851054388"]
MARKERS_NEEDED = 2


def cookie_markers() -> list:
    env = os.environ.get("REPORT_MARKERS", "").strip()
    return [m.strip() for m in env.split(",") if m.strip()] if env else list(DEFAULT_MARKERS)


STAGE = {"waiting": 1, "working": 2, "answered": 3}


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class ReportService:
    def __init__(self, conn, admin_token: str = "", notify=None, salt: str = "cc"):
        self.conn = conn
        self.admin_token = admin_token
        self.notify = notify  # async (report dict, console str) → None · ไม่บังคับ
        self.salt = salt
        self.presence_check = None   # callable(uid) → {"ok","online","name","left_min"} · None = ไม่ใช้ด่านเข้า-ออก
        self.presence_window = 15
        self._hits = {}
        with self.conn:
            self.conn.executescript(SCHEMA)
        for col in ("uid TEXT NOT NULL DEFAULT ''", "verified TEXT NOT NULL DEFAULT ''"):
            try:
                with self.conn:
                    self.conn.execute(f"ALTER TABLE reports ADD COLUMN {col}")
            except Exception:  # noqa: BLE001 — มีคอลัมน์อยู่แล้ว
                pass

    # --- helpers
    def _rows(self, sql, args=()):
        cur = self.conn.execute(sql, args)
        names = [d[0] for d in cur.description]
        return [dict(zip(names, r)) for r in cur.fetchall()]

    def _one(self, sql, args=()):
        rows = self._rows(sql, args)
        return rows[0] if rows else None

    def ip_hash(self, ip: str) -> str:
        return hashlib.sha256(f"{self.salt}|{ip}".encode()).hexdigest()[:16]

    def allow(self, kind: str, who: str, limit: int, window: int) -> bool:
        q = self._hits.setdefault((kind, who), deque())
        now = time.time()
        while q and now - q[0] > window:
            q.popleft()
        if len(q) >= limit:
            return False
        q.append(now)
        if len(self._hits) > 5000:  # กันโตไม่จำกัด
            self._hits = {k: v for k, v in self._hits.items() if v and now - v[-1] <= 86400}
        return True

    def _code(self) -> str:
        for _ in range(20):
            code = f"ckt-{secrets.randbelow(9000) + 1000}-" + "".join(
                secrets.choice("abcdefghjkmnpqrstuvwxyz23456789") for _ in range(4))
            if not self._one("SELECT 1 AS x FROM reports WHERE code=?", (code,)):
                return code
        raise RuntimeError("สร้างเลขคิวไม่ได้")

    def public_view(self, row: dict) -> dict:
        waiting = self._one("SELECT COUNT(*) AS n FROM reports WHERE status='waiting'")["n"]
        pos = 0
        if row["status"] == "waiting":
            pos = self._one("SELECT COUNT(*) AS n FROM reports WHERE status='waiting' AND id<=?", (row["id"],))["n"]
        elif row["status"] == "working":
            pos = 1
        return {
            "code": row["code"], "status": row["status"], "stage": STAGE.get(row["status"], 1),
            "queue_pos": pos, "queue_total": max(waiting, pos, 1), "topic": row["topic"],
            "topic_title": TOPICS.get(row["topic"], row["topic"]), "details": row["details"],
            "answer": row["answer"], "auto": bool(row["auto_id"]), "created_at": row["created_at"],
            "answered_at": row["answered_at"] or "", "err_lines": row["err_lines"],
        }

    # --- การทำงานหลัก
    def submit(self, data: dict, ip: str, uid: str = ""):
        """คืน (status_code, body)  uid = Discord id จาก session (ว่าง = ไม่บังคับล็อกอิน)"""
        who = self.ip_hash(ip)
        if not self.allow("sub-all", "*", SUBMIT_ALL_PER_HOUR, 3600):  # เพดานรวมทั้งเว็บ กันถล่มห้องทีมงาน
            return 429, {"ok": False, "error": "ตอนนี้มีคนส่งเรื่องเยอะมาก ลองใหม่ภายหลัง หรือเปิด ticket ในดิสคอร์ด"}
        if uid and self._one("SELECT COUNT(*) AS n FROM reports WHERE uid=? AND status IN ('waiting','working')", (uid,))["n"] >= MAX_OPEN_PER_USER:
            return 429, {"ok": False, "error": f"คุณมีเรื่องที่รอตอบอยู่แล้ว {MAX_OPEN_PER_USER} เรื่อง รอทีมงานตอบก่อนนะ"}
        if uid and not self.allow("sub-u", uid, SUBMIT_PER_DAY, 86400):
            return 429, {"ok": False, "error": "ส่งเรื่องถี่เกินไป ลองใหม่ภายหลัง (วันละไม่เกิน 12 เรื่อง)"}
        if not self.allow("sub-h", who, SUBMIT_PER_HOUR, 3600) or not self.allow("sub-d", who, SUBMIT_PER_DAY, 86400):
            return 429, {"ok": False, "error": "ส่งเรื่องถี่เกินไป ลองใหม่ภายหลัง (วันละไม่เกิน 12 เรื่อง)"}
        topic = str(data.get("topic") or "")
        if topic not in TOPICS:
            return 400, {"ok": False, "error": "หัวข้อไม่ถูกต้อง"}
        details = str(data.get("details") or "").strip()[:MAX_DETAILS]
        if len(details) < 8:
            return 400, {"ok": False, "error": "พิมพ์รายละเอียดอย่างน้อย 8 ตัวอักษร"}
        form = data.get("form") if isinstance(data.get("form"), dict) else {}
        clean_form = {}
        for k, v in list(form.items())[:12]:
            if isinstance(v, list):
                v = ", ".join(str(x) for x in v[:12])
            clean_form[str(k)[:40]] = redact(str(v))[:300]
        # เช็คว่า log มาจากเซิฟ Cookie: client ส่งบรรทัดหลักฐานมา เราตรวจกับรายการของเราเอง
        verified = ""
        if uid:
            ev = data.get("evidence") if isinstance(data.get("evidence"), list) else []
            blob = "\n".join(str(x)[:200] for x in ev[:20])
            found = sorted({m for m in cookie_markers() if m in blob})
            if len(found) < MARKERS_NEEDED and os.environ.get("REPORT_STRICT", "1") != "0":
                return 422, {"ok": False, "code": "not_cookie", "error":
                             "log ไฟล์นี้ดูเหมือนไม่ได้มาจากเซิฟ Cookie Cheetah ถ้าเล่นกับเราจริง ให้เปิดเกมแล้วเข้าเซิฟเราให้ถึงหน้าโหลด "
                             "จากนั้นปิดเกมแล้วส่ง console.txt ไฟล์ใหม่ หรือเปิด ticket ในดิสคอร์ดแทนได้"}
            verified = ",".join(found)
        raw_console = str(data.get("console") or "")[:MAX_CONSOLE_KEEP * 2]
        console, err_lines = extract_errors(raw_console)  # ตัดซ้ำฝั่งเซิฟเสมอ ไม่เชื่อฝั่งเบราว์เซอร์
        details = redact(details)
        code = self._code()
        known = match_known(console, load_known())
        status, answer, auto_id, answered_at = "waiting", "", "", None
        if known:
            status, answer, auto_id, answered_at = "answered", known["answer"], known["id"], _now()
        with self.conn:
            self.conn.execute(
                "INSERT INTO reports(code, topic, details, form, console, err_lines, ip_hash, status, answer, "
                "answered_by, auto_id, created_at, answered_at, uid, verified) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (code, topic, details, json.dumps(clean_form, ensure_ascii=False), console, err_lines, who,
                 status, answer, "auto" if known else "", auto_id, _now(), answered_at, uid, verified))
        row = self._one("SELECT * FROM reports WHERE code=?", (code,))
        body = {"ok": True, **self.public_view(row), "remaining_today": self.remaining(who)}
        return 200, body

    def remaining(self, who: str) -> int:
        q = self._hits.get(("sub-d", who), ())
        return max(0, SUBMIT_PER_DAY - len(q))

    def status(self, code: str, ip: str):
        if not self.allow("look", self.ip_hash(ip), LOOKUP_PER_MIN, 60):
            return 429, {"ok": False, "error": "เช็คถี่เกินไป รอสักครู่"}
        code = code.strip().lower()
        if not CODE_RE.match(code):
            return 404, {"ok": False, "error": "ไม่พบเลขคิวนี้"}
        row = self._one("SELECT * FROM reports WHERE code=?", (code,))
        if not row:
            return 404, {"ok": False, "error": "ไม่พบเลขคิวนี้"}
        return 200, {"ok": True, **self.public_view(row)}

    # --- ฝั่งทีมงาน
    def token_ok(self, header: str) -> bool:
        if not self.admin_token:
            return False
        got = header[7:] if header.lower().startswith("bearer ") else ""
        return hmac.compare_digest(got.encode(), self.admin_token.encode())

    def pending(self) -> list:
        rows = self._rows("SELECT * FROM reports WHERE status IN ('waiting','working') ORDER BY id")
        out = []
        for r in rows:
            try:
                form = json.loads(r["form"] or "{}")
            except ValueError:
                form = {}
            out.append({**self.public_view(r), "form": form, "console": r["console"]})
        return out

    def answer(self, code: str, text: str, status: str, by: str):
        row = self._one("SELECT * FROM reports WHERE code=?", (code.strip().lower(),))
        if not row:
            return 404, {"ok": False, "error": "ไม่พบเลขคิวนี้"}
        if status not in ("working", "answered"):
            return 400, {"ok": False, "error": "status ต้องเป็น working หรือ answered"}
        text = text.strip()[:4000]
        if status == "answered" and not text:
            return 400, {"ok": False, "error": "ต้องมีข้อความตอบ"}
        with self.conn:
            self.conn.execute(
                "UPDATE reports SET status=?, answer=?, answered_by=?, answered_at=? WHERE id=?",
                (status, text if status == "answered" else row["answer"], by[:40],
                 _now() if status == "answered" else None, row["id"]))
        return 200, {"ok": True, **self.public_view(self._one("SELECT * FROM reports WHERE id=?", (row["id"],)))}


# ---------------------------------------------------------------- เส้นทางเว็บ

def presence_msg(pr: dict, window: int) -> str:
    if pr.get("left_min") is None:
        return ("ไม่พบว่าบัญชี Discord นี้กำลังเล่นอยู่ในเซิฟ Cookie Cheetah เลย ตรวจว่ากดเข้าเซิฟด้วยตัวละครที่สมัคร whitelist ไว้ "
                "ถ้าเล่นอยู่จริงแต่ยังขึ้นแบบนี้ เปิด ticket ในดิสคอร์ดแทนได้")
    return (f"ตัวละคร {pr.get('name') or ''} ออกจากเซิฟไปแล้ว {pr['left_min']} นาที เกินเวลาที่ส่งได้ ({window} นาทีหลังออก) "
            "ให้เข้าเซิฟอีกครั้งแล้วส่งตอนที่ยังออนไลน์ หรือเปิด ticket ในดิสคอร์ดแทนได้")


def add_routes(app: web.Application, service: ReportService, session_of=None, chrome=None):
    def client_ip(request) -> str:
        # proxy ของ Railway ต่อท้ายที่อยู่จริงไว้ท้ายสุด · ตัวแรกสุดผู้ใช้ปลอมเองได้ จึงใช้ตัวท้าย
        fwd = request.headers.get("X-Forwarded-For", "")
        return (fwd.split(",")[-1].strip() if fwd else request.remote) or "?"

    def reply(status, body):
        resp = web.json_response(body, status=status)
        resp.headers["Cache-Control"] = "no-store"
        resp.headers["X-Content-Type-Options"] = "nosniff"
        return resp

    def admin_ok(request) -> bool:
        """ตรวจ token ทีมงาน · ผิดเกิน 10 ครั้ง/นาทีต่อ IP = ปฏิเสธทันที (กันเดา token)"""
        who = service.ip_hash(client_ip(request))
        if not service.allow("adm-try", who, 20, 60):
            raise web.HTTPTooManyRequests()
        if service.token_ok(request.headers.get("Authorization", "")):
            return True
        if not service.allow("adm-fail", who, 10, 60):
            raise web.HTTPTooManyRequests()
        return False

    async def page(request):
        try:
            html = PAGE_FILE.read_text(encoding="utf-8")
        except OSError:
            raise web.HTTPNotFound()
        nonce = secrets.token_urlsafe(12)
        if chrome is not None:  # เมนู สี และท้ายหน้าของเว็บชุดใหม่ (web_v3.report_page)
            html = await chrome(request, html, nonce)
        else:
            html = html.replace("<script>", f'<script nonce="{nonce}">')
        resp = web.Response(text=html, content_type="text/html", charset="utf-8")
        resp.headers.update({
            "Cache-Control": "no-store",
            "Content-Security-Policy": (
                "default-src 'self'; img-src 'self' data: blob: https://cdn.discordapp.com; style-src 'self' 'unsafe-inline' "
                "https://fonts.googleapis.com; font-src https://fonts.gstatic.com; "
                f"script-src 'nonce-{nonce}'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; "
                "form-action 'self'"),
            "X-Content-Type-Options": "nosniff", "Referrer-Policy": "no-referrer"})
        return resp

    async def submit(request):
        origin = request.headers.get("Origin")
        if origin and urlsplit(origin).netloc != request.host:  # ส่งข้ามเว็บอื่นไม่ได้
            return reply(403, {"ok": False, "error": "ไม่อนุญาต"})
        if request.content_type != "application/json" or (request.content_length or 0) > MAX_JSON:
            return reply(415, {"ok": False, "error": "ข้อมูลไม่ถูกต้องหรือใหญ่เกินไป"})
        try:
            data = json.loads(await request.clone(client_max_size=MAX_JSON + 1024).text())
        except (ValueError, RecursionError, web.HTTPRequestEntityTooLarge):
            return reply(400, {"ok": False, "error": "ข้อมูลไม่ถูกต้อง"})
        if not isinstance(data, dict):
            return reply(400, {"ok": False, "error": "ข้อมูลไม่ถูกต้อง"})
        uid = ""
        if session_of is not None:
            sess = session_of(request)
            if not sess:
                return reply(401, {"ok": False, "code": "login", "error": "ต้องเข้าสู่ระบบด้วย Discord ก่อนส่งเรื่อง"})
            uid = str(sess["u"])
            if service.presence_check is not None:
                pr = service.presence_check(uid)
                if not pr["ok"]:
                    return reply(403, {"ok": False, "code": "not_online", "error": presence_msg(pr, service.presence_window)})
        status, body = service.submit(data, client_ip(request), uid)
        if status == 200 and body.get("status") == "waiting" and service.notify:
            row = service._one("SELECT * FROM reports WHERE code=?", (body["code"],))
            try:
                await service.notify(dict(service.public_view(row), uid=row["uid"], verified=row["verified"]), row["console"], json.loads(row["form"] or "{}"))
            except Exception:  # noqa: BLE001 — แจ้ง Discord ไม่ได้ไม่ควรทำให้ผู้เล่นส่งเรื่องไม่สำเร็จ
                log.exception("แจ้งเรื่องใหม่เข้า Discord ไม่ได้")
        return reply(status, body)

    async def lookup(request):
        status, body = service.status(request.match_info["code"], client_ip(request))
        return reply(status, body)

    async def admin_pending(request):
        if not admin_ok(request):
            raise web.HTTPNotFound()
        return reply(200, {"ok": True, "reports": service.pending()})

    async def admin_answer(request):
        if not admin_ok(request):
            raise web.HTTPNotFound()
        if request.content_type != "application/json" or (request.content_length or 0) > 16 * 1024:
            return reply(415, {"ok": False, "error": "ต้องเป็น JSON ไม่เกิน 16 KB"})
        try:
            data = json.loads(await request.text())
        except ValueError:
            return reply(400, {"ok": False, "error": "JSON ไม่ถูกต้อง"})
        if not isinstance(data, dict):
            return reply(400, {"ok": False, "error": "JSON ไม่ถูกต้อง"})
        status, body = service.answer(str(data.get("code") or ""), str(data.get("answer") or ""),
                                      str(data.get("status") or "answered"), str(data.get("by") or "staff"))
        return reply(status, body)

    async def session_info(request):
        """หน้าเว็บถามว่าล็อกอินหรือยัง + รายการเครื่องหมายที่ใช้เช็ค log (ให้เฉพาะคนที่ล็อกอินแล้ว)"""
        if session_of is None:
            return reply(200, {"login_required": False, "logged_in": True, "markers": []})
        sess = session_of(request)
        if not sess:
            return reply(200, {"login_required": True, "logged_in": False, "markers": []})
        pr = service.presence_check(str(sess["u"])) if service.presence_check is not None else None
        return reply(200, {"login_required": True, "logged_in": True, "markers": cookie_markers(),
                           "presence": (None if pr is None else dict(pr, message="" if pr["ok"] else presence_msg(pr, service.presence_window)))})

    app.router.add_get("/api/report/session", session_info)
    app.router.add_get("/report", page)
    app.router.add_post("/api/report", submit)
    app.router.add_get("/api/report/admin/pending", admin_pending)
    app.router.add_post("/api/report/admin/answer", admin_answer)
    app.router.add_get("/api/report/{code}", lookup)

"""หน้า Patch Update — ข้อมูลและกติกา (logic ล้วน ไม่แตะฐานข้อมูล/Discord)

เก็บเป็น JSON ก้อนเดียวใน settings 'web:updates' · ยังไม่เคยบันทึก = ใช้ร่างใน updates_seed.json
{"tier": bool, "guns": bool, "patches": [{"id", "title", "date", "live": bool, "posts": [post...]}]}   แพตช์ใหม่สุดอยู่บนสุด
post = {"id", "topic", "title", "sum", "todo", "notes": [บรรทัด], "tables": [{"title", "head": [...], "rows": [[...]]}],
        "cover": "ชื่อรูปใน assets/web"}   หมวด news = ประกาศแผ่นเดียวแบบ blog (cover ไม่บังคับ แก้จากฟอร์มไม่ได้ แต่ไม่หายตอนแก้ข้อความ)
หน้านี้บอกผู้เล่นว่ามีอะไรให้เล่น ไม่บอกว่าแก้อะไรมา (Pie 23 ธ.ค.)
"""
import hashlib
import json
import re
import secrets
from pathlib import Path

SEED = Path(__file__).with_name("updates_seed.json")
TOPICS = [("weapon", "อาวุธ", "sword"), ("mod", "ม็อดใหม่", "gift"), ("item", "เสื้อผ้า", "shopping-bag"),
          ("system", "ระบบเกม", "crown"), ("news", "ประกาศ", "notification")]
KEYS = {k for k, _, _ in TOPICS}
MAX_PATCHES, MAX_POSTS, MAX_TABLES, MAX_ROWS, MAX_COLS = 60, 30, 6, 60, 9


class UpdateError(ValueError):
    """ข้อความที่โชว์ให้แอดมินอ่านได้เลย"""


def load(raw: str) -> dict:
    """ข้อมูลที่บันทึกไว้ · ถ้าบันทึกจากชุดเนื้อหาเก่า (v น้อยกว่าไฟล์ตั้งต้น) ใช้เนื้อหาชุดใหม่ แต่คงสถานะเปิด/ซ่อนเดิมไว้"""
    seed = json.loads(SEED.read_text(encoding="utf-8"))
    try:
        data = json.loads(raw) if raw else None
    except ValueError:
        data = None
    if not isinstance(data, dict) or not isinstance(data.get("patches"), list):
        return seed
    if data.get("v", 1) >= seed["v"]:
        return data
    seed.update(tier=bool(data.get("tier")), guns=bool(data.get("guns")))
    seed["patches"][0]["live"] = any(p.get("live") for p in data["patches"])
    return seed


def dump(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def rev(data: dict) -> str:
    """ลายนิ้วมือของข้อมูล — กันแก้ทับกันจากสองหน้าต่าง"""
    return hashlib.sha256(dump(data).encode()).hexdigest()[:12]


def is_open(data: dict) -> bool:
    """มีอะไรให้ผู้เล่นดูไหม (ใช้โชว์/ซ่อนลิงก์ในเมนู)"""
    return bool(data.get("tier") or data.get("guns")) or any(p.get("live") for p in data["patches"])


def text(v, limit: int) -> str:
    return re.sub(r"\s+", " ", str(v or "")).strip()[:limit]


def parse_tables(raw: str) -> list:
    """ข้อความจากฟอร์ม → ตาราง: '# ชื่อตาราง' แล้วบรรทัดหัวคอลัมน์ แล้วแถว คั่นช่องด้วย |"""
    out = []
    for n, line in enumerate(str(raw or "").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            out.append({"title": text(line.lstrip("#"), 80), "head": [], "rows": []})
            continue
        if not out:
            out.append({"title": "", "head": [], "rows": []})
        cells = [text(c, 400) for c in line.strip("|").split("|")]
        t = out[-1]
        if not t["head"]:
            if not 2 <= len(cells) <= MAX_COLS:
                raise UpdateError(f"บรรทัด {n}: หัวตารางต้องมี 2 ถึง {MAX_COLS} ช่อง คั่นด้วย |")
            t["head"] = cells
        else:
            if len(cells) > len(t["head"]):
                raise UpdateError(f"บรรทัด {n}: มี {len(cells)} ช่อง แต่หัวตารางมี {len(t['head'])} ช่อง")
            t["rows"].append(cells + [""] * (len(t["head"]) - len(cells)))
    out = [t for t in out if t["head"]]
    if len(out) > MAX_TABLES:
        raise UpdateError(f"ใส่ได้ไม่เกิน {MAX_TABLES} ตารางต่อเรื่อง")
    for t in out:
        if not t["rows"]:
            raise UpdateError(f"ตาราง \"{t['title'] or t['head'][0]}\" ยังไม่มีแถว")
        if len(t["rows"]) > MAX_ROWS:
            raise UpdateError(f"ตารางหนึ่งใส่ได้ไม่เกิน {MAX_ROWS} แถว")
    return out


def tables_text(tables: list) -> str:
    return "\n\n".join("\n".join([f"# {t['title']}"] * bool(t["title"]) + [" | ".join(t["head"])]
                                 + [" | ".join(r) for r in t["rows"]]) for t in tables)


def make_post(d: dict, pid: str = "", cover: str = "") -> dict:
    topic = str(d.get("topic") or "")
    if topic not in KEYS:
        raise UpdateError("เลือกหมวดก่อน")
    title = text(d.get("title"), 80)
    if not title:
        raise UpdateError("ใส่หัวข้อก่อน")
    notes = [text(x, 200) for x in str(d.get("notes") or "").splitlines() if x.strip()][:20]
    return {"id": pid or secrets.token_hex(4), "topic": topic, "title": title, "sum": text(d.get("sum"), 160),
            "todo": text(d.get("todo"), 160), "notes": notes, "tables": parse_tables(d.get("tables")),
            "cover": cover}


def _find(rows: list, key: str, what: str) -> int:
    for i, r in enumerate(rows):
        if r["id"] == key:
            return i
    raise UpdateError(f"ไม่เจอ{what}นี้แล้ว รีเฟรชหน้าก่อน")


def act(data: dict, action: str, d: dict) -> tuple:
    """ทำคำสั่งของแอดมินกับ data แล้วคืน (data ใหม่, หน้าที่ต้องไปต่อ) · ผิดกติกา = UpdateError (data เดิมไม่ถูกแก้)"""
    data = json.loads(json.dumps(data))
    ps = data["patches"]
    if action in ("tier", "guns"):
        data[action] = bool(d.get("on"))
        return data, f"/updates?v={action}"
    if action == "patch":
        title = text(d.get("title"), 80)
        if not title:
            raise UpdateError("ใส่ชื่อแพตช์ก่อน")
        if d.get("patch"):
            i = _find(ps, str(d["patch"]), "แพตช์")
            ps[i].update(title=title, date=text(d.get("date"), 40))
        else:
            if len(ps) >= MAX_PATCHES:
                raise UpdateError(f"เก็บได้ไม่เกิน {MAX_PATCHES} แพตช์ ลบอันเก่าก่อน")
            ps.insert(0, {"id": secrets.token_hex(4), "title": title, "date": text(d.get("date"), 40), "live": False,
                          "posts": []})
            i = 0
        return data, "/updates?p=" + ps[i]["id"]
    i = _find(ps, str(d.get("patch") or ""), "แพตช์")
    posts = ps[i]["posts"]
    if action == "live":
        if d.get("on") and not posts:
            raise UpdateError("แพตช์นี้ยังไม่มีเรื่อง ใส่ก่อนเปิดให้ผู้เล่นเห็น")
        ps[i]["live"] = bool(d.get("on"))
    elif action == "patch_delete":
        ps.pop(i)
        return data, "/updates"
    elif action == "post":
        if d.get("post"):
            j = _find(posts, str(d["post"]), "เรื่อง")
            posts[j] = make_post(d, posts[j]["id"], posts[j].get("cover", ""))
        else:
            if len(posts) >= MAX_POSTS:
                raise UpdateError(f"แพตช์หนึ่งใส่ได้ไม่เกิน {MAX_POSTS} เรื่อง")
            posts.append(make_post(d))
    elif action == "post_delete":
        posts.pop(_find(posts, str(d.get("post") or ""), "เรื่อง"))
    else:
        raise UpdateError("ไม่รู้จักคำสั่งนี้")
    return data, "/updates?p=" + ps[i]["id"]


def visible(data: dict, editor: bool) -> dict:
    """สิ่งที่คนดูคนนี้เห็นได้: คนทั่วไปเห็นเฉพาะแพตช์ที่เปิดแล้ว"""
    return {"tier": bool(editor or data.get("tier")), "guns": bool(editor or data.get("guns")),
            "patches": [p for p in data["patches"] if editor or p.get("live")]}

"""เข้า-ออกเซิฟ: ฝั่งเซิฟโพสต์ข้อความลงห้องลับ บอทอ่านแล้วจำว่าใครออนไลน์/ออกล่าสุดเมื่อไหร่
รูปแบบข้อความ (บรรทัดละเหตุการณ์ หลายบรรทัดต่อข้อความได้):
    JOIN ชื่อตัวละคร
    LEAVE ชื่อตัวละคร
ชื่อตัวละครต้องตรงกับ username ในตาราง whitelist (ไม่สนตัวพิมพ์เล็กใหญ่)
หน้า /report ใช้ผลนี้: ส่งเรื่องได้เฉพาะคนที่ออนไลน์อยู่ หรือเพิ่งออกไม่เกิน N นาที"""
import re
from datetime import datetime, timedelta, timezone

SCHEMA = """
CREATE TABLE IF NOT EXISTS presence(
    username TEXT PRIMARY KEY COLLATE NOCASE,
    online INTEGER NOT NULL DEFAULT 0,
    seen_at TEXT NOT NULL
);
"""
LINE = re.compile(r"^\W*(JOIN|LEAVE)\s+(\S{1,40})\s*$", re.I)


def parse(content: str):
    """คืน [(kind 'join'|'leave', username)]"""
    out = []
    for raw in (content or "").splitlines()[:50]:
        m = LINE.match(raw.strip().strip("`*_ "))
        if m:
            out.append((m.group(1).lower(), m.group(2)))
    return out


def _iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Presence:
    def __init__(self, conn, window_min: int = 15):
        self.conn = conn
        self.window = timedelta(minutes=window_min)
        with self.conn:
            self.conn.executescript(SCHEMA)

    def apply(self, kind: str, username: str, at: datetime):
        """เหตุการณ์เก่ากว่าที่จำไว้ไม่ทับของใหม่ (อ่านย้อนหลังหลังบอทปิด)"""
        row = self.conn.execute("SELECT seen_at FROM presence WHERE username=?", (username,)).fetchone()
        if row and row[0] > _iso(at):
            return
        with self.conn:
            self.conn.execute(
                "INSERT INTO presence(username, online, seen_at) VALUES(?,?,?) "
                "ON CONFLICT(username) DO UPDATE SET online=excluded.online, seen_at=excluded.seen_at",
                (username, 1 if kind == "join" else 0, _iso(at)))

    def check(self, discord_id: int, now: datetime = None) -> dict:
        """ตัวละครของ Discord id นี้ (whitelist ที่ active) ออนไลน์อยู่หรือเพิ่งออกไม่เกิน window หรือไม่"""
        now = now or datetime.now(timezone.utc)
        rows = self.conn.execute(
            "SELECT p.username, p.online, p.seen_at FROM presence p JOIN whitelist w ON w.username=p.username "
            "WHERE w.discord_id=? AND w.active=1", (int(discord_id),)).fetchall()
        best = {"ok": False, "online": False, "name": "", "left_min": None}
        for name, online, seen in rows:
            seen_dt = datetime.strptime(seen, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            if online:
                return {"ok": True, "online": True, "name": name, "left_min": 0}
            ago = now - seen_dt
            if ago <= self.window:
                return {"ok": True, "online": False, "name": name, "left_min": int(ago.total_seconds() // 60)}
            mins = int(ago.total_seconds() // 60)
            if best["left_min"] is None or mins < best["left_min"]:
                best.update(name=name, left_min=mins)
        return best

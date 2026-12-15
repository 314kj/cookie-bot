"""อันดับผู้สนับสนุน (T-266) — ยอดเงินรายคน รายเดือน / ตลอดกาล

Pie ตัดสิน 9 ธ.ค. 2026 (T-216): โชว์ยอดเงินรายคนต่อสาธารณะได้ + มี Ranking รายเดือนและตลอดกาล
ไฟล์นี้เป็น logic ล้วน: ไม่แตะฐานข้อมูล / Discord → ทดสอบแยกได้ · หน่วยเงินเป็นสตางค์

ยอดที่นับ (ต้องตรงกับเงินจริงที่เข้ามา):
- ทุกออเดอร์ที่จ่ายแล้ว (paid / delivered) — ใช้ยอดที่บันทึกเข้าซีซันถ้ามี ไม่งั้นใช้ยอดของออเดอร์
- ออเดอร์ที่แอดมินบันทึกว่าคืนเงินแล้วไม่นับ
- ยอดที่แอดมินกรอกเอง (โดเนทนอกเว็บก่อนมีระบบซีซัน) นับเฉพาะ "ตลอดกาล" เพราะไม่มีวันที่จ่ายจริง

ของที่ออกไปหน้าสาธารณะ: ชื่อ รูป ยอด ขั้น ป้ายผู้ก่อตั้ง — ไม่มีเลขไอดี Discord
"""
import re
from datetime import datetime, timedelta, timezone

import season

TOP = 50                 # แสดงสูงสุดต่อกระดาน
MONTH_RE = re.compile(r"([0-9]{4})-([0-9]{2})")
AVATAR_RE = re.compile(r"/supporters/av/[0-9a-f]{32}")
TOKEN_RE = re.compile(r"[0-9a-f]{32}")
THAI_MONTHS = ("มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน",
               "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม")
MEDALS = ("gold", "silver", "bronze")
NO_NAME = "ผู้สนับสนุน"   # คนที่ออกจากดิสไปแล้ว — ไม่เปิดชื่ออื่นแทน


def _parse(at):
    """ISO time (UTC) -> datetime ที่มี timezone · อ่านไม่ออก = None"""
    if not at:
        return None
    try:
        dt = datetime.fromisoformat(str(at).replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def month_of(at, offset_hours: int = 7):
    """เวลาที่จ่าย -> 'YYYY-MM' ตามเวลาไทย (เงินที่จ่ายตี 1 วันที่ 1 ต้องเป็นของเดือนใหม่)"""
    dt = _parse(at)
    if dt is None:
        return None
    return (dt.astimezone(timezone(timedelta(hours=int(offset_hours))))).strftime("%Y-%m")


def clean_month(value):
    """'2026-12' -> '2026-12' · ค่าอื่น = None (ใช้กับ ?m= ที่คนพิมพ์มาเองได้)"""
    m = MONTH_RE.fullmatch(str(value or "").strip())
    if not m:
        return None
    year, month = int(m.group(1)), int(m.group(2))
    if not (2000 <= year <= 2100 and 1 <= month <= 12):
        return None
    return f"{year:04d}-{month:02d}"


def month_label(key) -> str:
    """'2026-12' -> 'ธันวาคม 2026'"""
    key = clean_month(key)
    if key is None:
        return ""
    year, month = int(key[:4]), int(key[5:])
    return f"{THAI_MONTHS[month - 1]} {year}"


def clean_view(value) -> str:
    return "all" if str(value or "").strip() == "all" else "month"


def months_of(pays, offset_hours: int = 7, now_key: str = None) -> list:
    """เดือนที่มีเงินเข้า (ใหม่ไปเก่า) — ใส่เดือนนี้ไว้หัวเสมอ แม้ยังไม่มีใครโดเนท"""
    keys = {month_of(p.get("at"), offset_hours) for p in pays or ()}
    keys.discard(None)
    if now_key:
        keys.add(now_key)
    return sorted(keys, reverse=True)


def totals(pays, manual=(), month: str = None, offset_hours: int = 7) -> list:
    """รวมยอดรายคน

    pays   = [{discord_id, amount, at}] 1 แถวต่อออเดอร์ที่จ่ายแล้ว (ตัดที่คืนเงินออกมาแล้ว)
    manual = [{discord_id, manual}] ยอดที่แอดมินกรอกเอง (ติดลบได้ = หักยอดที่คืน) ใช้เมื่อ month=None
    month  = 'YYYY-MM' นับเฉพาะเดือนนั้น · None = ตลอดกาล
    คืน [{discord_id, amount, first_at}] เฉพาะคนที่ยอด > 0
    """
    out = {}
    for p in pays or ():
        try:
            uid, amount = int(p["discord_id"]), int(p.get("amount") or 0)
        except (KeyError, TypeError, ValueError):
            continue
        if amount <= 0:
            continue
        if month is not None and month_of(p.get("at"), offset_hours) != month:
            continue
        row = out.setdefault(uid, {"discord_id": uid, "amount": 0, "first_at": None})
        row["amount"] += amount
        at = _parse(p.get("at"))
        if at is not None and (row["first_at"] is None or at < row["first_at"]):
            row["first_at"] = at
    if month is None:
        for m in manual or ():
            try:
                uid, amount = int(m["discord_id"]), int(m.get("manual") or 0)
            except (KeyError, TypeError, ValueError):
                continue
            row = out.setdefault(uid, {"discord_id": uid, "amount": 0, "first_at": None})
            row["amount"] += amount
    return [r for r in out.values() if r["amount"] > 0]


def board(rows, tier_of: dict = None, founders=(), top: int = TOP) -> list:
    """ยอดรายคน -> กระดานเรียงอันดับ

    เรียงยอดมากไปน้อย · ยอดเท่ากัน คนที่ให้ก่อนอยู่บน · ยอดเท่ากันได้อันดับเดียวกัน (1, 2, 2, 4)
    tier_of = {discord_id: ขั้นสูงสุดที่เคยได้} ใช้ทำกรอบ · founders = ไอดีที่ได้ป้ายผู้ก่อตั้ง SS1
    """
    tier_of = tier_of or {}
    founders = set(founders or ())
    far = datetime.max.replace(tzinfo=timezone.utc)
    ordered = sorted(rows or (), key=lambda r: (-int(r["amount"]), r.get("first_at") or far,
                                                int(r["discord_id"])))
    out, rank, last = [], 0, None
    for i, r in enumerate(ordered[:max(0, int(top))], start=1):
        if r["amount"] != last:
            rank, last = i, r["amount"]
        tier = max(0, min(len(season.TIERS), int(tier_of.get(int(r["discord_id"]), 0) or 0)))
        out.append({"discord_id": int(r["discord_id"]), "rank": rank, "amount": int(r["amount"]),
                    "tier": tier, **_tier(tier), "founder": int(r["discord_id"]) in founders,
                    # แท่นมี 3 ที่: ยอดเท่ากันเกิน 3 คน คนที่ 4 ลงไปอยู่ลิสต์ปกติ (อันดับยังเท่ากัน)
                    "medal": MEDALS[rank - 1] if i <= len(MEDALS) else ""})
    return out


def _tier(tier: int) -> dict:
    info = season.tier_info(tier)
    return {"tier_key": info.get("key") or "", "tier_name": info.get("name") or "",
            "tier_emoji": info.get("emoji") or ""}


def best_tiers(member_rows, founder_rows=(), cuts=season.DEFAULT_TIERS) -> dict:
    """{discord_id: ขั้นสูงสุดที่เคยได้} จากทุกซีซัน + ขั้นตั้งต้นของผู้ก่อตั้ง SS1

    member_rows  = [{discord_id, tier}] (MAX ต่อคนจาก season_members)
    founder_rows = [{discord_id, total}] ยอดก่อนมีระบบซีซัน คิดขั้นด้วยจุดตัดเดียวกับหน้าแอดมิน
    """
    out = {}
    for r in member_rows or ():
        try:
            uid, tier = int(r["discord_id"]), int(r["tier"] or 0)
        except (KeyError, TypeError, ValueError):
            continue
        out[uid] = max(out.get(uid, 0), tier)
    for r in founder_rows or ():
        try:
            uid = int(r["discord_id"])
        except (KeyError, TypeError, ValueError):
            continue
        out[uid] = max(out.get(uid, 0), season.tier_of(r.get("total") or 0, cuts))
    return out


def public(entries, people: dict) -> list:
    """กระดาน -> ของที่ส่งให้หน้าเว็บ (ตัดเลขไอดีออก)

    people = {discord_id: {"name", "avatar"}} คนที่หาไม่เจอในดิส = ชื่อกลางๆ ไม่มีรูป
    """
    out = []
    for r in entries or ():
        who = people.get(r["discord_id"]) or {}
        name = str(who.get("name") or "").strip() or NO_NAME
        avatar = str(who.get("avatar") or "")
        if not AVATAR_RE.fullmatch(avatar):   # รับแค่ลิงก์รูปที่ผ่านเว็บเรา (ไม่มีไอดี Discord)
            avatar = ""
        out.append({"rank": r["rank"], "name": name[:40], "avatar": avatar, "amount": r["amount"],
                    "tier": r["tier"], "tier_key": r["tier_key"], "tier_name": r["tier_name"],
                    "tier_emoji": r["tier_emoji"], "founder": bool(r["founder"]), "medal": r["medal"]})
    return out


def baht(satang) -> str:
    """สตางค์ -> '1,250' หรือ '1,250.50'"""
    satang = int(satang or 0)
    return f"{satang // 100:,}" if satang % 100 == 0 else f"{satang / 100:,.2f}"

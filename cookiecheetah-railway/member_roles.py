"""ยศในดิสคอร์ดตามขั้นสมาชิก (T-214) — logic ล้วน: ไม่แตะ Discord / ฐานข้อมูล → ทดสอบแยกได้

ขั้นของแต่ละคนมาจาก `season_members.tier` (คิดโดย `season.tier_of` จากยอดที่จ่าย "ในซีซันที่เปิดอยู่")
ไฟล์นี้ตอบคำถามเดียว: ขั้นเท่านี้ + ยศที่คนนี้มีอยู่ตอนนี้ -> ต้องใส่ยศไหน ถอดยศไหน

กฎที่ Pie ล็อกไว้ (4 ธ.ค. 2026):
- **Pie สร้างยศเองในดิส** บอทหาจาก ID ใน env (`ROLE_TIER_*`) · ห้ามสร้างยศเอง ห้ามแก้ชื่อ/สี/ลำดับ
- 1 คนมียศขั้นได้ทีละ 1 อัน (ขั้นขึ้น = ถอดอันเก่า ใส่อันใหม่)
- เปิดซีซันใหม่ = ขั้นเริ่มนับใหม่ -> ยศขั้นถูกถอดทันที
- **ยศที่ไม่ได้อยู่ในชุดนี้ ห้ามแตะ** (คุกกี้, ทีมแอดมิน, ยศอื่นๆ ของเซิฟ)
- ยอดโดเนทยุคก่อนมีซีซัน (ผู้ก่อตั้ง SS1) ยังไม่ให้ยศรอบนี้ — ไม่มีการอ่านค่านั้นที่นี่
"""
import season

ENV_PREFIX = "ROLE_TIER_"


def env_key(tier) -> str:
    """ขั้น -> ชื่อตัวแปรใน Railway (ROLE_TIER_MILKTEA / _COFFEE / _MATCHA / _LIQUOR)"""
    for t in season.TIERS:
        if t["tier"] == int(tier or 0):
            return ENV_PREFIX + t["key"].upper()
    return ""


def env_keys() -> tuple:
    return tuple(ENV_PREFIX + t["key"].upper() for t in season.TIERS)


def load(get) -> dict:
    """get(ชื่อตัวแปร) -> ID (0 = ไม่ได้ตั้ง) · คืน {ขั้น: role_id} เอาแต่ขั้นที่ตั้งไว้จริง"""
    out = {}
    for t in season.TIERS:
        try:
            rid = int(get(ENV_PREFIX + t["key"].upper()) or 0)
        except (TypeError, ValueError):
            rid = 0
        if rid > 0:
            out[t["tier"]] = rid
    return out


def configured(roles) -> bool:
    """ตั้งยศไว้อย่างน้อย 1 ขั้นหรือยัง (ยังไม่ตั้งเลย = ระบบนี้ปิดอยู่ ไม่ใช่ความผิดพลาด)"""
    return bool(roles)


def role_of(tier, roles) -> int:
    """ยศของขั้นนี้ (0 = ขั้น 0 หรือขั้นนี้ยังไม่ได้ตั้งยศ)"""
    return int((roles or {}).get(_clamp(tier), 0) or 0)


def managed(roles) -> tuple:
    """ยศทั้งหมดที่ระบบนี้ดูแล เรียงตามขั้น (ไม่ซ้ำ) — นอกชุดนี้ห้ามแตะ"""
    out = []
    for t in season.TIERS:
        rid = int((roles or {}).get(t["tier"], 0) or 0)
        if rid > 0 and rid not in out:
            out.append(rid)
    return tuple(out)


def tier_of_role(role_id, roles) -> int:
    """role_id -> ขั้น (0 = ไม่ใช่ยศของระบบนี้) · ซ้ำกันหลายขั้น = เอาขั้นต่ำสุด"""
    try:
        role_id = int(role_id)
    except (TypeError, ValueError):
        return 0
    for t in season.TIERS:
        if int((roles or {}).get(t["tier"], 0) or 0) == role_id:
            return t["tier"]
    return 0


def duplicates(roles) -> list:
    """ID เดียวถูกใส่ไว้หลายขั้น (Pie วาง ID ซ้ำ) — /check เตือนได้ ระบบยังทำงานต่อได้"""
    seen, dup = {}, []
    for t in season.TIERS:
        rid = int((roles or {}).get(t["tier"], 0) or 0)
        if rid <= 0:
            continue
        if rid in seen and rid not in dup:
            dup.append(rid)
        seen[rid] = t["tier"]
    return dup


def _clamp(tier) -> int:
    try:
        tier = int(tier or 0)
    except (TypeError, ValueError):
        return 0
    return tier if 0 <= tier <= len(season.TIERS) else 0


def _ids(have) -> set:
    out = set()
    for x in have or ():
        try:
            out.add(int(x))
        except (TypeError, ValueError):
            continue
    return out


def plan(tier, have, roles) -> dict:
    """ขั้น + ยศที่มีอยู่ -> สิ่งที่ต้องทำ

    คืน: tier · want (ยศที่ควรมี 0 = ไม่ควรมียศ) · add (0 = ไม่ต้องใส่) ·
         remove (ยศของระบบนี้ที่ต้องถอด เรียงตามขั้น) · missing (ขั้นนี้ยังไม่ได้ตั้งยศ) ·
         changed (มีอะไรต้องทำไหม)
    """
    tier = _clamp(tier)
    roles = roles or {}
    want = role_of(tier, roles)
    held = _ids(have)
    remove = [rid for rid in managed(roles) if rid in held and rid != want]
    add = want if (want and want not in held) else 0
    return {"tier": tier, "want": want, "add": add, "remove": remove,
            "missing": bool(tier > 0 and not want), "changed": bool(add or remove)}


def tier_name(tier) -> str:
    """ชื่อขั้นสำหรับข้อความ log (ขั้น 0 = ไม่มียศ)"""
    tier = _clamp(tier)
    if tier <= 0:
        return "ไม่มีขั้น"
    info = season.tier_info(tier)
    return (info["emoji"] + " " + info["name"]).strip()

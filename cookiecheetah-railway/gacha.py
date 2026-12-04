"""ตู้สุ่มกาชา "ตู้คุกกี้" — การคิดเลขและการตรวจค่าที่กรอก (logic ล้วน)

ไฟล์นี้ไม่แตะฐานข้อมูล ไม่แตะ Discord ไม่ import aiohttp → เทสได้ตรงๆ
SQL อยู่ใน `class Database` (bot.py) · หน้าตาอยู่ใน `web_gacha.py`

คำที่ใช้ตลอดไฟล์
  ชั้น (tier)   เลข 1 ขึ้นไป · เลขมาก = หายากกว่า (ชั้น 1 = ของธรรมดาที่สุด)
  rate_bps      โอกาสเป็นหน่วย "หมื่นละ" (7000 = 70%) ทุกชั้นในตู้เดียวกันรวมกันต้องได้ 10000 พอดี
  การันตีอ่อน   ทุก soft_every ครั้ง ได้ชั้น >= soft_min_tier แน่นอน
  การันตีแข็ง   ครั้งที่ hard_at ได้ชั้น hard_tier แน่นอน (ปกติคือชั้นสูงสุด)
  เศษคุกกี้     ได้ของที่มีอยู่แล้ว → แปลงเป็นคุกกี้คืนกระเป๋าตามชั้น (dup_crumbs)

กฎถาวร: ของในตู้ต้องเป็นของที่อยู่ในร้านอยู่แล้ว (shop_items ที่เปิดอยู่) เท่านั้น
ของในร้านผ่านกฎ "ห้ามเพิ่มพลังตัวละคร" มาแล้ว → ตู้จึงเลือกของเองลอยๆ ไม่ได้
"""
import re

BPS = 10000                     # โอกาสรวมของทุกชั้นในตู้
SPINS = (1, 10, 100)            # จำนวนครั้งที่กดได้
MAX_TIERS = 6
MAX_PRIZES = 80                 # ของทั้งตู้ (ทุกชั้นรวมกัน)
MAX_PRICE = 100_000
MAX_CRUMBS = 100_000
MAX_WEIGHT = 10_000
MAX_STOCK = 1_000_000
MAX_BULK_PCT = 90
MAX_SOFT = 500
MAX_HARD = 5_000

STATUSES = ("draft", "open", "closed")
STATUS_TEXT = {"draft": "ยังไม่เปิด", "open": "เปิดอยู่", "closed": "ปิดแล้ว"}
# 5 สีตู้จากแบบที่ Pie เคาะ (ค่าสีจริงอยู่ใน CSS ของ web_gacha — ที่นี่เก็บแค่ชื่อ)
COLOURS = ("m1", "m2", "m3", "m4", "m5")
COLOUR_TEXT = {"m1": "ส้ม", "m2": "ฟ้าเขียว", "m3": "เขียว", "m4": "แดงอิฐ", "m5": "ม่วง"}
# สีป้ายชั้น — ใช้ชุดเดียวกับที่คนแก้ร้านเลือกได้อยู่แล้ว (c0–c6 ใน web_theme)
TIER_COLOURS = ("c0", "c1", "c2", "c3", "c4", "c5", "c6")

CODE_RE = re.compile(r"^[a-z0-9][a-z0-9_\-]{1,23}$")


class Bad(Exception):
    """ค่าที่กรอกไม่ผ่าน — ข้อความเป็นภาษาคน เอาไปโชว์ได้เลย"""


# ---------------------------------------------------------------- ตัวช่วยอ่านค่าจากฟอร์ม

def _text(data, key, limit, what, required=False) -> str:
    value = str(data.get(key) or "").strip()
    if len(value) > limit:
        raise Bad(f"{what} ยาวเกิน {limit} ตัว")
    if required and not value:
        raise Bad(f"ใส่{what}ด้วย")
    return value


def _int(data, key, lo, hi, what, default=None) -> int:
    raw = data.get(key)
    if raw is None or (isinstance(raw, str) and not raw.strip()):
        if default is None:
            raise Bad(f"ใส่{what}ด้วย")
        return default
    if isinstance(raw, bool):
        raise Bad(f"{what}ต้องเป็นตัวเลข")
    try:
        value = int(str(raw).strip().replace(",", ""))
    except (TypeError, ValueError):
        raise Bad(f"{what}ต้องเป็นตัวเลข") from None
    if not lo <= value <= hi:
        raise Bad(f"{what}ต้องอยู่ระหว่าง {lo:,} ถึง {hi:,}")
    return value


def _pick(data, key, allowed, what, default=None) -> str:
    value = str(data.get(key) or "").strip()
    if not value and default is not None:
        return default
    if value not in allowed:
        raise Bad(f"{what}ไม่ถูกต้อง")
    return value


def pct_of(raw, what) -> int:
    """รับ "10" หรือ "10%" หรือ 10 → 10 (ส่วนลดเป็นเปอร์เซ็นต์เต็มหน่วย)"""
    text = str(raw or "0").strip().rstrip("%").strip()
    return _int({"v": text or "0"}, "v", 0, MAX_BULK_PCT, what, 0)


def rate_text(bps: int) -> str:
    """7000 -> '70%' · 50 -> '0.5%' · 1 -> '0.01%'"""
    bps = int(bps or 0)
    if bps % 100 == 0:
        return f"{bps // 100}%"
    if bps % 10 == 0:
        return f"{bps / 100:.1f}%"
    return f"{bps / 100:.2f}%"


# ---------------------------------------------------------------- ตรวจค่าของตู้

def clean_machine(data: dict) -> dict:
    """ค่าหัวตู้จากฟอร์มแอดมิน → dict ที่เอาลงฐานข้อมูลได้ · ผิดเงื่อนไขโยน Bad"""
    code = str(data.get("code") or "").strip().lower()
    if not CODE_RE.match(code):
        raise Bad("รหัสตู้ใช้ a-z 0-9 - _ ยาว 2–24 ตัว ขึ้นต้นด้วยตัวอักษรหรือเลข")
    out = {
        "code": code,
        "name": _text(data, "name", 60, "ชื่อตู้", required=True),
        "blurb": _text(data, "blurb", 200, "คำโปรยของตู้"),
        "colour": _pick(data, "colour", COLOURS, "สีตู้", "m1"),
        "status": _pick(data, "status", STATUSES, "สถานะตู้", "draft"),
        "price": _int(data, "price", 1, MAX_PRICE, "ราคาต่อการหมุน 1 ครั้ง"),
        "bulk10_pct": pct_of(data.get("bulk10_pct"), "ส่วนลดหมุน 10 ครั้ง"),
        "bulk100_pct": pct_of(data.get("bulk100_pct"), "ส่วนลดหมุน 100 ครั้ง"),
        "soft_every": _int(data, "soft_every", 0, MAX_SOFT, "การันตีทุกกี่ครั้ง", 0),
        "soft_min_tier": _int(data, "soft_min_tier", 0, MAX_TIERS, "ชั้นที่การันตีทุกรอบ", 0),
        "hard_at": _int(data, "hard_at", 0, MAX_HARD, "การันตีชั้นสูงสุดที่ครั้งที่", 0),
        "hard_tier": _int(data, "hard_tier", 0, MAX_TIERS, "ชั้นของการันตีใหญ่", 0),
        "sort": _int(data, "sort", -999, 999, "ลำดับ", 0),
    }
    if out["soft_every"] and not out["soft_min_tier"]:
        raise Bad("ตั้งการันตีทุก N ครั้งแล้ว ต้องบอกด้วยว่าการันตีชั้นไหน")
    if out["hard_at"] and not out["hard_tier"]:
        raise Bad("ตั้งการันตีใหญ่ที่ครั้งที่ N แล้ว ต้องบอกด้วยว่าการันตีชั้นไหน")
    if out["soft_every"] and out["hard_at"] and out["hard_at"] <= out["soft_every"]:
        raise Bad("การันตีใหญ่ต้องอยู่ไกลกว่าการันตีทุก N ครั้ง (ไม่งั้นตัวเล็กไม่มีความหมาย)")
    if out["soft_min_tier"] and out["hard_tier"] and out["hard_tier"] < out["soft_min_tier"]:
        raise Bad("ชั้นของการันตีใหญ่ต้องไม่ต่ำกว่าชั้นของการันตีทุก N ครั้ง")
    return out


def clean_tiers(rows, allowed_codes) -> list:
    """ชั้นทั้งตู้ + ของในแต่ละชั้น → list พร้อมลงฐานข้อมูล
    rows = [{name, colour, rate ("70" หรือ "70%" หรือ bps ถ้า as_bps), dup_crumbs, prizes: [...]}]
    allowed_codes = รหัสของในร้านที่เปิดอยู่ (set) — ของนอกชุดนี้ใส่ไม่ได้"""
    if not isinstance(rows, list) or not rows:
        raise Bad("ตู้ต้องมีชั้นอย่างน้อย 1 ชั้น")
    if len(rows) > MAX_TIERS:
        raise Bad(f"ตู้มีได้ไม่เกิน {MAX_TIERS} ชั้น")
    allowed = {str(c).lower() for c in (allowed_codes or ())}
    out, total_bps, total_prizes = [], 0, 0
    for n, raw in enumerate(rows, 1):
        if not isinstance(raw, dict):
            raise Bad("ข้อมูลชั้นไม่ถูกต้อง")
        name = _text(raw, "name", 40, f"ชื่อชั้นที่ {n}", required=True)
        colour = _pick(raw, "colour", TIER_COLOURS, f"สีชั้นที่ {n}", "c0")
        bps = _int(raw, "rate_bps", 1, BPS, f"โอกาสของชั้น {name}")
        crumbs = _int(raw, "dup_crumbs", 0, MAX_CRUMBS, f"เศษคุกกี้ของชั้น {name}", 0)
        prizes = clean_prizes(raw.get("prizes"), allowed, name)
        total_bps += bps
        total_prizes += len(prizes)
        out.append({"tier": n, "name": name, "colour": colour, "rate_bps": bps, "dup_crumbs": crumbs,
                    "prizes": prizes})
    if total_bps != BPS:
        raise Bad(f"โอกาสของทุกชั้นรวมกันต้องได้ 100% พอดี (ตอนนี้ได้ {rate_text(total_bps)})")
    if total_prizes > MAX_PRIZES:
        raise Bad(f"ของในตู้รวมกันได้ไม่เกิน {MAX_PRIZES} ชิ้น")
    return out


def clean_prizes(rows, allowed: set, tier_name: str) -> list:
    if not isinstance(rows, list) or not rows:
        raise Bad(f"ชั้น {tier_name} ยังไม่มีของ — ทุกชั้นต้องมีของอย่างน้อย 1 ชิ้น")
    out, seen = [], set()
    for raw in rows:
        if isinstance(raw, str):
            raw = {"item_code": raw}
        if not isinstance(raw, dict):
            raise Bad(f"ข้อมูลของในชั้น {tier_name} ไม่ถูกต้อง")
        code = str(raw.get("item_code") or "").strip()
        if not code:
            continue
        key = code.lower()
        if key not in allowed:
            raise Bad(f"ของ “{code}” ไม่อยู่ในร้าน หรือปิดอยู่ — เลือกได้เฉพาะของที่โชว์ในร้าน")
        if key in seen:
            raise Bad(f"ชั้น {tier_name} ใส่ของ “{code}” ซ้ำ")
        seen.add(key)
        out.append({"item_code": code,
                    "weight": _int(raw, "weight", 1, MAX_WEIGHT, f"น้ำหนักของ {code}", 1),
                    "stock": _int(raw, "stock", -1, MAX_STOCK, f"จำนวนของ {code}", -1)})
    if not out:
        raise Bad(f"ชั้น {tier_name} ยังไม่มีของ — ทุกชั้นต้องมีของอย่างน้อย 1 ชิ้น")
    return out


# ---------------------------------------------------------------- ราคา

def cost_of(price: int, n: int, bulk10_pct: int = 0, bulk100_pct: int = 0) -> int:
    """ยอดคุกกี้ของทั้งชุด (ปัดลง) — หมุน 1/10/100 เท่านั้น"""
    if n not in SPINS:
        raise Bad("หมุนได้ 1, 10 หรือ 100 ครั้ง")
    pct = {1: 0, 10: int(bulk10_pct or 0), 100: int(bulk100_pct or 0)}[n]
    return int(price) * n * (100 - pct) // 100


def price_rows(machine: dict) -> list:
    """ปุ่มหมุนทั้ง 3 ปุ่ม: [{n, cost, full, save}] (save = ประหยัดกี่คุกกี้)"""
    out = []
    for n in SPINS:
        cost = cost_of(machine["price"], n, machine.get("bulk10_pct"), machine.get("bulk100_pct"))
        full = int(machine["price"]) * n
        out.append({"n": n, "cost": cost, "full": full, "save": full - cost})
    return out


# ---------------------------------------------------------------- การสุ่ม

def _weighted(items, weight_of, rand) -> dict:
    """เลือก 1 ชิ้นตามน้ำหนัก · rand(n) = เลขสุ่ม 0..n-1"""
    total = sum(max(0, int(weight_of(i))) for i in items)
    if total <= 0:
        return items[0]
    hit = rand(total)
    run = 0
    for i in items:
        run += max(0, int(weight_of(i)))
        if hit < run:
            return i
    return items[-1]


def pick_prize(prizes, rand) -> dict:
    """ของ 1 ชิ้นในชั้นนั้น ตาม weight (ของที่หมดต้องถูกกรองออกมาก่อนเรียก)"""
    return _weighted(prizes, lambda p: p["weight"], rand)


def top_tier(tiers) -> int:
    return max((int(t["tier"]) for t in tiers), default=0)


def nearest_tier(tiers, wanted: int, available) -> int:
    """ชั้นที่ขอมาไม่มีของเหลือ → ชั้นที่ใกล้ที่สุดที่ยังมีของ (ลงก่อน แล้วค่อยขึ้น)
    available = set ของเลขชั้นที่ยังมีของ · ไม่มีเลยคืน 0"""
    if wanted in available:
        return wanted
    nums = sorted(available)
    if not nums:
        return 0
    below = [t for t in nums if t < wanted]
    if below:
        return below[-1]
    return nums[0]


def pick_tier(tiers, machine: dict, pity: dict, rand, available=None) -> tuple:
    """ชั้นที่ได้ + เหตุผล ("hard" / "soft" / "") — เช็คการันตีก่อนสุ่มตาม rate_bps เสมอ
    available = เลขชั้นที่ยังมีของเหลือ (None = ทุกชั้น)"""
    if available is None:
        available = {int(t["tier"]) for t in tiers}
    soft_every = int(machine.get("soft_every") or 0)
    soft_min = int(machine.get("soft_min_tier") or 0)
    hard_at = int(machine.get("hard_at") or 0)
    hard_tier = int(machine.get("hard_tier") or 0)
    since_soft = int(pity.get("since_soft") or 0)
    since_hard = int(pity.get("since_hard") or 0)

    if hard_at and hard_tier and since_hard + 1 >= hard_at:
        return nearest_tier(tiers, hard_tier, available), "hard"
    if soft_every and soft_min and since_soft + 1 >= soft_every:
        pool = [t for t in tiers if int(t["tier"]) >= soft_min and int(t["tier"]) in available]
        if pool:
            return int(_weighted(pool, lambda t: t["rate_bps"], rand)["tier"]), "soft"
        return nearest_tier(tiers, soft_min, available), "soft"
    pool = [t for t in tiers if int(t["tier"]) in available] or list(tiers)
    return int(_weighted(pool, lambda t: t["rate_bps"], rand)["tier"]), ""


def pity_after(tier: int, machine: dict, pity: dict, why: str = "") -> dict:
    """ตัวนับการันตีหลังได้ชั้นนี้ — ได้ถึงชั้นที่การันตีไว้ = ตัวนับนั้นรีเซ็ต
    why = "hard"/"soft" คือการันตียิงไปแล้วรอบนี้ → ตัวนับนั้น**ต้อง**รีเซ็ตเสมอ
    แม้ชั้นที่ได้จะต่ำกว่าเป้า (ชั้นนั้นของหมด หรือแอดมินตั้งเลขชั้นเกินจำนวนชั้นจริง)
    ไม่งั้นตัวนับจะค้างแล้วการันตียิงทุกครั้งต่อจากนั้น = ตู้แจกของรัว"""
    soft_min = int(machine.get("soft_min_tier") or 0)
    hard_tier = int(machine.get("hard_tier") or 0)
    since_soft = int(pity.get("since_soft") or 0) + 1
    since_hard = int(pity.get("since_hard") or 0) + 1
    if why in ("soft", "hard") or (soft_min and tier >= soft_min):
        since_soft = 0
    if why == "hard" or (hard_tier and tier >= hard_tier):
        since_hard = 0
    return {"since_soft": since_soft, "since_hard": since_hard,
            "total": int(pity.get("total") or 0) + 1}


def check_machine(machine: dict, tiers: list) -> None:
    """กฎที่ต้องรู้ทั้งหัวตู้และชั้นถึงจะตรวจได้ — เรียกหลัง clean_machine + clean_tiers
    ผิดเงื่อนไขโยน Bad"""
    n = len(tiers)
    for key, label in (("soft_min_tier", "ชั้นที่การันตีทุก N ครั้ง"), ("hard_tier", "ชั้นของการันตีใหญ่")):
        value = int(machine.get(key) or 0)
        if value > n:
            raise Bad(f"{label} ตั้งไว้ชั้น {value} แต่ตู้นี้มีแค่ {n} ชั้น "
                      f"— ตัวนับจะไม่มีวันรีเซ็ตแล้วตู้จะแจกของรัว")
    # ได้ซ้ำคืนเป็นคุกกี้มากกว่าค่าหมุน = คนที่มีของครบแล้วนั่งหมุนทำกำไรได้ไม่จำกัด
    expect = sum(int(t["rate_bps"]) * int(t["dup_crumbs"]) for t in tiers) / BPS
    price = int(machine.get("price") or 0)
    if price and expect >= price:
        raise Bad(f"เศษคุกกี้ที่คืนเฉลี่ย {expect:,.0f} ต่อการหมุน 1 ครั้ง ซึ่งไม่น้อยกว่าค่าหมุน "
                  f"{price:,} — คนที่มีของครบแล้วจะนั่งหมุนทำคุกกี้ได้ไม่จำกัด ลดเศษคุกกี้หรือขึ้นราคาก่อน")


def pity_view(machine: dict, tiers, pity: dict) -> dict:
    """ตัวเลขที่คนสุ่มต้องเห็น: หมุนไปแล้วกี่ครั้ง · อีกกี่ครั้งถึงการันตี · ประโยคบอกการันตี"""
    names = {int(t["tier"]): t["name"] for t in tiers}
    soft_every = int(machine.get("soft_every") or 0)
    soft_min = int(machine.get("soft_min_tier") or 0)
    hard_at = int(machine.get("hard_at") or 0)
    hard_tier = int(machine.get("hard_tier") or 0)
    since_soft = int((pity or {}).get("since_soft") or 0)
    since_hard = int((pity or {}).get("since_hard") or 0)
    out = {"total": int((pity or {}).get("total") or 0), "soft": None, "hard": None, "rules": []}
    if soft_every and soft_min:
        left = max(1, soft_every - since_soft)
        name = names.get(soft_min, f"ชั้น {soft_min}")
        out["rules"].append(f"ทุก {soft_every} ครั้งได้{name}ขึ้นไปแน่นอน")
        out["soft"] = {"every": soft_every, "done": min(since_soft, soft_every), "left": left, "name": name,
                       "line": f"อีก {left} ครั้งได้{name}ขึ้นไปแน่นอน"}
    if hard_at and hard_tier:
        left = max(1, hard_at - since_hard)
        name = names.get(hard_tier, f"ชั้น {hard_tier}")
        out["rules"].append(f"ครั้งที่ {hard_at} ได้{name}แน่นอน")
        out["hard"] = {"every": hard_at, "done": min(since_hard, hard_at), "left": left, "name": name,
                       "line": f"อีก {left} ครั้งได้{name}แน่นอน"}
    return out

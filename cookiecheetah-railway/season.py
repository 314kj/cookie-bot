"""ซีซันโดเนท — รายจ่ายของเซิฟ · เป้าซีซัน · ขั้นสมาชิก · ส่วนเกินทบซีซันหน้า

เก็บเป็นตารางจริงใน SQLite (seasons / season_costs / season_members / season_pays) — ดู bot.py
ไฟล์นี้เป็น logic ล้วน: ไม่แตะฐานข้อมูล / Discord / ไฟล์รูป → ทดสอบแยกได้

หน่วยเงินทุกตัวในไฟล์นี้เป็น "สตางค์" (เหมือน orders.total ใน bot.py) · ค่าธรรมเนียมเป็น bps (200 = 2%)

กฎที่ Pie ล็อกไว้ (2 ธ.ค. 2026 · ดู kb/ref/T-212-membership.md ใน cookie-ops):
- ความยาวซีซันเป็นค่าที่ Pie ตั้งเองต่อรอบ ห้ามฝังจำนวนเดือนไว้ในโค้ด
- เป้าซีซัน = (รายจ่ายรายเดือน x เดือนที่ตั้ง) + รายจ่ายครั้งเดียว + ค่าธรรมเนียม
- หลอดนับ "เงินที่เข้าเซิฟจริง" (หลังหักค่าธรรมเนียม) · ขั้นสมาชิกนับ "ยอดที่ผู้เล่นจ่าย" (ก่อนหัก)
- ส่วนเกิน 100% ไม่ดันหลอดเกิน แต่กลายเป็นยอด "ทบซีซันหน้า"
- ได้ขั้นแล้วอยู่ถึงจบซีซัน ไม่ลดขั้นกลางทาง (ยกเว้นกรณีคืนเงิน — ดู refunded_tier)
"""
import json

# ---------------------------------------------------------------- ขั้นสมาชิก

# ขั้น 1-4 · bonus = โบนัสแต้มคุกกี้ (%) ตาม T-212 ข้อ 4 (ยังไม่ต่อเข้าการเติมแต้ม — รอ Pie สั่ง)
TIERS = (
    {"tier": 1, "key": "milktea", "emoji": "\U0001F9CB", "name": "ชานม", "bonus": 5},
    {"tier": 2, "key": "coffee", "emoji": "☕", "name": "กาแฟ", "bonus": 10},
    {"tier": 3, "key": "matcha", "emoji": "\U0001F375", "name": "Matcha", "bonus": 15},
    {"tier": 4, "key": "liquor", "emoji": "\U0001F943", "name": "เหล้า", "bonus": 20},
)
# จุดตัดเริ่มต้น (สตางค์): 150 / 700 / 2,000 / 4,500 บาท ต่อซีซัน — Pie แก้ได้ต่อซีซันบนหน้าแอดมิน
DEFAULT_TIERS = (15_000, 70_000, 200_000, 450_000)
DEFAULT_FEE_BPS = 200  # 2% ทุกช่องทาง (Pie 2 ธ.ค.)
DEFAULT_MONTHS = 3

MONTHS_MIN, MONTHS_MAX = 1, 24
FEE_BPS_MAX = 2_000          # 20% — กันพิมพ์ผิด
AMOUNT_MAX = 100_000_000     # 1,000,000 บาท ต่อรายการ
CUT_MAX = 100_000_000        # 1,000,000 บาท ต่อจุดตัด
LABEL_MAX = 60
NOTE_MAX = 200
COLORS = ("c0", "c1", "c2", "c3", "c4", "c5", "c6")  # ชุดสีเดียวกับ web_site.py
COST_MAX = 200               # กันกรอกรั่ว ไม่ใช่เพดานที่ Pie ต้องเจอจริง


class SeasonError(ValueError):
    pass


# ---------------------------------------------------------------- ตรวจค่าที่กรอกเข้ามา

def _int(value, what: str) -> int:
    if isinstance(value, bool):
        raise SeasonError(what + " ต้องเป็นตัวเลข")
    try:
        return int(str(value).strip().replace(",", ""))
    except (TypeError, ValueError):
        raise SeasonError(what + " ต้องเป็นตัวเลข")


def clean_months(value) -> int:
    months = _int(value, "ความยาวซีซัน")
    if not MONTHS_MIN <= months <= MONTHS_MAX:
        raise SeasonError(f"ความยาวซีซันต้องเป็น {MONTHS_MIN}-{MONTHS_MAX} เดือน")
    return months


def clean_fee_bps(value) -> int:
    bps = _int(value, "ค่าธรรมเนียม")
    if not 0 <= bps <= FEE_BPS_MAX:
        raise SeasonError("ค่าธรรมเนียมต้องเป็น 0-20%")
    return bps


def clean_percent(value) -> int:
    """'2' หรือ '2.5' (เปอร์เซ็นต์) -> bps"""
    text = str(value if value is not None else "").strip().replace(",", "")
    if text == "":
        return 0
    try:
        bps = round(float(text) * 100)
    except (TypeError, ValueError, OverflowError):  # รวม inf / nan ที่ float() ยอมรับแต่ round() ไม่ยอม
        raise SeasonError("ค่าธรรมเนียมต้องเป็นตัวเลข (%)")
    if bps != bps:  # nan
        raise SeasonError("ค่าธรรมเนียมต้องเป็นตัวเลข (%)")
    return clean_fee_bps(bps)


def clean_amount(value, what: str = "ยอดเงิน") -> int:
    """รับได้ทั้ง '1500' (บาท) และ '1500.50' — คืนเป็นสตางค์"""
    text = str(value if value is not None else "").strip().replace(",", "")
    if text == "":
        return 0
    whole, _, frac = text.partition(".")
    whole = whole or "0"
    ok = whole.isascii() and whole.isdigit() and (frac == "" or (frac.isascii() and frac.isdigit()))
    if not ok:
        raise SeasonError(what + " ต้องเป็นตัวเลข (บาท)")
    satang = int(whole) * 100 + int((frac + "00")[:2])
    if satang > AMOUNT_MAX:
        raise SeasonError(what + " มากเกินไป")
    return satang


def clean_label(value) -> str:
    label = " ".join(str(value or "").split())[:LABEL_MAX]
    if not label:
        raise SeasonError("ต้องใส่ชื่อรายการ")
    return label


def clean_name(value) -> str:
    return " ".join(str(value or "").split())[:LABEL_MAX] or "ซีซันใหม่"


def clean_color(value) -> str:
    color = str(value or "").strip() or "c0"
    if color not in COLORS:
        raise SeasonError("สีไม่ถูกต้อง")
    return color


def clean_note(value) -> str:
    return " ".join(str(value or "").split())[:NOTE_MAX]


def clean_tiers(raw) -> tuple:
    """4 จุดตัดขั้น (สตางค์) เรียงจากน้อยไปมาก ไม่ซ้ำ"""
    if isinstance(raw, (str, bytes)):
        raise SeasonError(f"จุดตัดขั้นต้องมี {len(TIERS)} ค่า")
    try:
        values = list(raw)
    except TypeError:
        raise SeasonError(f"จุดตัดขั้นต้องมี {len(TIERS)} ค่า")
    if len(values) != len(TIERS):
        raise SeasonError(f"จุดตัดขั้นต้องมี {len(TIERS)} ค่า")
    out = []
    for i, value in enumerate(values):
        cut = _int(value, "จุดตัดขั้น " + TIERS[i]["name"])
        if not 1 <= cut <= CUT_MAX:
            raise SeasonError("จุดตัดขั้น " + TIERS[i]["name"] + " ต้องมากกว่า 0")
        out.append(cut)
    for i in range(1, len(out)):
        if out[i] <= out[i - 1]:
            raise SeasonError("จุดตัดขั้นต้องเรียงจากน้อยไปมาก (ขั้นสูงต้องแพงกว่าขั้นต่ำ)")
    return tuple(out)


def load_tiers(raw) -> tuple:
    """ค่าที่อ่านจากฐานข้อมูล (อาจเพี้ยน) -> จุดตัดที่ใช้ได้ · พังทั้งก้อน = ค่าเริ่มต้น"""
    if isinstance(raw, (str, bytes)):
        try:
            raw = json.loads(raw) if str(raw).strip() else None
        except ValueError:
            raw = None
    if raw is None:
        return DEFAULT_TIERS
    try:
        return clean_tiers(raw)
    except SeasonError:
        return DEFAULT_TIERS


def dump_tiers(tiers) -> str:
    return json.dumps([int(t) for t in tiers], separators=(",", ":"))


# ---------------------------------------------------------------- ค่าธรรมเนียม

def fee_of(satang, fee_bps) -> int:
    """ค่าธรรมเนียมของยอดที่จ่ายเข้ามา — ปัดขึ้น (ไม่ให้หลอดโม้ว่าเซิฟได้เงินมากกว่าที่ได้จริง)"""
    satang, fee_bps = max(0, int(satang or 0)), max(0, int(fee_bps or 0))
    return -(-satang * fee_bps // 10_000)


def net_of(satang, fee_bps) -> int:
    """เงินที่เข้าเซิฟจริงหลังหักค่าธรรมเนียม (จ่าย 100 บาท ที่ 2% -> เซิฟได้ 98 บาท)"""
    satang = max(0, int(satang or 0))
    return satang - fee_of(satang, fee_bps)


# ---------------------------------------------------------------- รายจ่าย + เป้าซีซัน

def _has(row, key) -> bool:
    try:
        return key in row.keys() if hasattr(row, "keys") else key in row
    except TypeError:
        return False


def _cost_rows(costs) -> list:
    """sqlite3.Row หรือ dict -> dict ธรรมดา (เอาแค่รายการที่เปิดใช้อยู่)"""
    out = []
    for c in costs or []:
        if _has(c, "active") and not int(c["active"] or 0):
            continue
        out.append({"id": c["id"] if _has(c, "id") else None,
                    "label": str(c["label"] if _has(c, "label") else "" or ""),
                    "amount": max(0, int((c["amount"] if _has(c, "amount") else 0) or 0)),
                    "every_month": 1 if int((c["every_month"] if _has(c, "every_month") else 0) or 0) else 0,
                    "color": (c["color"] if _has(c, "color") else "") or "c0"})
    return out


def target(costs, months, fee_bps=DEFAULT_FEE_BPS) -> dict:
    """เป้าซีซัน = (รายเดือน x เดือนที่ Pie ตั้ง) + ครั้งเดียวจบ + ค่าธรรมเนียม

    คืน: monthly (ต่อเดือน) · monthly_total · once · base · fee · total (เป้าที่หลอดต้องวิ่งถึง)
    """
    months = clean_months(months)
    fee_bps = clean_fee_bps(fee_bps)
    rows = _cost_rows(costs)
    monthly = sum(c["amount"] for c in rows if c["every_month"])
    once = sum(c["amount"] for c in rows if not c["every_month"])
    monthly_total = monthly * months
    base = monthly_total + once
    fee = -(-base * fee_bps // 10_000)
    return {"months": months, "fee_bps": fee_bps, "monthly": monthly, "monthly_total": monthly_total,
            "once": once, "base": base, "fee": fee, "total": base + fee}


def segments(costs, months, fee_bps=DEFAULT_FEE_BPS) -> list:
    """ช่วงสีในหลอด: 1 รายจ่าย = 1 ช่วง + ช่วงค่าธรรมเนียมปิดท้าย · รวมทุกช่วง = เป้าซีซัน"""
    t = target(costs, months, fee_bps)
    out = []
    for c in _cost_rows(costs):
        if c["amount"] <= 0:
            continue
        amount = c["amount"] * t["months"] if c["every_month"] else c["amount"]
        out.append({"id": c["id"], "label": c["label"], "color": c["color"], "amount": amount,
                    "every_month": c["every_month"],
                    "pct": round(amount * 100 / t["total"], 2) if t["total"] else 0.0})
    if t["fee"] > 0:
        label = f"ค่าธรรมเนียม {t['fee_bps'] / 100:g}%"
        out.append({"id": None, "label": label, "color": "c0", "amount": t["fee"], "every_month": 0,
                    "pct": round(t["fee"] * 100 / t["total"], 2) if t["total"] else 0.0})
    return out


# ---------------------------------------------------------------- หลอด + ส่วนเกิน

def bar(total, net, carry_in=0) -> dict:
    """หลอดซีซัน — นับเงินที่เข้าเซิฟจริง + ยอดที่ทบมาจากซีซันก่อน

    ส่วนเกิน 100% ไม่ดันหลอดเกิน แต่ออกมาเป็น carry_out ("ทบซีซันหน้า") ตามที่ Pie สั่ง
    """
    total = max(0, int(total or 0))
    have = max(0, int(net or 0)) + max(0, int(carry_in or 0))
    if total <= 0:  # ยังไม่กรอกรายจ่าย = ยังไม่มีเป้า เงินที่เข้ามาถือเป็นยอดทบไว้ก่อน
        return {"total": 0, "have": have, "filled": 0, "pct": 0.0, "left": 0, "carry_out": have, "done": False}
    filled = min(have, total)
    return {"total": total, "have": have, "filled": filled,
            "pct": round(filled * 100 / total, 2), "left": total - filled,
            "carry_out": max(0, have - total), "done": have >= total}


# ---------------------------------------------------------------- ขั้นของแต่ละคน

def tier_of(paid, tiers=DEFAULT_TIERS) -> int:
    """ขั้นจากยอดที่ผู้เล่น "จ่าย" ในซีซันนี้ (ก่อนหักค่าธรรมเนียม) — 0 = ยังไม่ถึงขั้น 1"""
    paid = max(0, int(paid or 0))
    tier = 0
    for i, cut in enumerate(tiers, start=1):
        if paid >= cut:
            tier = i
    return tier


def tier_info(tier) -> dict:
    """ขั้น -> ชื่อ/emoji/โบนัสแต้ม · ขั้น 0 = ยังไม่เป็นสมาชิก"""
    tier = int(tier or 0)
    for t in TIERS:
        if t["tier"] == tier:
            return dict(t)
    return {"tier": 0, "key": "", "emoji": "", "name": "ยังไม่ถึงขั้น", "bonus": 0}


def bonus_pct(tier) -> int:
    """โบนัสแต้มคุกกี้ตามขั้น (T-212 ข้อ 4) — ยังไม่ได้ต่อเข้าการเติมแต้ม ต้องรอ Pie สั่ง"""
    return tier_info(tier)["bonus"]


def next_tier(paid, tiers=DEFAULT_TIERS) -> dict:
    """ขั้นถัดไป + ขาดอีกเท่าไหร่ · ถึงขั้นสูงสุดแล้ว = {}"""
    paid = max(0, int(paid or 0))
    for i, cut in enumerate(tiers, start=1):
        if paid < cut:
            return {"cut": cut, "need": cut - paid, **tier_info(i)}
    return {}


def member_view(paid, net, tier, tiers=DEFAULT_TIERS) -> dict:
    """ยอดของคนหนึ่งในซีซันนี้ — เก็บ 2 ค่าแยกกันตามที่ Pie สั่ง:
    paid = เงินที่จ่ายในซีซันนี้ (คิดขั้น) · net = เงินที่เข้าเซิฟ (คิดหลอด)
    แต้มคุกกี้คงเหลืออยู่ที่ wallets.balance ไม่เกี่ยวกับ 2 ค่านี้ (แต้มเก่าไม่นับเข้าขั้น)
    """
    paid, net = max(0, int(paid or 0)), max(0, int(net or 0))
    reached = tier_of(paid, tiers)
    tier = max(int(tier or 0), reached)  # ขั้นที่บันทึกไว้ไม่ลดกลางทาง
    return {"paid": paid, "net": net, "tier": tier, "reached": reached, **tier_info(tier),
            "next": next_tier(paid, tiers), "bonus": bonus_pct(tier)}


def refunded_tier(paid_after, tiers=DEFAULT_TIERS) -> int:
    """คืนเงินแล้วขั้นเป็นเท่าไหร่ — คิดใหม่จากยอดที่เหลือจริง

    นี่คือข้อยกเว้นเดียวของกฎ "ไม่ลดขั้นกลางทาง": ถ้าคืนเงินแล้วยังได้ขั้นเดิม
    จ่าย-แล้ว-ขอคืน จะกลายเป็นวิธีได้ขั้นฟรี (เหตุผลเต็มใน kb/ref/T-213-season.md)
    """
    return tier_of(paid_after, tiers)


# ------------------------------------------------- ยอดโดเนทก่อนมีระบบซีซัน (ผู้ก่อตั้ง SS1 · T-228)

# Pie 3 ธ.ค. 2026: "ยอดโดเนทคุกกี้จะถูกแปลงขึ้นเป็นสมาชิกในเว็บต่อ นับรวมถึงการโดเนทรถและของอื่นๆด้วย"
#
# ยอดนี้ให้ "ขั้นตั้งต้นของซีซันหน้า + ป้ายผู้ก่อตั้ง" แต่ไม่เข้าหลอดเป้าของซีซันใหม่
# เพราะหลอดนับแต่เงินที่เข้าในซีซันนั้นจริงๆ (ไม่งั้นหลอดจะโม้ว่าได้เงินมาแล้วทั้งที่ยังไม่ได้)
# จึงเก็บแยกตาราง ไม่แตะ season_members / season_pays เลย
#
# 2 ที่มาที่รวมกันเป็นยอดของคนหนึ่ง:
#   web    = ออเดอร์ที่จ่ายผ่านเว็บแล้วแต่ยังไม่ถูกนับเข้าซีซันไหน (= เงินยุคก่อนมีระบบซีซัน)
#   manual = ยอดที่แอดมินกรอกเอง — รถ / ของ / โอนตรง ไม่มีออเดอร์ให้นับ (ตาราง legacy_donations)

LEGACY_SOURCES = (
    {"key": "car", "name": "โดเนทรถ"},
    {"key": "item", "name": "โดเนทของ"},
    {"key": "transfer", "name": "โอนตรง / สลิป"},
    {"key": "other", "name": "อื่นๆ"},
)
LEGACY_BADGE = "ผู้ก่อตั้ง SS1"
LEGACY_KEYS = frozenset(x["key"] for x in LEGACY_SOURCES)


def clean_source(value) -> str:
    """ที่มาของยอดที่กรอกเอง — ไม่ส่งมา = other"""
    key = str(value if value is not None else "").strip() or "other"
    if key not in LEGACY_KEYS:
        raise SeasonError("ที่มาของยอดไม่ถูกต้อง")
    return key


def source_name(key) -> str:
    for x in LEGACY_SOURCES:
        if x["key"] == key:
            return x["name"]
    return "อื่นๆ"


def clean_adjust(value) -> int:
    """ยอดที่กรอกเอง — ติดลบได้ เพื่อหักยอดออกตอนคืนเงินหรือกรอกผิด

    จำเป็นเพราะยอดฝั่งเว็บมาจากออเดอร์จริง แอดมินแก้ไม่ได้
    ออเดอร์ยุคก่อนซีซันที่คืนเงินไปแล้ว บอทมองไม่เห็น (ไม่มี webhook ของ Stripe)
    """
    text = str(value if value is not None else "").strip()
    neg = text.startswith("-")
    satang = clean_amount(text[1:] if neg else text, "ยอดโดเนท")
    return -satang if neg else satang


def clean_discord_id(value) -> int:
    """ไอดี Discord จากช่องกรอก — รับได้ทั้งเลขล้วนและรูปแบบ <@123> ที่วางมาจากดิส"""
    text = str(value if value is not None else "").strip()
    for ch in ("<@!", "<@", ">"):
        text = text.replace(ch, "")
    text = text.strip()
    if not (text.isascii() and text.isdigit()) or not (17 <= len(text) <= 20):
        raise SeasonError("ไอดี Discord ไม่ถูกต้อง (ใส่เลขไอดี 17-20 หลัก)")
    return int(text)


def _num(row, key) -> int:
    """ค่าตัวเลขจาก sqlite3.Row หรือ dict — ไม่มีคอลัมน์ = 0"""
    if not _has(row, key):
        return 0
    try:
        return max(0, int(row[key] or 0))
    except (TypeError, ValueError):
        return 0


def _signed(row, key) -> int:
    """เหมือน _num แต่ติดลบได้ (ยอดที่แอดมินหักออก)"""
    if not _has(row, key):
        return 0
    try:
        return int(row[key] or 0)
    except (TypeError, ValueError):
        return 0


def founder_view(web, manual, tiers=DEFAULT_TIERS) -> dict:
    """ยอดโดเนทก่อนมีระบบซีซันของคนหนึ่ง -> ขั้นตั้งต้น + ป้ายผู้ก่อตั้ง

    ไม่มีกฎ "ไม่ลดขั้น" ที่นี่ เพราะยอดนี้เป็นของที่จบแล้ว คิดใหม่จากยอดจริงได้ตลอด
    """
    web, manual = max(0, int(web or 0)), int(manual or 0)   # กรอกเองติดลบได้ (หักยอดที่คืนเงิน)
    total = max(0, web + manual)
    tier = tier_of(total, tiers)
    return {"web": web, "manual": manual, "total": total, "tier": tier,
            "badge": LEGACY_BADGE if total > 0 else "", **tier_info(tier),
            "next": next_tier(total, tiers)}


def founder_board(rows, tiers=DEFAULT_TIERS) -> list:
    """[{discord_id, web, manual}] -> รายคนพร้อมขั้น เรียงยอดมากไปน้อย

    คนที่ยอดรวมเป็น 0 ถูกตัดออก (ไม่มีอะไรให้แปลงเป็นขั้น)
    """
    out = []
    for r in rows or ():
        if not _has(r, "discord_id"):
            continue
        try:
            uid = int(r["discord_id"])
        except (TypeError, ValueError):
            continue
        view = founder_view(_num(r, "web"), _signed(r, "manual"), tiers)
        if view["total"] <= 0:
            continue
        out.append({"discord_id": uid, **view})
    out.sort(key=lambda x: (-x["total"], x["discord_id"]))
    return out


def founder_summary(board) -> dict:
    """สรุปทั้งกระดาน — จำนวนคน ยอดรวม แยก web/กรอกเอง และจำนวนคนต่อขั้น"""
    board = list(board or ())
    counts = {0: 0}
    for t in TIERS:
        counts[t["tier"]] = 0
    for row in board:
        counts[row["tier"]] = counts.get(row["tier"], 0) + 1
    return {"people": len(board),
            "total": sum(r["total"] for r in board),
            "web": sum(r["web"] for r in board),
            "manual": sum(r["manual"] for r in board),
            "tier_counts": counts}

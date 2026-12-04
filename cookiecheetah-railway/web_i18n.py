"""สลับไทย / อังกฤษ โดยไม่ต้องแก้ทุกจุดที่สร้าง HTML

วิธีทำ: หน้าเว็บสร้างเป็นภาษาไทยตามปกติ แล้วเดินข้อความใน HTML ที่ได้ทีหลัง
เจอข้อความที่มีคำแปลก็ใส่คู่ไทย/อังกฤษลงไปเป็น <span class='th'> กับ <span class='en'>
ตัวสลับเป็น CSS ล้วน (radio #lg-en) ปิด JS แล้วยังอ่านไทยได้ครบเหมือนเดิม

แปลเฉพาะคำของหน้าเว็บ ไม่แตะชื่อของในร้าน ชื่อคน หรือข้อความที่แอดมินพิมพ์เอง —
พวกนั้นเป็นข้อมูล ไม่ใช่คำของระบบ · เมนูโหมดแก้ไขร้านไม่ได้แปล (คนแก้ร้านเป็นคนไทย)
เพิ่มคำแปลได้ที่ EN ด้านล่าง ไม่ต้องไปแก้ไฟล์ที่สร้างหน้า
"""
import html
import re

EN = {
    # เมนู + แถบบน
    "หน้าแรก": "Home", "ร้านคุกกี้": "Cookie shop", "ประวัติการแลก": "Redeem history",
    "ติดต่อแอดมิน": "Contact admin", "เข้าสู่ระบบด้วย Discord": "Sign in with Discord",
    "สว่าง": "Light", "มืด": "Dark", "ตามเครื่อง": "Auto", "คุกกี้ของฉัน": "My cookies",
    "ตะกร้า": "Cart", "ในตะกร้า": "In cart", "ดูตะกร้า": "View cart",
    # หัวข้อในหน้าร้าน
    "มาใหม่": "New arrivals", "ของทั้งหมด": "All items", "หมวดหมู่": "Categories",
    "เลือกสินค้าที่ต้องการ": "Pick what you want", "ทั้งหมดในหมวดนี้": "Everything in this category",
    "เลือกประเภท": "Filter by type", "ทั้งหมด": "All",
    # ตัวกรอง + การเรียง
    "แลกได้ตอนนี้": "Affordable now", "แนะนำ": "Recommended", "ราคาน้อยไปมาก": "Price, low to high",
    "ราคามากไปน้อย": "Price, high to low", "ชื่อ ก–ฮ": "Name A to Z", "อัปเดตล่าสุด": "Recently updated",
    "ล้างตัวกรองทั้งหมด": "Clear all filters", "ล้างตัวกรอง": "Clear filters",
    "ไม่เจอของที่ตรงกับตัวกรอง ·": "Nothing matches these filters ·",
    # สถานะของในร้าน
    "เปิดอยู่": "Open", "เร็วๆ นี้": "Coming soon", "หมดแล้ว": "Sold out", "ใกล้หมดเวลา": "Ending soon",
    "จำกัดต่อคน": "Limited per player", "มีสต็อกจำกัด": "Limited stock",
    "ส่งเข้าเกมเอง": "You collect it in game", "แอดมินส่งให้": "An admin hands it over",
    "แลกไม่ได้": "Cannot redeem", "คุกกี้ไม่พอ": "Not enough cookies",
    "ของตกแต่ง:": "Decoration:",
    # ตะกร้า + การแลก
    "ใส่ตะกร้า": "Add to cart", "ยืนยันแลก": "Confirm", "แลกต่อ": "Keep shopping",
    "ยังไม่มีของในตะกร้า": "Your cart is empty", "ยังไม่เคยแลกของ": "Nothing redeemed yet",
    "กดที่ของที่อยากได้ แล้วกด": "Tap what you want, then press",
    "ชื่อในเกมที่จะรับของ": "In-game name for delivery",
    "ชื่อที่ใช้ล็อกอินเข้าเซิฟ (ไม่ใช่ชื่อตัวละคร)": "The name you log in with, not your character name",
    "รวม": "Total", "คุกกี้เหลือหลังแลก": "Cookies left after", "แลกแล้ว": "Redeemed",
    "ใช้ไป": "Spent", "รอรับ": "Pending",
    # หน้าโดเนท
    "ซื้อกาแฟกับเวลาพัก": "Buy coffee and a little rest", "ให้คนดูแลเซิฟ": "for the person who runs the server",
    "ช่วยออกค่าเช่า": "Chip in", "ขอดูบิลก่อน": "Show me the bill", "บิลของเซิฟ": "Server bills",
    "ช่วยออกค่าเช่าเซิฟ · Cookie Cheetah": "Chip in for the server · Cookie Cheetah",
    "ยังไม่เปิดรอบซีซัน หลอดกับบิลจะขึ้นตอนเปิดรอบใหม่":
        "No season is open yet. The gauge and the bills appear when the next one starts.",
    "เลือกยอดที่ไหว": "Pick what you can spare", "เงินไปไหน": "Where the money goes",
    "ของตอบแทน": "What you get back", "ช่วยแล้วได้อะไรกลับบ้าน": "What you get back",
    # หน้าโดเนท (ข้อความที่เห็นบ่อย)
    "ยังไม่เปิดรอบซีซัน — ยอดที่จ่ายช่วงนี้จะยังไม่ถูกนับเข้าหลอดหรือขั้นสมาชิก":
        "No season is open. Anything paid now will not count toward the gauge or a tier yet.",
    "เซิฟนี้ไม่มีสปอนเซอร์ ค่าเช่าเครื่องออกกันเองทุกเดือน รอบใหม่กำลังจะเปิด":
        "No sponsors here. The rent comes out of our own pockets every month, and a new season is about to open.",
    "ใส่เท่าไหร่ก็ได้ แล้วดูว่าขยับหลอดไปแค่ไหน": "Put in any amount and watch the gauge move",
    "หรือกรอกเอง": "or type your own", "บาท": "baht", "ค่าธรรมเนียม 2%": "2% fee",
    "บิลใบเดียวกับที่จ่ายจริงทุกเดือน": "The same bill we actually pay every month",
    "รายการค่าใช้จ่ายจะขึ้นตอนเปิดรอบใหม่": "The cost list appears when the next season opens",
    "ตอนนี้ยังไม่เปิดให้กรอกยอดเอง เลือกจากรายการข้างล่างได้เลย":
        "Typing your own amount is off right now. Pick one below instead.",
    "ที่พีคสุดของซีซัน": "Season peak", "ยอดที่ยังขาด": "Still needed", "เป้าของซีซัน": "Season goal",
    # ตู้สุ่ม "ตู้คุกกี้" (T-243)
    "ตู้คุกกี้": "Cookie machines", "ตู้มาใหม่": "New machine", "ตู้อื่นในตอนนี้": "Other machines",
    "เข้าตู้นี้": "Open", "ยังไม่มีตู้สุ่ม": "No machines yet",
    "โอกาสเต็มของตู้นี้": "Full odds", "ชั้น": "Tier", "โอกาส": "Odds",
    "ของในชั้นนี้": "What is inside", "ได้ซ้ำ": "Duplicate",
    "ที่ได้ล่าสุดจากตู้นี้": "Your latest pulls",
    "หมุน 1 ครั้ง": "Spin once", "หมุน 10 ครั้ง": "Spin ten", "หมุน 100 ครั้ง": "Spin a hundred",
    "ข้ามเอฟเฟกต์": "Skip", "ลองอีกครั้ง": "Try again", "ปิด": "Close", "หมุนเลย": "Spin now",
    "ยกเลิก": "Cancel", "กำลังหมุน…": "Spinning…", "ได้ของแล้ว": "You got it",
    "การันตีรอบย่อย": "Small guarantee", "การันตีใหญ่": "Big guarantee",
    "คุณหมุนตู้นี้ไปแล้ว": "Your spins here", "ของในตู้ทั้งหมด": "Items in this machine",
    "ราคาต่อครั้ง": "Price per spin", "เปิดอยู่": "Open", "ปิดแล้ว": "Closed",
    "คุกกี้ไม่พอสำหรับชุดนี้": "Not enough cookies for this batch",
    "ตู้นี้หมุนไม่ได้แล้ว ดูอัตราย้อนหลังได้": "This machine is closed. The odds stay visible.",
    "ของในตู้เป็นของตกแต่งเท่านั้น": "Decorations only",
    "ตู้นี้ไม่มีการันตี ทุกครั้งสุ่มตามอัตราในตารางล้วนๆ":
        "No guarantee here. Every spin follows the table.",
    # หน้าแรก / การ์ดโปรโมต
    "หมุนวงล้อฟรี": "Free daily spin", "ไปหมุน": "Spin",
    "หมุนวันละครั้ง ได้คุกกี้ไปแลกของในเกม": "One spin a day. Cookies you can spend in the shop.",
}

# ข้อความที่มีตัวเลขปนอยู่
PATTERNS = (
    (re.compile(r"^เหลือ ([\d,]+) ชิ้น$"), r"\1 left"),
    (re.compile(r"^แลกได้ ([\d,]+) ครั้ง/คน$"), r"\1 per player"),
    (re.compile(r"^ออกจากระบบ \((.+)\)$"), r"Log out (\1)"),
    (re.compile(r"^พบ ([\d,]+) จาก ([\d,]+) รายการ$"), r"\1 of \2 items"),
    # ตู้สุ่ม (T-243) — ประโยคที่ประกอบจากค่าของตู้เอง
    (re.compile(r"^หมุนหนึ่งที ([\d,]+)$"), r"\1 cookies a spin"),
    (re.compile(r"^ลด ([\d,]+)$"), r"save \1"),
    (re.compile(r"^เหลือ ([\d,]+)$"), r"\1 left"),
    (re.compile(r"^เศษคุกกี้ ([\d,]+)$"), r"\1 crumbs"),
    (re.compile(r"^ของ ([\d,]+) ชิ้น$"), r"\1 items"),
    (re.compile(r"^([\d,]+) ชั้น$"), r"\1 tiers"),
    (re.compile(r"^หมุนละ ([\d,]+)$"), r"\1 a spin"),
    (re.compile(r"^การันตีชั้นสูงสุดที่ครั้งที่ ([\d,]+)$"), r"top tier guaranteed on spin \1"),
    (re.compile(r"^อีก ([\d,]+) ครั้งได้(.+)ขึ้นไปแน่นอน$"), r"\1 more spins for \2 or better"),
    (re.compile(r"^อีก ([\d,]+) ครั้งได้(.+)แน่นอน$"), r"\1 more spins for a guaranteed \2"),
    (re.compile(r"^ทุก ([\d,]+) ครั้งได้(.+)ขึ้นไปแน่นอน$"), r"Every \1 spins: \2 or better"),
    (re.compile(r"^ครั้งที่ ([\d,]+) ได้(.+)แน่นอน$"), r"Spin \1 is a guaranteed \2"),
)

# ที่ห้ามแตะ: โค้ด แม่แบบ ชื่อหน้า และช่องในฟอร์ม
_SKIP = re.compile(r"<(script|style|template|title|option|textarea)\b[^>]*>.*?</\1>", re.S | re.I)
_TEXT = re.compile(r">([^<>]+)<")


def english(th: str):
    if th in EN:
        return EN[th]
    for pat, rep in PATTERNS:
        m = pat.match(th)
        if m:
            return m.expand(rep)
    return None


def _swap(m):
    raw = m.group(1)
    th = raw.strip()
    en = english(th)
    if not en:
        return m.group(0)
    lead = raw[:len(raw) - len(raw.lstrip())]
    tail = raw[len(raw.rstrip()):]
    return f">{lead}<span class='th'>{html.escape(th)}</span><span class='en'>{html.escape(en)}</span>{tail}<"


def bilingual(doc: str) -> str:
    """ใส่คู่ไทย/อังกฤษให้ข้อความที่มีคำแปล (ไม่แตะโค้ดกับ attribute)"""
    chunks = _SKIP.sub(lambda m: "\x00" + m.group(0) + "\x00", doc).split("\x00")
    out = []
    for ch in chunks:
        out.append(ch if ch.startswith("<") and _SKIP.fullmatch(ch) else _TEXT.sub(_swap, ch))
    return "".join(out)


# ช่อง radio จริงอยู่หัว <body> (ดู web_ui.shell) ที่นี่เหลือแค่ป้ายที่กดแล้วไปติ๊กช่องนั้น
SWITCH = ("<div class='seg' role='group' aria-label='ภาษา'>"
          "<label for='lg-th'>ไทย</label><label for='lg-en'>EN</label></div>")
SWITCH_INPUTS = ("<input class='vh' type='radio' name='ckLang' id='lg-th' checked>"
                 "<input class='vh' type='radio' name='ckLang' id='lg-en'>")

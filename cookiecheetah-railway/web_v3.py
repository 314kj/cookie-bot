"""หน้าตาเว็บชุดใหม่ (ดำล้วน มีเส้นทาง 4 ขั้น) — Pie เคาะ 24 ธ.ค. 2026

หน้าที่ผู้เล่นเห็นทั้งหมดสร้างจากไฟล์นี้ + assets/v3/app.css + assets/v3/app.js (ข้อความอังกฤษอยู่ใน assets/v3/en.js)
ไฟล์นี้ไม่คิดเงิน ไม่สุ่ม ไม่แตะฐานข้อมูล: รับข้อมูลชุดเดียวกับหน้าเดิม แล้วส่งให้ app.js วาด
API ทุกเส้นยังเป็นของเดิม (/api/checkout /api/wheel /api/gacha/spin /api/donate/* /api/gallery/heart)
หน้าแก้ไขของแอดมินยังใช้หน้าเดิม เปิดด้วย ?edit=1 (web_ui / web_gacha / web_gallery / web_updates) สีดำตาม SKIN ข้างล่าง
"""
import hashlib
import html
import json
import re
from pathlib import Path
from urllib.parse import quote

import web_art
import web_donate as D
import web_guns
import web_weapons
from ranking import baht as rank_baht
from web_gacha import CASE_BODY
from web_ranking import SHOW_AMOUNT
from web_theme import DAY_CSS

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets" / "v3"
FILES = {"app.css": "text/css", "app.js": "text/javascript", "en.js": "text/javascript"}
LOGO, MASCOT, COOKIE = web_art.asset("logo.webp"), web_art.asset("mascot.webp"), web_art.asset("cookie-64.webp")
FONT = ("<link rel='preconnect' href='https://fonts.googleapis.com'><link rel='preconnect' href='https://fonts.gstatic.com' crossorigin>"
        "<link rel='stylesheet' href='https://fonts.googleapis.com/css2?family=Prompt:wght@400;500;600;700&display=swap'>")
_e = html.escape
_VER = {}


def ver(name: str) -> str:
    """ลิงก์ไฟล์พร้อมลายนิ้วมือ: เปลี่ยนไฟล์เมื่อไร ผู้เล่นได้ของใหม่ทันที"""
    if name not in _VER:
        _VER[name] = hashlib.sha256((ASSETS / name).read_bytes()).hexdigest()[:10]
    return f"/v3/{name}?v={_VER[name]}"


def _js(data) -> str:
    return (json.dumps(data, ensure_ascii=False, separators=(",", ":"), default=str)
            .replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


def _pixel_vars() -> str:
    out = {}
    for blk in re.findall(r"\{([^{}]*--px-[^{}]*)\}", DAY_CSS):
        for k, v in re.findall(r"(--px-[\w-]+):([^;}]+)", blk):
            out[k] = v.strip()
    out.update({"--px-sky": "#22335c", "--px-sky-deep": "#182444"})
    return ";".join(f"{k}:{v}" for k, v in out.items())


PIXEL = _pixel_vars()


# ---------------------------------------------------------------- โครงหน้า

def _nav(page: str, meta: dict, user, login: bool, back: str) -> str:
    ed = bool(user and user.get("editor"))
    links = [("home", "/", "ร้านคุกกี้", True), ("gacha", "/gacha", "ตู้คุกกี้", meta.get("gacha_on") or ed),
             ("album", "/album", "สมุดภาพ", meta.get("gallery_on") or ed),
             ("patch", "/updates", "Patch Update", meta.get("updates_on") or ed),
             ("tier", "/updates?v=tier", "Tier อาวุธ", meta.get("tier_on") or ed),
             ("guns", "/updates?v=guns", "Tier ปืน", meta.get("guns_on") or ed),
             ("donate", "/donate", "Donate", meta.get("donate_on")), ("report", "/report", "แจ้งปัญหา", True)]
    items = "".join(f"<a href='{h}'{' class=on aria-current=page' if k == page else ''}>{t}</a>" for k, h, t, on in links if on)
    if user:
        bal = int(user.get("balance") or 0)
        tag, kind = ("a href='/'", "a") if page == "report" else ("button type='button' data-acc", "button")  # หน้าแจ้งปัญหาไม่มี app.js
        acc = (f"<{tag} class='wal' aria-label='บัญชีของฉัน'><img src='{COOKIE}' alt=''><span id='bal'>{bal:,}</span></{kind}>")
    elif login:
        acc = f"<a class='in ol' href='/login?next={_e(quote(back))}'>ล็อกอิน</a>"
    else:
        acc = ""
    return (f"<header class='bar'><nav aria-label='เมนูหลัก'><a class='lg' href='/' aria-label='Cookie Cheetah หน้าแรก'><img src='{LOGO}' alt=''></a>"
            f"<div class='mn' id='mn'>{items}</div><span id='acc'>{acc}</span>"
            "<button class='mb' id='mb' type='button' aria-expanded='false' aria-controls='mn' aria-label='เมนู'>"
            "<svg viewBox='0 0 24 24'><path d='M4 7h16M4 12h16M4 17h16'/></svg></button></nav></header>")


def _notes(meta: dict, notice: str) -> str:
    out = [f"<p class='ann'>{_e(meta['notice'])}</p>"] if meta.get("notice") else []
    if notice:
        inv = (f" <a class='lk' href='{_e(meta['invite_url'])}' target='_blank' rel='noopener'>เข้าดิส</a>"
               if meta.get("invite_url") and "ดิส" in notice else "")
        out.append(f"<p class='ann' role='status'>{_e(notice)}{inv}</p>")
    return f"<div class='wrap anns'>{''.join(out)}</div>" if out else ""


def _foot(meta: dict, user, edit: str) -> str:
    a = [f"<a class='lk' href='/supporters'>ผู้สนับสนุนเซิฟ</a>", "<a class='lk' href='/report'>แจ้งปัญหา</a>"]
    for key, text in (("support_url", "ติดต่อแอดมิน"), ("invite_url", "เข้าดิส")):
        if meta.get(key):
            a.append(f"<a class='lk' href='{_e(meta[key])}' target='_blank' rel='noopener'>{text}</a>")
    if meta.get("beta_on") and meta.get("support_url"):
        a.append(f"<a class='lk' href='{_e(meta['support_url'])}' target='_blank' rel='noopener'>สมัครเทส Beta</a>")
    if edit is not None:  # หน้าแจ้งปัญหายังมีแต่ภาษาไทย
        a.append("<button class='lk' type='button' data-lang>English</button>")
    if user and user.get("editor"):
        if edit:
            a.append(f"<a class='lk' href='{_e(edit)}'>แก้หน้านี้</a>")
        a += ["<a class='lk' href='/season'>จัดการซีซัน</a>", "<a class='lk' href='/donate/items'>รายการ Donate</a>"]
    return f"<footer class='wrap'><span>{_e(meta.get('footer') or 'Cookie Cheetah')}</span>{''.join(a)}</footer>"


DOCK = ("<div class='dock' id='dock' role='status' hidden><span class='dd' aria-hidden='true'><i></i><i></i><i></i><i></i></span>"
        "<span class='dt'><small id='ds'></small><b id='dn'></b></span><button class='go or' id='db' type='button'></button></div>")
X = "<svg viewBox='0 0 24 24'><path d='M6 6l12 12M18 6L6 18'/></svg>"
TAIL = (f"<dialog id='dlg' aria-labelledby='dlt'><button class='x' type='button' data-x aria-label='ปิด'>{X}</button><div id='dc'></div></dialog>"
        "<dialog id='lb' class='lb' aria-label='ดูรูปเต็ม'><div id='lbi'></div><div class='lbb'>"
        "<button type='button' data-ls='-1' aria-label='รูปก่อนหน้า'><svg viewBox='0 0 24 24'><path d='M15 5l-7 7 7 7'/></svg></button>"
        "<span id='lbc'></span><span id='lbh'></span>"
        "<button type='button' data-ls='1' aria-label='รูปถัดไป'><svg viewBox='0 0 24 24'><path d='M9 5l7 7-7 7'/></svg></button>"
        f"<button type='button' data-x aria-label='ปิด'>{X}</button></div></dialog>"
        "<div class='toast' id='toast' role='status' popover='manual' hidden></div>")
SEARCH = "<svg viewBox='0 0 24 24'><circle cx='11' cy='11' r='6.5'/><path d='M16 16l4.5 4.5'/></svg>"
CRUMB = "<div class='cn' aria-hidden='true'><svg viewBox='0 0 120 96'><path d='M60 6C20 34 100 58 60 90'/></svg></div>"


def _user(user) -> dict:
    """ส่งให้หน้าเว็บเท่าที่ใช้ (ของเจ้าของบัญชีเองทั้งหมด)"""
    if not user:
        return None
    keys = ("id", "name", "avatar", "balance", "ingame", "can_redeem", "reason", "caps", "why", "recent", "spin_today",
            "wallet_url", "stats")
    return {k: user.get(k) for k in keys}


def head(title: str) -> str:
    return ("<!doctype html><html lang='th'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<meta name='color-scheme' content='dark'><meta name='theme-color' content='#08080a'><title>{_e(title)}</title>"
            f"<link rel='icon' href='{COOKIE}'>{FONT}<link rel='stylesheet' href='{ver('app.css')}'><style>:root{{{PIXEL}}}</style></head>")


def page(name: str, title: str, body: str, data: dict, *, meta: dict, user, csrf: str, login: bool, notice: str,
         nonce: str, back: str = "/", edit: str = "") -> str:
    state = {"page": name, "csrf": csrf, "user": _user(user), "login": bool(login), "back": back, "ck": COOKIE, "mas": MASCOT,
             "gacha": bool(meta.get("gacha_on")), "donate": bool(meta.get("donate_on")), **data}
    n = _e(nonce)
    return (head(f"{title} | {meta.get('title') or 'Cookie Cheetah'}")
            + f"<body data-page='{name}'>{_nav(name, meta, user, login, back)}{DOCK}{_notes(meta, notice)}"
            f"<main id='{name}' class='wrap pg'>{body}</main>{_foot(meta, user, edit)}{TAIL}"
            f"<script type='application/json' id='state'>{_js(state)}</script>"
            f"<script nonce='{n}' src='{ver('en.js')}'></script><script nonce='{n}' src='{ver('app.js')}'></script></body></html>")


def _hd(title: str, sub: str = "", no: int = 0, hid: str = "", extra: str = "") -> str:
    num = f"<span class='no' data-n='{no}'>{no}</span>" if no else ""
    return (f"<div class='hd'{f' id={hid}' if hid else ''}><div><h2>{num}{title}</h2>"
            + (f"<p class='sub'>{sub}</p>" if sub else "") + f"</div>{extra}</div>")


# ---------------------------------------------------------------- รูปของในร้าน

def _sprite(name: str):
    """ของที่ยังไม่มีรูปอัปไว้: ลองหาไอคอนในเกมจากชื่อ"""
    d = web_weapons.names().get(name.lower())
    if d and d["i"] >= 0:
        return "w", d["i"]
    return ("m", web_weapons.MATS[name]) if name in web_weapons.MATS else ("", -1)


STATE = {"soon": "เร็วๆ นี้", "soldout": "หมดแล้ว", "hot": "ใกล้หมดเวลา"}


def _item(i: dict) -> dict:
    s, n = ("", -1) if i["image_url"] else _sprite(i["name"])
    st = [["หมวด", i["category"] or "อื่นๆ"], ["ส่งของ", "รับในเกมเอง" if i["ckx"] else "แอดมินส่งให้"]]
    if i["stock"] is not None:
        st.append(["เหลือ", f"{i['stock']:,} ชิ้น"])
    if i["limit"]:
        st.append(["แลกได้", f"คนละ {i['limit']:,} ชิ้น"])
    for key, text in (("start", "เปิดให้แลก"), ("end", "แลกได้ถึง")):
        if i.get(key) and (key == "end" or i["state"] == "soon"):
            st.append([text, i[key].strftime("%d/%m %H:%M")])
    return {"code": i["code"], "n": i["name"], "d": i["description"] or "", "p": i["price"], "c": i["category"] or "อื่นๆ",
            "img": i["image_url"], "s": s, "i": n, "st": st, "ckx": i["ckx"], "state": i["state"],
            "tag": STATE.get(i["state"], ""), "ts": i["updated_ts"]}


def _case(colour: str) -> str:
    return f"<svg class='gcs' viewBox='0 0 400 400' aria-hidden='true' style='--m:var(--{_e(colour)})'>{CASE_BODY}</svg>"


def _ic(name: str, z: int) -> str:
    s, i = _sprite(name)
    return f"<i class='ic {s}' style='--z:{z}px;--x:{i % 32};--y:{i // 32}'></i>" if i >= 0 else ""


SCENE = D.SCENE_SVG.format(alt="ห้องคนดูแลเซิฟตอนดึก")


# ---------------------------------------------------------------- ร้านคุกกี้

CLIP = {k: [web_art.asset(f"clip{'-tall' if t else ''}-{k}.{x}") for t in (0, 1) for x in ("mp4", "webp")] for k in ("th", "en")}
CLIP_BOX = (  # คลิปแนะนำเซิฟ: app.js เลือกไฟล์ตามภาษา/ขนาดจอ แล้วค่อยโหลดตอนเลื่อนมาใกล้
    "<section class='vd' id='vd' aria-label='คลิปแนะนำ Cookie Cheetah'><div class='vx'><video id='vv' muted loop playsinline preload='none' tabindex='-1'></video>"
    "<button class='vp' id='vp' type='button' aria-label='เล่นคลิป'><svg viewBox='0 0 24 24'><path d='M8 5l11 7-11 7z'/></svg></button></div>"
    "<div class='vc'><button id='vs' type='button' aria-label='หยุดคลิป'><svg viewBox='0 0 24 24'><path class='pa' d='M8 5v14M16 5v14'/><path class='pl1' d='M8 5l11 7-11 7z'/></svg></button>"
    "<button id='vm' type='button' aria-label='เปิดเสียง'><svg viewBox='0 0 24 24'><path d='M4 9.500v5h3.500L12 18.500v-13L7.500 9.500z'/><path class='so' d='M15.500 9a4.200 4.200 0 0 1 0 6M18 6.500a8 8 0 0 1 0 11'/><path class='sx' d='M16 9.500l5 5M21 9.500l-5 5'/></svg><span id='vt'>เปิดเสียง</span></button>"
    "<input id='vr' type='range' min='0' max='100' step='5' aria-label='ระดับเสียง'></div></section>")


def render_home(items: list, meta: dict, *, albums: list = (), wheel_open: bool = True, **kw) -> str:
    user = kw["user"]
    ed = bool(user and user.get("editor"))
    fan = []

    def card(href, pic, title, sub):
        fan.append((href, pic, title, sub))
    if meta.get("gacha_on") or ed:
        card("/gacha", _case("m3"), "ตู้คุกกี้", "ลุ้นของหายาก")
    if meta.get("donate_on"):
        card("/donate", f"<i class='scn'>{SCENE}</i>", "Donate", "ช่วยค่าเซิฟ รับของตอบแทน")
    if meta.get("gallery_on") or ed:
        shots = [s for a in albums for s in a["shots"]][:3]
        card("/album", ("<i class='stk'>" + "".join(f"<i><img src='{_e(s)}' alt=''></i>" for s in shots) + "</i>") if shots
             else f"<img class='mas' src='{MASCOT}' alt=''>", "สมุดภาพ", "รูปจากผู้เล่น กดหัวใจได้")
    if meta.get("updates_on") or ed:
        card("/updates", f"<img class='mas' src='{MASCOT}' alt=''>", "Patch Update", "Cookie Slicer ตัวช่วยให้เกมลื่น")
    if meta.get("tier_on") or ed:
        card("/updates?v=tier", _ic("Buster Sword", 128), "Tier อาวุธ", "ชิ้นไหนแรงสุด")
    if len(fan) < 5:
        card("/supporters", f"<img class='mas' src='{MASCOT}' alt=''>", "ผู้สนับสนุนเซิฟ", "ขอบคุณทุกคนที่ช่วยกัน")
    mid = (len(fan) - 1) / 2
    cards = "".join(
        f"<a href='{h}' style='--bg:var(--c{(1, 2, 5, 4, 1)[k % 5]});--q:{(k - mid) * 3:.1f}deg;--yy:{abs(k - mid) ** 2 * 5.5:.0f}px'>"
        f"<span class='fim' aria-hidden='true'>{p}</span><b>{t}</b><span>{s}</span></a>" for k, (h, p, t, s) in enumerate(fan))
    body = (
        "<div class='top'><div class='say'><h1>ของดีวนมาให้คว้าทุกวัน</h1><p class='sub'>หมุนวงล้อฟรี เก็บคุกกี้ แล้วแลกของเข้าเกมได้เลย</p>"
        "<button class='go or' type='button' data-j id='hb'>เริ่มเลย</button></div>"
        "<section class='hero'><div class='orb'><div class='ring0' style='width:472px;height:472px'></div>"
        "<div class='ring0' style='width:564px;height:564px'></div><div class='spin'></div>"
        f"<button class='ck0' id='wh' type='button'><img src='{MASCOT}' alt=''><span class='wt' id='wt'></span><b class='wn' id='wn' hidden></b></button></div>"
        "<div class='pan' id='hp'></div></section></div><div class='jr' id='trail'></div>" + CLIP_BOX +
        "<div id='newb'>" + _hd("ของมาใหม่") + "<div class='caps'></div></div>" + CRUMB
        + _hd("เลือกของที่อยากได้", "กดชื่อของเพื่อดูรายละเอียดก่อนแลก", 3, "shop")
        + f"<div class='flt'><label class='sr1'>{SEARCH}<input id='sq' type='search' placeholder='ค้นหาของในร้าน' aria-label='ค้นหาของในร้าน'></label>"
        "<div class='tabs' id='tabs'></div><label class='tk'><input type='checkbox' id='sa'>แลกได้ตอนนี้</label>"
        "<label class='sl'>เรียง<select id='so'><option value=''>แนะนำ</option><option value='a'>ราคาน้อยไปมาก</option>"
        "<option value='d'>ราคามากไปน้อย</option><option value='n'>มาใหม่ก่อน</option></select></label></div><p class='cnt' id='catd' hidden></p>"
        "<div class='shop'><div id='list'></div><aside class='pan' id='sp'></aside></div>" + CRUMB
        + _hd("เข้าเกมไปรับของ", "แลกแล้วไปกดรับในเกมได้เลย ไม่ต้องรีบ", 4, "recv") + "<div class='rcv' id='rv'></div>"
        + _hd("ไปต่อที่ไหนดี") + f"<div class='fan'>{cards}</div>")
    data = {"items": [_item(i) for i in items], "cats": meta.get("cat_info") or {}, "wheel": bool(wheel_open), "clip": CLIP}
    return page("home", "ร้านคุกกี้", body, data, meta=meta, back="/", edit="/?edit=1", **kw)


# ---------------------------------------------------------------- ตู้คุกกี้

def render_gacha(hub: list, machine: dict, meta: dict, **kw) -> str:
    code = machine["code"] if machine else ""
    back = f"/gacha/{code}" if code else "/gacha"
    if not machine:
        body = ("<section class='dh'><h1>ตู้คุกกี้</h1><p class='sub'>ยังไม่มีตู้เปิดตอนนี้ แวะมาใหม่นะ</p>"
                "<p><a class='go gh' href='/'>ไปร้านคุกกี้</a></p></section>")
    else:
        body = ("<section class='gx'><div class='gbox' id='gbox'></div><div class='gin' id='gin'></div></section><div class='jr' id='trail'></div>"
                + _hd("เลือกตู้", "แต่ละตู้มีของคนละแบบ", 2, "ghd2") + "<div class='gls' id='gls'></div>"
                + _hd("ในตู้นี้มีอะไร", "ได้ของซ้ำจะกลายเป็นคุกกี้คืนให้") + "<div id='godd'></div>"
                + _hd("เข้าเกมไปรับของ", "หมุนได้แล้วไปกดรับในเกมได้เลย ไม่ต้องรีบ", 4, "recv") + "<div class='rcv' id='rv'></div>"
                + _hd("ของที่เพิ่งหมุนได้") + "<div id='ghis'></div>")
    slim = {k: v for k, v in machine.items() if k not in ("raw", "stats")} if machine else None
    if slim:  # ของที่ยังไม่มีรูปอัปไว้ ใช้ไอคอนในเกม
        slim["tiers"] = [dict(t, prizes=[dict(p, **({} if p.get("image_url") else dict(zip("si", _sprite(p["name"])))))
                                         for p in t["prizes"]]) for t in slim["tiers"]]
    return page("gacha", machine["name"] if machine else "ตู้คุกกี้", body, {"hub": hub, "m": slim, "case": CASE_BODY},
                meta=meta, back=back, edit=back + "?edit=1", **kw)


# ---------------------------------------------------------------- สมุดภาพ

def render_album(albums: list, album: dict, meta: dict, **kw) -> str:
    code = album["code"] if album else ""
    back = f"/album/{code}" if code else "/album"
    cards = "".join(
        f"<a href='/album/{_e(a['code'])}' class='{'on' if a['code'] == code else ''}'{' aria-current=page' if a['code'] == code else ''}>"
        f"<span class='stk'>{''.join(f'<i><img src={chr(34)}{_e(s)}{chr(34)} alt={chr(34)}{chr(34)}></i>' for s in a['shots'][:3]) or f'<img class=mas src={MASCOT} alt={chr(34)}{chr(34)}>'}</span>"
        f"<b>{_e(a['title'])}</b><small>{_e(a['blurb'] + ', ' if a['blurb'] else '')}{a['count']:,} รูป{'' if a['status'] == 'open' else ' (ยังไม่เปิด)'}</small></a>"
        for a in albums)
    body = ("<section class='dh'><h1>สมุดภาพของพวกเรา</h1><p class='sub'>รูปจากผู้เล่นทุกซีซัน ชอบรูปไหนกดหัวใจให้เลย</p></section>"
            + (f"<div class='als'>{cards}</div>" if albums else "<p class='emp'>ยังไม่มีรูปในสมุดภาพ แวะมาใหม่นะ</p>"))
    if album:
        body += (f"<div class='hd'><h2>{_e(album['title'])}</h2><div class='tabs' id='alo'><button type='button' class='on' data-ao='n'>ใหม่ล่าสุด</button>"
                 "<button type='button' data-ao='h'>หัวใจเยอะสุด</button></div></div><div class='ph' id='ph'></div>")
    body += "<div class='nxt'><b>มีรูปเด็ดในเกมไหม</b><span>ส่งให้คนดูแลเซิฟใน Discord รูปที่ผ่านจะขึ้นหน้านี้</span></div>"
    return page("album", album["title"] if album else "สมุดภาพ", body, {"album": album}, meta=meta, back=back,
                edit=back + "?edit=1", **kw)


# ---------------------------------------------------------------- Patch Update

def _mat(x: str) -> list:
    m = re.match(r"(.*?)(?:\s*[x×]\s*(\d+)|\s+(\d+)\s*ครั้ง)?$", x.strip())
    return [m[1], f"×{m[2]}" if m[2] else f"{m[3]} ครั้ง" if m[3] else "", web_weapons.MATS.get(m[1], -1)]


def _recipe(c: str) -> dict:
    """'ของ x8, ของ x4 / เครื่องมือ: ค้อน / สกิล: เชื่อมโลหะ 7 / หาได้ที่: ร้าน' → ส่วนๆ"""
    out = {"m": [], "x": []}
    for part in filter(None, (x.strip() for x in c.split(" / "))):
        key, _, val = part.partition(": ")
        if not val:
            out["m"] += [_mat(x) for x in part.split(",") if x.strip()]
        else:
            out["x"].append([key, [_mat(x) for x in val.split(",") if x.strip()] if key == "เครื่องมือ" else val])
    return out


def _post(p: dict) -> dict:
    tabs = []
    for t in p["tables"]:
        k = t["head"].index("สูตร") if "สูตร" in t["head"][1:] else 0
        cut = lambda r: [x for i, x in enumerate(r) if i != k or not k]  # noqa: E731
        weapon, rows = t["head"][0] == "อาวุธ", []
        for r in t["rows"]:
            s, i, tier, w = "m", web_weapons.MATS.get(r[0], -1), "", ""
            if weapon:
                names = web_weapons.names()
                d = names.get(r[0].lower()) or names.get(r[0].lower().split(" (")[0])
                s, i, tier, w = ("w", d["i"], d["t"], d["n"]) if d else ("w", -1, "", "")
            v = cut(r)[1:]
            rows.append({"n": r[0], "s": s, "i": i, "t": tier, "w": w, "r": _recipe(r[k]) if k else None, "v": v,
                         "fix": int(weapon and bool(v) and not v[-1].startswith("ซ่อมไม่ได้"))})
        tabs.append({"t": t["title"], "h": cut(t["head"]), "r": rows})
    return {"id": p["id"], "k": p["topic"], "t": p["title"], "s": p["sum"], "n": p["notes"], "tb": tabs,
            "cover": f"/a/{p['cover']}" if p.get("cover") else ""}


def render_patch(data: dict, meta: dict, *, pick: str = "", rev: str = "", **kw) -> str:
    ed = bool(kw["user"] and kw["user"].get("editor"))
    ps = data["patches"]
    cur = next((p for p in ps if p["id"] == pick), ps[0] if ps else None)
    if not cur:
        body = ("<section class='dh'><h1>Patch Update</h1><p class='sub'>ยังไม่มีแพตช์ให้อ่านตอนนี้</p><p><a class='go gh' href='/'>ไปร้านคุกกี้</a></p></section>")
        return page("patch", "Patch Update", body, {"posts": []}, meta=meta, back="/updates", edit="/updates?edit=1", **kw)
    pick_html = ""
    if len(ps) > 1:
        pick_html = "<div class='tabs'>" + "".join(
            f"<a class='{'on' if p is cur else ''}' href='/updates?p={_e(quote(p['id']))}'>{_e(p['title'])}{'' if p.get('live') else ' (ร่าง)'}</a>"
            for p in ps) + "</div>"
    draft = ""
    if ed:
        on = bool(cur.get("live"))
        draft = (f"<div class='nxt adm'><b>{'ผู้เล่นเห็นหน้านี้แล้ว' if on else 'ร่าง ผู้เล่นยังไม่เห็น'}</b><span>แถบนี้เห็นเฉพาะแอดมิน</span>"
                 f"<button class='go gh' type='button' data-pub='live' data-on='{0 if on else 1}'>{'ซ่อนจากผู้เล่น' if on else 'เปิดให้ผู้เล่นเห็น'}</button></div>")
    pics = "".join(_ic(r["n"], 128) for p in cur["posts"] for t in p["tables"] for r in [{"n": x[0]} for x in t["rows"]][:2])
    pics = "".join(re.findall(r"<i class='ic.*?</i>", pics)[:3])
    when = f"<p class='sub'>{_e(cur['date'])}</p>" if cur.get("date") else ""
    body = (f"{draft}<section class='ptop'><div><span class='lab'>Patch Update</span><h1>{_e(cur['title'])}</h1>{when}</div>"
            f"<div class='pic' aria-hidden='true'>{pics}</div></section>{pick_html}<div class='tabs big' id='ptabs'></div><div id='pbody'></div>")
    return page("patch", cur["title"], body, {"posts": [_post(p) for p in cur["posts"]], "patch": cur["id"], "rev": rev, "tier": data["tier"]},
                meta=meta, back="/updates", edit=f"/updates?edit=1&p={quote(cur['id'])}", **kw)


def render_tier(meta: dict, *, tier_live: bool, rev: str = "", **kw) -> str:
    ed = bool(kw["user"] and kw["user"].get("editor"))
    draft = ""
    if ed:
        draft = (f"<div class='nxt adm'><b>{'ผู้เล่นเห็นหน้านี้แล้ว' if tier_live else 'ร่าง ผู้เล่นยังไม่เห็น'}</b><span>แถบนี้เห็นเฉพาะแอดมิน</span>"
                 f"<button class='go gh' type='button' data-pub='tier' data-on='{0 if tier_live else 1}'>{'ซ่อนจากผู้เล่น' if tier_live else 'เปิดให้ผู้เล่นเห็น'}</button></div>")
    body = (f"{draft}<section class='ptop'><div><span class='lab'>Tier อาวุธ</span><h1>ชิ้นไหนแรงสุดในเซิฟ</h1>"
            "<p class='sub'>เลือกตามสกิลที่ถนัด แล้วกดรูปอาวุธเพื่อดูสูตรและค่าพลัง</p></div></section><div class='tabs big' id='tty'></div>"
            f"<div class='flt'><label class='sr1'>{SEARCH}<input id='tq' type='search' placeholder='ค้นหาชื่ออาวุธ' aria-label='ค้นหาชื่ออาวุธ'></label>"
            "<label class='tk'><input type='checkbox' data-tk='craft'>คราฟต์ได้</label><label class='tk'><input type='checkbox' data-tk='fix'>ซ่อมได้</label>"
            "<label class='tk'><input type='checkbox' data-tk='drop'>หาในแมพได้</label><label class='tk cmpt'><input type='checkbox' id='tapc'>กดรูปเพื่อเทียบ</label><label class='sl'>ตระกูล<select id='tf'></select></label>"
            "<label class='sl'>เรียง<select id='ts'><option value='h'>แรงสุดก่อน</option><option value='u'>ทนสุดก่อน</option></select></label></div>"
            "<p class='cnt' id='tn' role='status'></p><div class='tgr'><div id='tm'></div><aside class='pan' id='td'></aside></div><div class='tray' id='tray' hidden></div>"
            f"<p class='crd'>{_e(web_weapons.CREDIT)}</p>")
    d = web_weapons.load()
    return page("tier", "Tier อาวุธ", body, {"items": d["items"], "types": d["types"], "mats": web_weapons.MATS, "rev": rev},
                meta=meta, back="/updates", edit="/updates?edit=1&v=tier", **kw)


def render_guns(meta: dict, *, live: bool, rev: str = "", **kw) -> str:
    draft = ""
    if kw["user"] and kw["user"].get("editor"):
        draft = (f"<div class='nxt adm'><b>{'ผู้เล่นเห็นหน้านี้แล้ว' if live else 'ร่าง ผู้เล่นยังไม่เห็น'}</b><span>แถบนี้เห็นเฉพาะแอดมิน</span>"
                 f"<button class='go gh' type='button' data-pub='guns' data-on='{0 if live else 1}'>{'ซ่อนจากผู้เล่น' if live else 'เปิดให้ผู้เล่นเห็น'}</button></div>")
    body = (f"{draft}<section class='ptop'><div><span class='lab'>Tier ปืน</span><h1>กระบอกไหนน่าพก</h1>"
            "<p class='sub'>Tier เทียบกันในปืนแบบเดียวกัน ดูจากแรงต่อนัด ยิงรัว และจุกระสุน</p></div></section><div class='tabs big' id='tty'></div>"
            f"<div class='flt'><label class='sr1'>{SEARCH}<input id='tq' type='search' placeholder='ค้นหาชื่อปืนหรือกระสุน' aria-label='ค้นหาชื่อปืนหรือกระสุน'></label>"
            "<label class='tk'><input type='checkbox' id='tauto'>ยิงรัวได้</label><label class='tk cmpt'><input type='checkbox' id='tapc'>กดรูปเพื่อเทียบ</label>"
            "<label class='sl'>กระสุน<select id='tf'></select></label><label class='sl'>เรียง<select id='ts'><option value='t'>ดีสุดก่อน</option><option value='h'>แรงสุดก่อน</option>"
            "<option value='f'>ยิงรัวสุดก่อน</option><option value='g'>จุสุดก่อน</option><option value='r'>ไกลสุดก่อน</option><option value='z'>เงียบสุดก่อน</option></select></label></div>"
            "<p class='cnt' id='tn' role='status'></p><div class='tgr'><div id='tm'></div><aside class='pan' id='td'></aside></div><div class='tray' id='tray' hidden></div>"
            f"<p class='crd'>{_e(web_guns.CREDIT)}</p>")
    d = web_guns.load()
    return page("guns", "Tier ปืน", body, {"items": d["items"], "types": d["types"], "rev": rev}, meta=meta, back="/updates?v=guns", **kw)


# ---------------------------------------------------------------- Donate

def render_donate(catalog: dict, meta: dict, *, orders: list, enabled: bool, season: dict, me: dict, **kw) -> str:
    sn = season or {}
    on = bool(sn.get("on"))
    bar = sn.get("bar") or {}
    goal = int(bar.get("total") or 0) if on else 0
    cuts = [int(c) for c in (sn.get("tiers") or D.DEFAULT_TIERS)]
    rows = "".join(f"<dt>{_e(s['label'])}" + (f"<small>ทุกเดือน × {int(sn['months'])} เดือน</small>" if s.get("every_month") else "")
                   + f"</dt><dd>{D._n(s['amount'])} ฿</dd>" for s in sn.get("segments") or []) if goal else ""
    bill = (f"<dl class='st'>{rows}</dl><dl class='st tot'><dt>รวมซีซันนี้</dt><dd class='big'>{D._n(goal)} ฿</dd></dl>" if goal else
            "<p class='sub'>ซีซันนี้ยังไม่ได้ตั้งเป้า ยอดที่ช่วยตอนนี้เก็บเป็นทุนไว้ให้ครบ</p>" if on else
            "<p class='sub'>ยังไม่เปิดรอบซีซัน บิลจะขึ้นตอนเปิดรอบใหม่</p>")
    low, top = int(catalog.get("min") or 0), int(catalog.get("topup_max") or 0)
    body = (
        "<section class='dh'><h1>ซื้อกาแฟกับ<span class='nb'>เวลาพัก</span>ให้คนดูแลเซิฟ</h1><p class='sub'>เซิฟนี้ไม่มีสปอนเซอร์ ค่าเช่าเครื่องออกกันเองทุกเดือน</p></section>"
        "<div class='jr' id='trail'></div>"
        f"<div class='dg'><div class='bx' id='bill'><h3>เงินไปไหน</h3>{bill}</div>"
        "<div class='rg'><svg class='g' viewBox='0 0 100 100' aria-hidden='true'><circle class='a' cx='50' cy='50' r='46.5' pathLength='100'/>"
        "<circle class='b' cx='50' cy='50' r='46.5' pathLength='100'/><circle class='h' cx='50' cy='50' r='46.5' pathLength='100'/></svg>"
        f"<div class='sc'>{SCENE}</div><span class='pc' id='pcw'{'' if goal else ' hidden'}><span id='pc'></span><small>ของค่าเซิฟซีซันนี้</small></span></div>"
        "<div class='bx'><h3 id='rct'></h3><div id='rc' aria-live='polite'></div></div></div>"
        "<div class='hd ctrh' id='give'><h2><span class='no' data-n='1'>1</span><span id='gvt'>เลือกยอดที่ไหว</span></h2></div>"
        "<p class='un' id='un'></p><div id='pick'><div class='bub' id='bub'></div>"
        "<div class='pay'><button class='go or' id='payb' type='button'></button>"
        f"<label>กรอกเอง<input id='own' type='number' min='{max(1, low // 100)}'{f' max={top}' if top else ''} inputmode='numeric' placeholder='500' aria-describedby='ownn'>บาท</label></div></div>"
        "<p class='ownn' id='ownn' role='status'></p><div class='thx' id='thx' hidden></div><div id='ords'></div>"
        "<div class='hd' id='gift'><div><h2><span class='no' data-n='4'>4</span>รับของตอบแทนตามขั้น</h2>"
        "<p class='sub'><span class='nb' id='gsub'>กดการ์ดเพื่อเลือกยอดนั้น</span> <span class='nb'>ของตกแต่งไม่ทำให้ตัวละครแข็งแกร่งขึ้น</span></p></div></div>"
        "<div class='fan tt' id='tiers'></div><div class='rcv' id='dr'></div>"
        "<div class='nxt'><b>ใครช่วยเซิฟไว้บ้าง</b><span>ดูรายชื่อคนที่ช่วยค่าเซิฟเดือนนี้และตลอดกาล</span><a class='go gh' href='/supporters'>ดูผู้สนับสนุน</a></div>")
    tiers = [{"n": t["name"], "c": cuts[i], "g": D.TIER_GIFT[i], "k": list(D.TIER_PERKS[i]), "a": D.TIER_ART[i]}
             for i, t in enumerate(D.TIER_DEFS)]
    data = {"on": on, "goal": goal, "have": int(bar.get("have") or 0), "left": int(bar.get("left") or 0), "pct": float(bar.get("pct") or 0),
            "fee": int(sn.get("fee_bps") or 0) if on else int(catalog.get("fee_bps") or 0), "tiers": tiers, "me": me or {}, "orders": orders, "enabled": bool(enabled),
            "rate": int(catalog.get("rate") or 0), "min": low, "max": top, "people": int(sn.get("people") or 0) if on else 0}
    return page("donate", "Donate", body, data, meta=meta, back="/donate", edit="/donate/items", **kw)


# ---------------------------------------------------------------- ผู้สนับสนุน

def _face(r: dict) -> str:
    t = int(r.get("tier") or 0)
    pic = (f"<img src='{_e(r['avatar'])}' alt='' loading='lazy' referrerpolicy='no-referrer' data-ck>" if r.get("avatar")
           else f"<img src='{COOKIE}' alt=''>")
    return f"<span class='fc t{t}'>{pic}</span>"


def _tags(r: dict, badge: str) -> str:
    out = f"<span class='chip t{int(r['tier'])}'>{_e(r.get('tier_name') or '')}</span>" if r.get("tier") else ""
    return out + (f"<span class='chip'>{_e(badge)}</span>" if r.get("founder") else "")


def render_supporters(data: dict, meta: dict, **kw) -> str:
    view, month, rows = data.get("view") or "month", data.get("month") or "", list(data.get("rows") or ())
    badge = data.get("founder_badge") or ""
    money = lambda r: f"<strong>{rank_baht(r['amount'])} ฿</strong>" if SHOW_AMOUNT else ""  # noqa: E731
    thx = lambda r: _e(r.get("thx") or "ขอบคุณที่ช่วยเลี้ยงเซิฟ")  # noqa: E731
    place = {"gold": 1, "silver": 2, "bronze": 3}
    pod = "".join(f"<li class='p{place[r['medal']]}'>{_face(r)}<b>{_e(r['name'])}</b><span class='chips'>{_tags(r, badge)}</span>"
                  f"{money(r)}<p>{thx(r)}</p><i>{r['rank']}</i></li>" for r in rows if r.get("medal") in place)
    rest = "".join(f"<li><i>{r['rank']}</i>{_face(r)}<span><b>{_e(r['name'])}</b><small>{thx(r)}</small></span>"
                   f"<span class='chips'>{_tags(r, badge)}</span>{money(r)}</li>" for r in rows if r.get("medal") not in place)
    tabs = (f"<div class='tabs big'><a href='/supporters' class='{'on' if view == 'month' else ''}'>รายเดือน</a>"
            f"<a href='/supporters?view=all' class='{'on' if view == 'all' else ''}'>ตลอดกาล</a></div>")
    months = ""
    if view == "month" and len(data.get("months") or ()) > 1:
        months = "<div class='tabs mths'>" + "".join(
            f"<a href='/supporters?m={_e(quote(m['key']))}' class='{'on' if m['key'] == month else ''}'>{_e(m['label'])}</a>" for m in data["months"]) + "</div>"
    give = "<a class='go or' href='/donate'>ไปหน้า Donate</a>" if meta.get("donate_on") else ""
    if rows:
        board = (f"<p class='cnt'>{int(data.get('people') or 0):,} คน {_e(data.get('month_label') or '') if view == 'month' else 'ตลอดกาล'}</p>"
                 + (f"<ol class='pod'>{pod}</ol>" if pod else "") + (f"<ol class='rkl'>{rest}</ol>" if rest else ""))
    else:
        board = f"<div class='emp'><p>{'เดือนนี้' if view == 'month' else 'ตอนนี้'}ยังไม่มีชื่อในหน้านี้ มาเป็นคนแรกกัน</p>{give}</div>"
    body = ("<section class='dh'><h1>ขอบคุณที่ช่วยเลี้ยงเซิฟ</h1><p class='sub'>ยอดทุกบาทเอาไปจ่ายค่าเซิฟจริง</p></section>"
            f"<div class='mid'>{tabs}{months}</div>{board}"
            "<p class='crd'>สีกรอบรูปบอกขั้นสมาชิกสูงสุดที่เคยได้ ยอดที่คืนเงินแล้วไม่นับ ยอดนอกเว็บก่อนมีระบบซีซันนับในตลอดกาลเท่านั้น</p>"
            + (f"<div class='nxt'><b>อยากช่วยด้วย</b><span>เท่าไรก็ได้ ทุกยอดเข้าค่าเซิฟ</span>{give}</div>" if rows and give else ""))
    return page("supporters", "ผู้สนับสนุนเซิฟ", body, {}, meta=meta, back="/supporters", **kw)


# ---------------------------------------------------------------- หน้าแจ้งปัญหา + หน้าแอดมินเดิม

def report_page(raw: str, meta: dict, user, login: bool, nonce: str) -> str:
    """assets/report_page.html (ระบบส่ง console เดิมทั้งหมด) + เมนูและสีของชุดใหม่"""
    css = f"<link rel='icon' href='{COOKIE}'>{FONT}<link rel='stylesheet' href='{ver('app.css')}'><style>{REPORT_CSS}</style></head>"
    raw = raw.replace("</head>", css, 1)
    raw = raw.replace("<!--V3NAV-->", _nav("report", meta, user, login, "/report"), 1)
    raw = raw.replace("<!--V3FOOT-->", _foot(meta, user, None), 1)
    return raw.replace("<script>", f"<script nonce='{_e(nonce)}'>")


REPORT_CSS = (ASSETS / "report.css").read_text(encoding="utf-8")
SKIN = (ASSETS / "skin.css").read_text(encoding="utf-8")

"""หน้าอันดับผู้สนับสนุน /supporters (T-266)

Pie 9 ธ.ค. 2026: โชว์ยอดเงินรายคนต่อสาธารณะ · Ranking รายเดือนและตลอดกาล · ตกแต่งสวย
(ชื่อ มินิโปรไฟล์ ยอดเงิน กรอบตามยศ) + มาสคอตพิเศษอันดับ 1–3

ไฟล์นี้สร้างแค่ HTML/CSS · ข้อมูลมาจาก WebShop.ranking_public ใน bot.py (คิดเลขใน ranking.py)
หน้าไม่มี JS ของตัวเอง: แท็บกับเดือนเป็นลิงก์ธรรมดา (ปิด JS แล้วยังใช้ได้ครบ)
ใช้ชุดสีของธีมแบรนด์เดิม · สีกรอบตามขั้นกับสีเหรียญเป็นสีคงที่ (ต้องเหมือนกันทั้งโหมดสว่าง/มืด)
"""
import html
from urllib.parse import quote

import web_site
from ranking import baht
from web_art import cookie, px
from web_pixel import px_art
from web_ui import notices, shell, win

# Pie 17 ธ.ค. 2026: ปิดยอดเงินในหน้าอันดับ (โชว์แค่ลำดับ ชื่อ ยศ) · อยากเปิดคืนเปลี่ยนเป็น True
SHOW_AMOUNT = False

CSS = """
.rk{display:grid;gap:20px;min-width:0}
.rk > *{min-width:0}
.rk .wc{padding:18px 20px}
.rk__lead{margin:0 0 12px;color:var(--muted)}
.rk__tabs{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
.rk__tab{display:inline-flex;align-items:center;gap:6px;padding:8px 16px;border-radius:var(--r-pill);text-decoration:none;
font:600 15px/1.2 var(--f-ui);color:var(--ink);background:var(--card2);box-shadow:inset 0 0 0 2px var(--line)}
.rk__tab.on{background:var(--teal);color:var(--on-teal);box-shadow:inset 0 0 0 2px var(--outline),var(--sh-sm)}
.rk__months{display:flex;gap:6px;overflow-x:auto;padding:2px 2px 8px;margin:0;list-style:none;scrollbar-width:thin}
.rk__months a{display:block;white-space:nowrap;padding:4px 12px;border-radius:var(--r-pill);text-decoration:none;
font:500 13px/1.5 var(--f-body);color:var(--muted);box-shadow:inset 0 0 0 2px var(--line)}
.rk__months a.on{color:var(--ink);background:var(--card2);box-shadow:inset 0 0 0 2px var(--teal2)}
.rk__sum{display:flex;flex-wrap:wrap;gap:6px 18px;margin:4px 0 0;color:var(--muted);font-size:14px}
.rk__sum b{color:var(--ink);font:600 18px/1 var(--f-ui)}
/* ---- กรอบตามขั้นสมาชิก (สีคงที่ทั้งสองโหมด) ---- */
.rk{--t0:var(--line2);--t1:#D9B48A;--t2:#8A5A36;--t3:#6FB35E;--t4:#E2A82B;
--m1:#F6C744;--m2:#C3CCD6;--m3:#D08A4C}
.rk-av{position:relative;display:inline-grid;place-items:center;flex-shrink:0;width:52px;height:52px;border-radius:50%;
background:var(--card2);box-shadow:0 0 0 3px var(--tc,var(--t0)),0 0 0 5px var(--outline)}
.rk-av .rk-ph{display:none}.rk-av .rk-ph.on,.rk-av.bad .rk-ph{display:block}
.rk-av.bad > img:not(.rk-ph){display:none}
.rk-av img{width:100%;height:100%;border-radius:50%;object-fit:cover}
.rk-av .ck{width:60%;height:60%}
.rk-t1{--tc:var(--t1)}.rk-t2{--tc:var(--t2)}.rk-t3{--tc:var(--t3)}
.rk-t4{--tc:var(--t4)}
.rk-t4 .rk-av,.rk-av.rk-t4{box-shadow:0 0 0 3px var(--t4),0 0 0 5px var(--outline),0 0 14px 2px color-mix(in srgb,var(--t4) 60%,transparent)}
.rk-chip{display:inline-flex;align-items:center;gap:4px;padding:1px 9px;border-radius:var(--r-pill);
font:600 12px/1.7 var(--f-body);background:var(--card2);color:var(--ink);box-shadow:inset 0 0 0 2px var(--tc,var(--line))}
.rk-chip.fd{--tc:var(--teal2);color:var(--teal2)}
/* ---- แท่นอันดับ 1–3 + มาสคอต ---- */
.pod{display:flex;justify-content:center;align-items:flex-end;gap:14px;margin:6px 0 0;padding:0;list-style:none}
.pod > li{flex:0 1 33%;display:grid;justify-items:center;gap:6px;text-align:center;min-width:0}
.pod .rk-g1{order:2}.pod .rk-g2{order:1}.pod .rk-g3{order:3}
.pod__mas{position:relative;width:86px;height:86px}
.pod .rk-g1 .pod__mas{width:112px;height:112px}
.pod__mas .px-art{width:100%;height:100%;image-rendering:pixelated;animation:rkbob 2.8s ease-in-out infinite}
.pod .rk-g2 .pod__mas .px-art{animation-delay:.5s}.pod .rk-g3 .pod__mas .px-art{animation-delay:1s}
.pod__crown{position:absolute;left:50%;top:-14px;translate:-50% 0;color:var(--mc);filter:drop-shadow(2px 2px 0 var(--outline))}
.pod__spark{position:absolute;width:14px;height:14px;opacity:0;animation:rkspark 3s ease-in-out infinite}
.pod__spark.a{left:-6px;top:20%}.pod__spark.b{right:-8px;top:46%;animation-delay:1s}.pod__spark.c{left:8%;bottom:4px;animation-delay:2s}
.pod .rk-av{width:68px;height:68px}
.pod .rk-g1 .rk-av{width:84px;height:84px}
.pod__name{font:600 15px/1.3 var(--f-ui);overflow-wrap:anywhere;max-width:100%}
.pod__amt{font:600 20px/1 var(--f-ui);color:var(--ink)}
.pod .rk-g1 .pod__amt{font-size:24px}
.pod__amt small{font:500 12px/1 var(--f-body);color:var(--muted);margin-left:3px}
.pod__step{width:100%;display:grid;place-items:center;border-radius:14px 14px 0 0;background:var(--mc);
color:#1a1208;font:600 28px/1 var(--f-ui);box-shadow:inset 0 0 0 3px var(--outline),var(--sh-sm)}
.pod .rk-g1 .pod__step{height:84px}.pod .rk-g2 .pod__step{height:62px}.pod .rk-g3 .pod__step{height:46px}
.rk-g1{--mc:var(--m1)}.rk-g2{--mc:var(--m2)}.rk-g3{--mc:var(--m3)}
.pod__chips{display:flex;flex-wrap:wrap;justify-content:center;gap:4px}
@keyframes rkbob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@keyframes rkspark{0%,60%,100%{opacity:0;transform:scale(.5)}75%{opacity:1;transform:scale(1)}}
/* ---- อันดับ 4 ลงไป ---- */
.rkl{display:grid;gap:8px;margin:0;padding:0;list-style:none}
.rkl li{display:grid;grid-template-columns:42px auto minmax(0,1fr) auto;align-items:center;gap:12px;padding:10px 14px;
border-radius:16px;background:var(--card2);box-shadow:inset 0 0 0 2px var(--line)}
.rkl .rk-no{font:600 18px/1 var(--f-ui);color:var(--muted);text-align:center}
.rkl .rk-who{display:grid;gap:3px;min-width:0}
.rkl .rk-who b{font:600 15px/1.3 var(--f-ui);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.rkl .rk-who > span{display:flex;flex-wrap:wrap;gap:4px}
.rkl .rk-amt{font:600 17px/1 var(--f-ui);white-space:nowrap}
.rkl .rk-amt small{font:500 12px/1 var(--f-body);color:var(--muted);margin-left:3px}
.rk__empty{display:grid;justify-items:center;gap:10px;padding:18px 0;text-align:center}
.rk__empty .px-art{width:96px;height:96px;image-rendering:pixelated}
.rk__legend{display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0;list-style:none}
.rk__note{margin:10px 0 0;color:var(--muted);font-size:13px}
@media (max-width:560px){
.pod{gap:8px}
.pod__mas{width:64px;height:64px}.pod .rk-g1 .pod__mas{width:82px;height:82px}
.pod .rk-av{width:52px;height:52px}.pod .rk-g1 .rk-av{width:62px;height:62px}
.pod__amt{font-size:16px}.pod .rk-g1 .pod__amt{font-size:19px}
.pod__name{font-size:13px}
.rkl li{grid-template-columns:30px auto minmax(0,1fr);padding:10px}
.rkl .rk-amt{grid-column:3;justify-self:start}}
@media (prefers-reduced-motion:reduce){.pod__mas .px-art,.pod__spark{animation:none}.pod__spark{opacity:.6}}
/* ---- มาสคอตต่างกันตามอันดับ (T-266 รอบ 2) ---- */
.rk-m{position:relative;display:inline-grid;place-items:center}
.rk-m .px-art{width:100%;height:100%;image-rendering:pixelated}
.rk-m--1{--mc:var(--m1)}.rk-m--2{--mc:var(--m2)}.rk-m--3{--mc:var(--m3)}
/* ที่ 1: ชีต้ามงกุฎทอง มีแสงหมุนรอบตัว + ประกายสามจุด */
.rk-m--1::before{content:"";position:absolute;inset:-14%;border-radius:50%;z-index:-1;
background:conic-gradient(from 0deg,transparent 0 20%,color-mix(in srgb,var(--m1) 70%,transparent) 25%,transparent 30% 70%,color-mix(in srgb,var(--m1) 70%,transparent) 75%,transparent 80%);
animation:rkspin 6s linear infinite;filter:blur(6px)}
/* ที่ 2: คุกกี้หลงรัก มีหัวใจลอยขึ้น */
.rk-m--2 .rk-fl{position:absolute;width:14px;height:14px;color:#E8587A;opacity:0;animation:rkfloat 3.2s ease-out infinite}
.rk-m--2 .rk-fl.a{left:-4px;bottom:30%}.rk-m--2 .rk-fl.b{right:-6px;bottom:40%;animation-delay:1.1s}
.rk-m--2 .rk-fl.c{left:40%;bottom:60%;animation-delay:2.1s}
/* ที่ 3: แมวเหรียญบรอนซ์ มีเหรียญหมุนข้างตัว */
.rk-m--3 .rk-coin{position:absolute;right:-12px;bottom:6px;width:20px;height:20px;animation:rkcoin 2.4s ease-in-out infinite}
.rk-m--3 .rk-coin svg{width:100%;height:100%;image-rendering:pixelated}
/* ที่ 4-10 / 11+ ตัวเล็กในลิสต์ */
.rkl .rk-ms{width:34px;height:34px;flex-shrink:0;transition:transform .25s}
.rkl li:hover .rk-ms{animation:rkhop .5s ease-in-out}
.rk-thx{display:flex;align-items:center;gap:5px;margin:2px 0 0;color:var(--muted);font:500 12.5px/1.4 var(--f-body)}
.rk-thx svg{width:12px;height:12px;color:#E8587A;flex-shrink:0}
.pod .rk-thx{justify-content:center;text-align:center;font-size:12.5px}
.rkl li{grid-template-columns:42px auto 34px minmax(0,1fr) auto}
.rk--noamt .rkl li{grid-template-columns:42px auto 34px minmax(0,1fr)}
@media (max-width:560px){.rk--noamt .rkl li{grid-template-columns:30px auto minmax(0,1fr)}}
@media (max-width:560px){.rkl li{grid-template-columns:30px auto minmax(0,1fr)}.rkl .rk-ms{display:none}}
.rk__thanks{display:grid;justify-items:center;gap:8px;text-align:center;padding:6px 0}
.rk__thanks p{margin:0;font:600 16px/1.5 var(--f-ui)}
.rk__thanks .rk-m{width:72px;height:72px}
@keyframes rkspin{to{transform:rotate(360deg)}}
@keyframes rkfloat{0%{opacity:0;transform:translateY(8px) scale(.6)}25%{opacity:1}100%{opacity:0;transform:translateY(-34px) scale(1.1)}}
@keyframes rkcoin{0%,100%{transform:translateY(0) rotateY(0)}50%{transform:translateY(-6px) rotateY(180deg)}}
@keyframes rkhop{0%,100%{transform:translateY(0)}40%{transform:translateY(-6px) rotate(-6deg)}70%{transform:translateY(0) rotate(4deg)}}
/* ---- motion ตอนเลื่อนลง: ใช้เฉพาะเมื่อ JS ทำงาน (ปิด JS แล้วเห็นครบเหมือนเดิม) ---- */
.rk-js .rk-rev{opacity:0;transform:translateY(22px) scale(.97);
transition:opacity .55s ease var(--d,0s),transform .55s cubic-bezier(.2,.9,.3,1.2) var(--d,0s)}
.rk-js .rk-rev.in{opacity:1;transform:none}
.rk-js .pod .pod__step{transform:scaleY(0);transform-origin:50% 100%;
transition:transform .7s cubic-bezier(.2,.9,.3,1.1) calc(var(--d,0s) + .15s)}
.rk-js .pod .rk-rev.in .pod__step{transform:scaleY(1)}
@media (prefers-reduced-motion:reduce){
.rk-js .rk-rev,.rk-js .pod .pod__step{opacity:1;transform:none;transition:none}
.rk-m--1::before,.rk-m--2 .rk-fl,.rk-m--3 .rk-coin,.rkl li:hover .rk-ms{animation:none}
.rk-m--2 .rk-fl{opacity:.6}}
"""



def _avatar(r: dict, e) -> str:
    # คุกกี้สำรองใส่ไว้ทุกวง: รูปจริงโหลดไม่ขึ้น (JS ใส่คลาส bad) แล้วคุกกี้ขึ้นแทน ไม่เหลือวงกลมว่าง
    ph = cookie(40, "rk-ph")
    inner = (f"<img src='{e(r['avatar'])}' alt='' loading='lazy' referrerpolicy='no-referrer'>{ph}" if r.get("avatar")
             else ph.replace("rk-ph", "rk-ph on"))
    return f"<span class='rk-av rk-t{int(r.get('tier') or 0)}'>{inner}</span>"


def _chips(r: dict, badge: str, e) -> str:
    out = []
    if r.get("tier"):
        out.append(f"<span class='rk-chip rk-t{int(r['tier'])}'>{e(r.get('tier_emoji') or '')} {e(r.get('tier_name') or '')}</span>")
    if r.get("founder"):
        out.append(f"<span class='rk-chip fd'>{e(badge)}</span>")
    return "".join(out)


def _amt(r: dict, cls: str) -> str:
    """ยอดเงินรายคน · ปิดอยู่ (SHOW_AMOUNT) = ไม่ใส่อะไรเลย ไม่ซ่อนด้วย CSS เพื่อไม่ให้ยอดหลุดใน HTML"""
    return f"<span class='{cls}'>{baht(r['amount'])}<small>บาท</small></span>" if SHOW_AMOUNT else ""


def _thx(r: dict, e) -> str:
    """คำขอบคุณใต้ชื่อ: คนละข้อความ (ranking.thanks_map) · ไม่มี = ข้อความกลาง"""
    text = r.get("thx") or "ขอบคุณที่ช่วยเลี้ยงเซิฟ"
    return f"<p class='rk-thx'>{px('heart', 12)}<span>{e(text)}</span></p>"


def _mascot(rank: int, big: bool = False) -> str:
    """มาสคอตต่างกันตามอันดับ: 1 ชีต้ามงกุฎทอง · 2 คุกกี้หลงรัก · 3 แมวมีเหรียญ · 4-10 คุกกี้ยิ้ม · 11+ เหรียญ"""
    if rank == 1:
        sparks = "".join(px_art("px-spark", f"pod__spark {c}") for c in ("a", "b", "c"))
        return (f"<span class='rk-m rk-m--1'>{px('crown', 36, 'pod__crown')}"
                f"{px_art('px-cheetah', 'px-art', 'มาสคอตอันดับ 1')}{sparks}</span>")
    if rank == 2:
        hearts = "".join(f"<span class='rk-fl {c}'>{px('heart', 12)}</span>" for c in ("a", "b", "c"))
        return (f"<span class='rk-m rk-m--2'>{px('crown', 24, 'pod__crown')}"
                f"{px_art('px-cookie-love', 'px-art', 'มาสคอตอันดับ 2')}{hearts}</span>")
    if rank == 3:
        return (f"<span class='rk-m rk-m--3'>{px('crown', 24, 'pod__crown')}"
                f"{px_art('px-cat', 'px-art', 'มาสคอตอันดับ 3')}"
                f"<span class='rk-coin'>{px_art('px-coin', 'px-art')}</span></span>")
    return f"<span class='rk-m rk-ms'>{px_art('px-cookie-happy' if rank <= 10 else 'px-coin', 'px-art')}</span>"


def _podium(rows: list, badge: str, e) -> str:
    items = []
    for n, r in enumerate(rows):
        g = {"gold": 1, "silver": 2, "bronze": 3}.get(r.get("medal") or "")
        if not g:
            continue
        items.append(
            f"<li class='rk-g{g} rk-rev' style='--d:{n * 0.12:.2f}s'>"
            f"<div class='pod__mas'>{_mascot(g)}</div>"
            f"{_avatar(r, e)}"
            f"<b class='pod__name'>{e(r['name'])}</b>"
            f"{_amt(r, 'pod__amt')}"
            f"<span class='pod__chips'>{_chips(r, badge, e)}</span>"
            f"{_thx(r, e)}"
            f"<span class='pod__step'>{r['rank']}</span></li>")
    return f"<ol class='pod' aria-label='อันดับ 1 ถึง 3'>{''.join(items)}</ol>" if items else ""


def _list(rows: list, badge: str, e) -> str:
    items = []
    for n, r in enumerate(x for x in rows if not x.get("medal")):
        items.append(
            f"<li class='rk-rev' style='--d:{min(n, 4) * 0.05:.2f}s'><span class='rk-no'>{r['rank']}</span>"
            f"{_avatar(r, e)}{_mascot(r['rank'])}"
            f"<span class='rk-who'><b>{e(r['name'])}</b><span>{_chips(r, badge, e)}</span>{_thx(r, e)}</span>"
            f"{_amt(r, 'rk-amt')}</li>")
    return f"<ol class='rkl'>{''.join(items)}</ol>" if items else ""


# เลื่อนลงแล้วค่อยโผล่ทีละแถว · ไม่มี JS / ผู้ใช้ปิด animation = เห็นครบเลย
JS = """
(function(){
var root=document.querySelector('.rk');if(!root)return;
// รูปโปรไฟล์โหลดไม่ขึ้น (ลิงก์เสีย / Discord ล่ม) → ขึ้นคุกกี้แทน ไม่เหลือวงกลมว่าง
function bad(img){var a=img.closest&&img.closest('.rk-av');if(a)a.classList.add('bad');}
root.addEventListener('error',function(ev){if(ev.target&&ev.target.tagName==='IMG')bad(ev.target);},true);
root.querySelectorAll(".rk-av > img:not(.rk-ph)").forEach(function(i){if(i.complete&&i.naturalWidth===0)bad(i);});
var els=root.querySelectorAll('.rk-rev');
var calm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
if(calm||!('IntersectionObserver' in window)){return;}
root.classList.add('rk-js');
var io=new IntersectionObserver(function(es){es.forEach(function(x){
if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}});},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
els.forEach(function(el){io.observe(el);});
})();
"""


def render_ranking(data: dict, meta: dict, user: dict = None, csrf: str = "", login: bool = False,
                   notice: str = "", nonce: str = "") -> str:
    e = html.escape
    site = meta.get("site") or web_site.load("")
    meta = dict(meta, site=site)
    view, month = data.get("view") or "month", data.get("month") or ""
    rows = list(data.get("rows") or ())
    badge = data.get("founder_badge") or ""

    tabs = (f"<nav class='rk__tabs' aria-label='ช่วงเวลา'>"
            f"<a class='rk__tab{' on' if view == 'month' else ''}' href='/supporters'"
            f"{' aria-current=page' if view == 'month' else ''}>{px('clock', 24)}รายเดือน</a>"
            f"<a class='rk__tab{' on' if view == 'all' else ''}' href='/supporters?view=all'"
            f"{' aria-current=page' if view == 'all' else ''}>{px('trophy', 24)}ตลอดกาล</a></nav>")
    months = ""
    if view == "month" and len(data.get("months") or ()) > 1:
        chips = "".join(
            f"<li><a class='{'on' if m['key'] == month else ''}' href='/supporters?m={e(quote(m['key']))}'>"
            f"{e(m['label'])}</a></li>" for m in data["months"])
        months = f"<ul class='rk__months' aria-label='เลือกเดือน'>{chips}</ul>"
    span = e(data.get("month_label") or "") if view == "month" else "ตลอดกาล"
    total = f"<span>รวม <b>{baht(data.get('total') or 0)}</b> บาท</span>" if SHOW_AMOUNT else ""
    summary = (f"<p class='rk__sum'><span>ช่วง <b>{span}</b></span>{total}"
               f"<span>จาก <b>{int(data.get('people') or 0):,}</b> คน</span></p>") if rows else ""
    head = (f"<p class='rk__lead'>ขอบคุณทุกคนที่ช่วยเลี้ยงเซิฟ Cookie Cheetah ยอดทุกบาทเอาไปจ่ายค่าเซิฟจริง</p>"
            f"{tabs}{months}{summary}")
    main = [win("อันดับผู้สนับสนุน", head)]

    if rows:
        board = _podium(rows, badge, e) + _list(rows, badge, e)
    else:
        where = "เดือนนี้" if view == "month" else "ตอนนี้"
        cta = ("<a class='rk__tab on' href='/donate'>ไปหน้า Donate</a>" if meta.get("donate_on") else "")
        board = (f"<div class='rk__empty'>{px_art('px-cheetah', 'px-art')}"
                 f"<p>ยังไม่มีใครโดเนท{where} มาเป็นคนแรกกันเถอะ</p>{cta}</div>")
    main.append(win("กระดานอันดับ", board))
    if rows:
        main.append(win("ขอบคุณทุกชื่อ", (
            f"<div class='rk__thanks rk-rev'><span class='rk-m rk-m--1'>{px_art('px-cheetah', 'px-art')}</span>"
            "<p>ขอบคุณทุกคนที่อยู่ในกระดานนี้ และทุกคนที่ช่วยเลี้ยงเซิฟ Cookie Cheetah</p>"
            f"<p class='rk-thx'>{px('heart', 12)}<span>ไม่ว่าจะอยู่อันดับไหน ทุกบาททุกกำลังใจมีความหมายมาก</span></p></div>")))

    legend = "".join(f"<li><span class='rk-chip rk-t{int(t['tier'])}'>{e(t.get('emoji') or '')} {e(t.get('name') or '')}</span></li>"
                     for t in data.get("tier_names") or ())
    note = ("<p class='rk__note'>สีกรอบรูปบอกขั้นสมาชิกสูงสุดที่เคยได้ · ยอดที่คืนเงินแล้วไม่นับ · "
            "ยอดโดเนทนอกเว็บก่อนมีระบบซีซันนับในตลอดกาลเท่านั้น</p>")
    main.append(win("สีกรอบตามขั้นสมาชิก", f"<ul class='rk__legend'>{legend}</ul>{note}"))

    title = "อันดับผู้สนับสนุน · " + (meta.get("title") or "Cookie Shop")
    return shell(active="supporters", title=title, user=user, meta=meta, login=login, editor=False,
                 main=f"<div class='rk{'' if SHOW_AMOUNT else ' rk--noamt'}'>{''.join(main)}</div>", rail="", cats=[], state={"csrf": csrf},
                 page_js=JS, nonce=nonce, notice_html=notices(meta, notice), extra_css=CSS)

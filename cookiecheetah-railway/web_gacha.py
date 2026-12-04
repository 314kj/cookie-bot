"""หน้าตู้สุ่ม "ตู้คุกกี้" (T-243) — หน้ารวมตู้ · หน้าตู้เดี่ยว · หน้าตั้งค่าตู้ของแอดมิน

ไฟล์นี้สร้างแค่ HTML/CSS/JS · การคิดเลขอยู่ใน `gacha.py` · ข้อมูลมาจาก backend ใน bot.py
(`gacha_hub`, `gacha_view`, `gacha_pick_list`) · ของรางวัลเลือกได้เฉพาะของที่อยู่ในร้านอยู่แล้ว

สิ่งที่คนสุ่มเห็น (Pie สั่งตรงๆ): ตารางอัตราเต็มเปิดอยู่ตลอด ไม่ต้องกดลึก · การันตีเขียนเป็นประโยค ·
ตัวนับของตัวเอง · ประวัติที่ได้ล่าสุด · ราคาต่อครั้งและยอดรวมของปุ่ม 10/100 พร้อมส่วนลด

ตัวตู้เป็นรูปเวกเตอร์ (ของตกแต่งอย่างอื่นในเว็บเป็นพิกเซล) ย้อมด้วยตัวแปร `--m` ตัวเดียว
ประกาศ `--m` ที่ `:root` และที่กรอบข้างนอกตู้เท่านั้น ห้ามประกาศซ้ำที่ `.gcase` (จะทับค่าที่ส่งมา)
"""
import html

import gacha
import web_site
from web_art import cookie, px
from web_ui import notices, shell, win

# ตัวตู้: คัดมาจากแบบที่ Pie เคาะ (cookie-ops/designs/t243-brand-4dec/index.html)
# แก้สีให้ใช้ตัวแปรของธีมจริง (--outline/--card/--card2/--pink/--m) · ห้ามแก้ด้วยมือ ให้แก้ที่แบบแล้วคัดมาใหม่
CASE_BODY = '<g fill="none" stroke="var(--outline)" stroke-width="7" stroke-linejoin="round"><rect x="28" y="18" width="344" height="340" rx="20" fill="color-mix(in oklab, var(--m) 20%, var(--card))"/><rect x="52" y="44" width="296" height="230" rx="12" fill="var(--card2)"/></g><g><g class="capsule"><circle cx="110" cy="96" r="27" fill="var(--m)" stroke="var(--outline)" stroke-width="5"/><path d="M83 96 H137" stroke="var(--outline)" stroke-width="4"/></g><g class="capsule"><circle cx="178" cy="92" r="27" fill="var(--pink)" stroke="var(--outline)" stroke-width="5"/><path d="M151 92 H205" stroke="var(--outline)" stroke-width="4"/></g><g class="capsule"><circle cx="246" cy="98" r="27" fill="var(--card)" stroke="var(--outline)" stroke-width="5"/><path d="M219 98 H273" stroke="var(--outline)" stroke-width="4"/></g><g class="capsule"><circle cx="305" cy="92" r="27" fill="var(--m)" stroke="var(--outline)" stroke-width="5"/><path d="M278 92 H332" stroke="var(--outline)" stroke-width="4"/></g><g class="capsule"><circle cx="92" cy="162" r="27" fill="var(--pink)" stroke="var(--outline)" stroke-width="5"/><path d="M65 162 H119" stroke="var(--outline)" stroke-width="4"/></g><g class="capsule"><circle cx="158" cy="166" r="27" fill="var(--m)" stroke="var(--outline)" stroke-width="5"/><path d="M131 166 H185" stroke="var(--outline)" stroke-width="4"/></g><g class="capsule"><circle cx="224" cy="160" r="27" fill="var(--muted)" stroke="var(--outline)" stroke-width="5"/><path d="M197 160 H251" stroke="var(--outline)" stroke-width="4"/></g><g class="capsule"><circle cx="290" cy="164" r="27" fill="var(--pink)" stroke="var(--outline)" stroke-width="5"/><path d="M263 164 H317" stroke="var(--outline)" stroke-width="4"/></g><g class="capsule"><circle cx="120" cy="226" r="27" fill="var(--m)" stroke="var(--outline)" stroke-width="5"/><path d="M93 226 H147" stroke="var(--outline)" stroke-width="4"/></g><g class="capsule"><circle cx="188" cy="230" r="27" fill="var(--card)" stroke="var(--outline)" stroke-width="5"/><path d="M161 230 H215" stroke="var(--outline)" stroke-width="4"/></g><g class="capsule"><circle cx="256" cy="224" r="27" fill="var(--pink)" stroke="var(--outline)" stroke-width="5"/><path d="M229 224 H283" stroke="var(--outline)" stroke-width="4"/></g></g><g fill="none" stroke="var(--outline)" stroke-width="7" stroke-linejoin="round"><rect x="146" y="312" width="108" height="34" rx="10" fill="var(--card2)"/><circle cx="316" cy="322" r="27" fill="var(--m)"/><path d="M316 322 336 306"/><path d="M70 358v34M330 358v34"/></g><circle cx="316" cy="322" r="5" fill="var(--outline)"/><g class="spark" fill="var(--m)"><path d="M66 300c2 14 8 20 22 22c-14 2-20 8-22 22c-2-14-8-20-22-22c14-2 20-8 22-22Z"/></g>'


def case(colour: str = "m1", cls: str = "", label: str = "") -> str:
    """ตัวตู้ · สีมาจากกรอบข้างนอก (style="--m: var(--mN)") ไม่ใช่จาก .gcase เอง"""
    e = html.escape
    tag = (f" role='img' aria-label='{e(label)}'" if label else " aria-hidden='true' focusable='false'")
    c = ("gcase " + cls).strip()
    return f"<span class='gcolour' style='--m:var(--{e(colour)})'><svg class='{e(c)}' viewBox='0 0 400 450'{tag}>{CASE_BODY}</svg></span>"


# ---------------------------------------------------------------- CSS

GCSS = """
/* 5 สีตู้จากแบบที่ Pie เคาะ · ชุดโหมดมืดแยก (ชนะด้วย specificity เหมือนธีมหลัก) */
:root{--m1:#D26000;--m2:#4E8795;--m3:#6E8F52;--m4:#B04A3C;--m5:#7A6AA0;--m:var(--m1)}
:root:has(#th-dark:checked){--m1:#FF7A3D;--m2:#6FB0C0;--m3:#94B978;--m4:#D97467;--m5:#A696CC}
.gmain{display:grid;gap:20px;min-width:0}
.gcolour{display:block}
.gcase{display:block;width:100%;max-width:var(--case-w,280px);height:auto;margin:0 auto}
.gcase.mini{max-width:132px}
@keyframes gbob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@keyframes gtw{0%,100%{opacity:.35}50%{opacity:1}}
.gcase .capsule{animation:gbob 4.6s ease-in-out infinite}
.gcase .capsule:nth-child(2n){animation-duration:5.6s;animation-delay:-1.2s}
.gcase .capsule:nth-child(3n){animation-duration:6.4s;animation-delay:-2.4s}
.gcase .spark{animation:gtw 5s ease-in-out infinite}
/* หน้ารวมตู้ */
.ghero{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:24px;align-items:center}
.ggrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:18px;margin:4px 0 0}
.gmach{display:flex;flex-direction:column;overflow:hidden;text-align:center;background:var(--card);
border:var(--cut) solid var(--chrome);border-radius:var(--r-card);box-shadow:var(--sh);color:var(--ink);
text-decoration:none}
.gmach:hover{translate:0 -2px}
.gmach .pic{display:block;padding:14px 14px 4px;background:var(--card2)}
.gmach .tx{padding:12px 14px 16px;display:grid;gap:4px}
.gmach h3{font-size:16px;margin:0}
.gmach .cost{font-family:var(--f-ui);color:var(--teal2);font-weight:600;display:flex;gap:6px;
align-items:center;justify-content:center}
.gmach small{color:var(--muted);font-size:12.5px}
.gmach.off{opacity:.72}
/* ป้ายสถานะ */
.gtag{display:inline-flex;align-items:center;gap:6px;padding:4px 12px;border-radius:var(--r-pill);
font:700 12.5px/1.4 var(--f-body);background:var(--pink);color:var(--outline);
box-shadow:inset 0 0 0 2px var(--outline)}
.gtag.off{background:var(--card2);color:var(--muted);box-shadow:inset 0 0 0 2px var(--line)}
.gtag.draft{background:var(--card2);color:var(--teal2)}
/* หน้าตู้เดี่ยว */
.gbig{font-family:var(--f-ui);font-size:26px;font-weight:600;margin:10px 0 2px;display:flex;gap:8px;
align-items:center;flex-wrap:wrap}
.gspins{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0 0}
.gspins .btn{display:flex;gap:7px;align-items:center}
.gspins .btn small{font-weight:400;opacity:.8}
.gsave{display:inline-flex;align-items:center;gap:4px;padding:2px 8px;border-radius:var(--r-pill);
background:var(--card2);color:var(--teal2);font:700 11.5px/1.5 var(--f-body);box-shadow:inset 0 0 0 2px var(--line)}
.gpity{margin:18px 0 0}
.gpity b{font-family:var(--f-body)}
.gbar{height:14px;border-radius:var(--r-pill);background:var(--card2);overflow:hidden;
box-shadow:inset 0 0 0 2px var(--outline);margin:8px 0 0}
.gbar i{display:block;height:100%;background:var(--m);transform-origin:left center;
transition:transform .35s ease}
.godds{display:grid;gap:8px;margin:16px 0 0}
.godd{display:grid;grid-template-columns:18px minmax(0,1fr) auto;gap:12px;align-items:center;
font-size:14.5px;margin:0}
.godd i{display:block;width:18px;height:18px;border-radius:6px;box-shadow:inset 0 0 0 2px var(--outline)}
.godd b{font-family:var(--f-ui);font-weight:600}
.gnums{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:16px 0 0}
.gnums div{background:var(--card2);border-radius:14px;padding:10px 14px}
.gnums small{display:block;color:var(--muted);font-size:12.5px}
.gnums b{font:600 26px/1.2 var(--f-ui);color:var(--teal2)}
/* ตารางอัตราเต็ม */
.gtab{width:100%;border-collapse:collapse;font-size:14px}
.gtab th,.gtab td{padding:10px 8px;text-align:left;border-bottom:2px dashed var(--line);vertical-align:top}
.gtab th{font:700 12.5px/1.4 var(--f-body);color:var(--muted)}
.gtab td.r,.gtab th.r{text-align:right;white-space:nowrap}
.gtab tr:last-child td{border-bottom:0}
.gtab b{font-family:var(--f-ui);font-weight:600}
.gdot{display:inline-block;width:14px;height:14px;border-radius:5px;vertical-align:-2px;
box-shadow:inset 0 0 0 2px var(--outline)}
.gpanel .wc{padding:18px 20px}
.gpool{display:flex;flex-wrap:wrap;gap:6px;margin:0;padding:0;list-style:none}
.gpool li{display:inline-flex;align-items:center;gap:6px;padding:3px 10px;border-radius:var(--r-pill);
background:var(--card2);font-size:13px;box-shadow:inset 0 0 0 2px var(--line)}
.gpool li img{width:20px;height:20px;border-radius:5px;object-fit:cover}
.gpool li.have{color:var(--muted)}
.gpool li.have::after{content:"มีแล้ว";font-size:11px;opacity:.8}
.gpool li.gone{opacity:.5;text-decoration:line-through}
/* ประวัติ */
.ghist{display:grid;gap:6px;margin:0;padding:0;list-style:none;font-size:14px}
.ghist li{display:grid;grid-template-columns:18px minmax(0,1fr) auto;gap:10px;align-items:center;
padding:6px 0;border-bottom:2px dashed var(--line)}
.ghist li:last-child{border-bottom:0}
.ghist i{display:block;width:18px;height:18px;border-radius:6px;box-shadow:inset 0 0 0 2px var(--outline)}
.ghist time{color:var(--muted);font-size:12.5px}
/* กล่องหมุน */
#gDlg::backdrop,#gAsk::backdrop{background:rgba(26,22,19,.55)}
/* เว้นขอบในกล่อง ไม่งั้นการ์ดของที่สุ่มได้ชนขอบจอ (Pie 4 ธ.ค.) */
.gdlg{display:grid;gap:14px;text-align:center;min-width:0;width:min(520px,100%);padding:0 18px 18px}
.gdlg>h3{margin:0 -18px}
.gstage{position:relative;display:grid;place-items:center;padding:8px 0 0;min-height:150px}
.gstage .gcase{max-width:160px}
.gspin .gstage .gcolour{animation:gshake .5s ease-in-out infinite}
@keyframes gshake{0%,100%{transform:translateX(0)}25%{transform:translateX(-4px)}75%{transform:translateX(4px)}}
.gball{position:absolute;bottom:6px;left:50%;width:46px;height:46px;border-radius:50%;background:var(--m);
box-shadow:inset 0 0 0 3px var(--outline);opacity:0;transform:translateX(-50%)}
.gspin .gball{animation:gdrop 1.1s ease-out .25s both}
@keyframes gdrop{0%{opacity:0;transform:translate(-50%,-70px) scale(.6)}
60%{opacity:1;transform:translate(-50%,0) scale(1)}100%{opacity:1;transform:translate(-50%,0) scale(1)}}
.gflash{position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle,var(--m) 0%,transparent 70%);
opacity:0;pointer-events:none}
.gpop .gflash{animation:gflash .9s ease-out both}
@keyframes gflash{0%{opacity:0;transform:scale(.4)}45%{opacity:.85;transform:scale(1.1)}
100%{opacity:0;transform:scale(1.5)}}
.gres{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin:0;padding:2px;
list-style:none;text-align:left;max-height:46vh;overflow-y:auto;overflow-x:hidden;min-width:0}
.gres li{min-width:0}
.gres li b,.gres li small{overflow-wrap:anywhere}
.gres li{display:grid;gap:2px;padding:10px 12px;border-radius:14px;background:var(--card2);
box-shadow:inset 0 0 0 2px var(--line);font-size:13.5px;animation:gpop .3s ease-out both}
@keyframes gpop{from{opacity:0;transform:scale(.86)}to{opacity:1;transform:scale(1)}}
.gres li.new{box-shadow:inset 0 0 0 3px var(--teal)}
.gres li img{width:38px;height:38px;border-radius:8px;object-fit:cover;box-shadow:inset 0 0 0 2px var(--line)}
.gres li b{font-family:var(--f-body);font-size:14px}
.gres li small{color:var(--muted);font-size:12px}
.gsum{margin:0;font-weight:700}
.gerr{color:var(--bad);font-size:14px;margin:0;min-height:20px}
.gok{color:var(--teal2);font-size:14px;margin:0;min-height:20px}
/* หน้าตั้งค่าตู้ (แอดมิน) */
.gform{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px}
.gform .fld input,.gform .fld select,.gform .fld textarea{width:100%;box-sizing:border-box}
.gform .fld.w{grid-column:1/-1}
.gsw label span{border-radius:50%;box-shadow:inset 0 0 0 2px var(--outline)}
.gsw input:checked+span{box-shadow:inset 0 0 0 2px var(--outline),0 0 0 3px var(--teal)}
.gtier{border:2px dashed var(--line);border-radius:16px;padding:12px 14px;margin:0 0 12px;display:grid;gap:10px}
.gtier .head{display:flex;gap:10px;align-items:flex-end;flex-wrap:wrap}
.gtier .head .fld{flex:1 1 130px;margin:0}
.gtier .plist{display:grid;gap:6px;margin:0;padding:0;list-style:none}
.gtier .plist li{display:grid;grid-template-columns:minmax(0,1fr) 78px 86px 34px;gap:8px;align-items:center;
font-size:13.5px}
.gtier .plist li span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.gtier .plist input{width:100%;box-sizing:border-box}
.gadd{display:flex;gap:8px;align-items:flex-end;flex-wrap:wrap}
.gadd select{flex:1 1 220px;box-sizing:border-box}
.gsumline{display:flex;gap:14px;flex-wrap:wrap;align-items:center;font-weight:700;margin:10px 0 0}
.gsumline .bad{color:var(--bad)}
.gnote{margin:12px 0 0;padding:10px 14px;background:var(--card2);border-radius:14px;font-size:13.5px;
color:var(--muted)}
.gnote b{color:var(--ink)}
@media (max-width:880px){.ghero{grid-template-columns:minmax(0,1fr)}}
@media (max-width:640px){.gtier .plist li{grid-template-columns:minmax(0,1fr) 1fr 1fr 34px}
.gtab,.gtab th,.gtab td{font-size:13px}}
"""


# ---------------------------------------------------------------- ชิ้นส่วนที่ใช้ซ้ำ

def _money(n: int) -> str:
    return f"<span class='money'>{int(n):,}{cookie(20)}</span>"


def _tag(m: dict) -> str:
    cls = {"open": "", "closed": "off", "draft": "draft"}.get(m["status"], "")
    text = {"open": "เปิดอยู่", "closed": "ปิดแล้ว", "draft": "ยังไม่เปิด (เห็นเฉพาะแอดมิน)"}.get(
        m["status"], m["status"])
    return f"<span class='gtag {cls}'>{px('gift' if m['status'] == 'open' else 'info-box', 12)}{text}</span>"


def _rules(m: dict) -> str:
    """การันตีของตู้ เขียนเป็นประโยค (ไม่ใช่ตัวเลขลอยๆ)"""
    e = html.escape
    out = []
    if m.get("soft_every") and m.get("soft_min_tier"):
        name = next((t["name"] for t in m.get("tiers") or [] if t["tier"] == m["soft_min_tier"]),
                    f"ชั้น {m['soft_min_tier']}")
        out.append(f"ทุก {m['soft_every']} ครั้ง ได้{e(name)}ขึ้นไปแน่นอน")
    if m.get("hard_at") and m.get("hard_tier"):
        name = next((t["name"] for t in m.get("tiers") or [] if t["tier"] == m["hard_tier"]),
                    f"ชั้น {m['hard_tier']}")
        out.append(f"ครั้งที่ {m['hard_at']} ได้{e(name)}แน่นอน")
    if not out:
        return "<p class='gnote'>ตู้นี้ไม่มีการันตี ทุกครั้งสุ่มตามอัตราในตารางล้วนๆ</p>"
    return "<ul class='gpool' style='gap:8px'>" + "".join(f"<li>{px('crown', 12)}{r}</li>" for r in out) + "</ul>"


def _odds(m: dict) -> str:
    e = html.escape
    rows = []
    for t in m["tiers"]:
        out = " <small style='color:var(--muted)'>หมดชั่วคราว</small>" if t.get("out") else ""
        rows.append(f"<p class='godd'><i class='{e(t['colour'])}'></i><span>{e(t['name'])}{out}</span>"
                    f"<b>{e(t['rate'])}</b></p>")
    return f"<div class='godds'>{''.join(rows)}</div>"


def _pool_list(t: dict) -> str:
    e = html.escape
    out = []
    for p in t["prizes"]:
        cls = "gone" if p.get("gone") else ("have" if p.get("owned") else "")
        img = (f"<img src='{e(p['image_url'])}' alt='' loading='lazy'>" if p.get("image_url") else px("gift", 12))
        left = "" if p.get("stock", -1) < 0 else f" <small>เหลือ {int(p['stock']):,}</small>"
        out.append(f"<li class='{cls}'>{img}{e(p['name'])}{left}</li>")
    return f"<ul class='gpool'>{''.join(out)}</ul>"


def _rate_table(m: dict) -> str:
    """ตารางอัตราเต็ม — เปิดดูได้ตลอดบนหน้าตู้ ไม่ต้องกดลึก (Pie สั่ง)"""
    e = html.escape
    rows = []
    for t in m["tiers"]:
        out = " <small style='color:var(--muted)'>หมดชั่วคราว</small>" if t.get("out") else ""
        rows.append(f"<tr><td><i class='gdot {e(t['colour'])}'></i> <b>{e(t['name'])}</b>{out}</td>"
                    f"<td class='r'><b>{e(t['rate'])}</b></td>"
                    f"<td>{_pool_list(t)}</td>"
                    f"<td class='r'>{int(t['dup_crumbs']):,}{cookie(18)}</td></tr>")
    return ("<div style='overflow-x:auto'><table class='gtab'><thead><tr><th>ชั้น</th><th class='r'>โอกาส</th>"
            "<th>ของในชั้นนี้</th><th class='r'>ได้ซ้ำ</th></tr></thead><tbody>"
            + "".join(rows) + "</tbody></table></div>")


def _history(m: dict) -> str:
    e = html.escape
    if not m.get("rolls"):
        return ""
    colour = {t["tier"]: t["colour"] for t in m["tiers"]}
    rows = []
    for r in m["rolls"]:
        what = (f"เศษคุกกี้ {int(r['crumbs']):,}" if r["dup"] else e(r["name"] or "—"))
        tail = "<small>(ได้ซ้ำ)</small>" if r["dup"] else ""
        rows.append(f"<li><i class='{e(colour.get(r['tier'], 'c0'))}'></i><span>{what} {tail}</span>"
                    f"<time>{e(r['when'])}</time></li>")
    return win("ที่ได้ล่าสุดจากตู้นี้", f"<ul class='ghist'>{''.join(rows)}</ul>", "gpanel")


# ---------------------------------------------------------------- หน้าตั้งค่าตู้ (แอดมิน)

def _admin_panel(m, picks: list) -> str:
    """ฟอร์มสร้าง/แก้ตู้ — ตัวฟอร์มชั้นกับของสร้างด้วย JS (เพิ่ม/ลบแถวได้) ค่าตั้งต้นมาจาก state"""
    e = html.escape
    raw = (m or {}).get("raw") or {}
    new = m is None
    now_status = raw.get("status") or "draft"
    stat = "".join(f"<option value='{e(k)}'{' selected' if k == now_status else ''}>"
                   f"{e(gacha.STATUS_TEXT[k])}</option>" for k in gacha.STATUSES)
    picks_opts = "".join(f"<option value='{e(p['code'])}'>{e(p['name'])} · {p['price']:,} 🍪</option>"
                         for p in picks or [])
    sw = "".join(
        f"<label title='{e(gacha.COLOUR_TEXT[c])}'><input type='radio' name='colour' value='{e(c)}'"
        f"{' checked' if (raw.get('colour') or 'm1') == c else ''} aria-label='สี {e(gacha.COLOUR_TEXT[c])}'>"
        f"<span style='background:var(--{e(c)})'></span></label>" for c in gacha.COLOURS)
    head = (f"<form id='gaForm' class='gform'>"
            f"<label class='fld'>รหัสตู้ (ใช้ในลิงก์)<input name='code' maxlength='24' spellcheck='false' "
            f"value='{e(raw.get('code') or '')}' placeholder='เช่น cookie-s1'></label>"
            f"<label class='fld'>ชื่อตู้<input name='name' maxlength='60' value='{e(raw.get('name') or '')}' "
            f"placeholder='เช่น ตู้คุกกี้ ซีซัน 1'></label>"
            f"<label class='fld w'>คำโปรย (ขึ้นใต้ชื่อตู้)<input name='blurb' maxlength='200' "
            f"value='{e(raw.get('blurb') or '')}'></label>"
            f"<label class='fld'>ราคาต่อ 1 ครั้ง (คุกกี้)<input name='price' inputmode='numeric' "
            f"value='{int(raw.get('price') or 100)}'></label>"
            f"<label class='fld'>ส่วนลดหมุน 10 ครั้ง (%)<input name='bulk10_pct' inputmode='numeric' "
            f"value='{int(raw.get('bulk10_pct') or 0)}'></label>"
            f"<label class='fld'>ส่วนลดหมุน 100 ครั้ง (%)<input name='bulk100_pct' inputmode='numeric' "
            f"value='{int(raw.get('bulk100_pct') or 0)}'></label>"
            f"<label class='fld'>สถานะ<select name='status'>{stat}</select></label>"
            f"<label class='fld'>ลำดับในหน้ารวม<input name='sort' inputmode='numeric' "
            f"value='{int(raw.get('sort') or 0)}'></label>"
            f"<div class='fld w'><span>สีตู้</span><div class='swatches gsw'>{sw}</div></div>"
            f"<label class='fld'>การันตีทุกกี่ครั้ง (0 = ไม่มี)<input name='soft_every' inputmode='numeric' "
            f"value='{int(raw.get('soft_every') or 0)}'></label>"
            f"<label class='fld'>การันตีชั้นที่ (เลขชั้น)<input name='soft_min_tier' inputmode='numeric' "
            f"value='{int(raw.get('soft_min_tier') or 0)}'><small>ชั้น 1 = ชั้นล่างสุด</small></label>"
            f"<label class='fld'>การันตีใหญ่ที่ครั้งที่ (0 = ไม่มี)<input name='hard_at' inputmode='numeric' "
            f"value='{int(raw.get('hard_at') or 0)}'></label>"
            f"<label class='fld'>การันตีใหญ่ได้ชั้นที่<input name='hard_tier' inputmode='numeric' "
            f"value='{int(raw.get('hard_tier') or 0)}'></label>"
            f"</form>")
    tiers = ("<h3 style='margin:18px 0 8px;font-size:15px'>ชั้นของรางวัลกับของในชั้น</h3>"
             "<div id='gaTiers'></div>"
             f"<div class='gadd'><select id='gaPick' aria-label='ของในร้านที่จะเพิ่ม'>"
             f"<option value=''>— เลือกของจากในร้าน —</option>{picks_opts}</select>"
             "<select id='gaPickTier' aria-label='ใส่เข้าชั้นไหน'></select>"
             "<button class='btn alt' id='gaAddPrize' type='button'>เพิ่มของเข้าชั้น</button>"
             "<button class='btn alt' id='gaAddTier' type='button'>เพิ่มชั้น</button></div>"
             "<p class='gsumline'><span>โอกาสรวม <b id='gaSum'>0%</b></span>"
             "<span>ของในตู้ <b id='gaCount'>0</b> ชิ้น</span></p>")
    acts = ("<div class='acts' style='padding:14px 0 0'>"
            "<button class='btn' id='gaSave' type='button'>" + ("สร้างตู้" if new else "บันทึกตู้") + "</button>"
            + ("" if new else "<button class='btn alt' id='gaClose' type='button'>ปิดตู้ไว้ก่อน</button>"
                              "<button class='btn alt' id='gaOpen' type='button'>เปิดตู้</button>"
                              "<button class='btn danger' id='gaDel' type='button'>ลบตู้</button>")
            + "</div><p id='gaMsg' class='gok' role='status'></p><p id='gaErr' class='gerr' role='alert'></p>")
    note = ("<p class='gnote'>ของในตู้เลือกได้<b>เฉพาะของที่อยู่ในร้านอยู่แล้ว</b> — ของในร้านผ่านกฎ "
            "“ห้ามเพิ่มพลังตัวละคร” มาแล้ว เพราะแต้มคุกกี้มาจากเงินจริง · "
            "โอกาสของทุกชั้นต้องรวมกันได้ 100% พอดี และทุกชั้นต้องมีของอย่างน้อย 1 ชิ้น ไม่งั้นบันทึกไม่ผ่าน · "
            "ช่อง “เหลือ” ที่ไม่ได้แก้จะใช้จำนวนจริงตอนนี้ (กันเขียนทับของที่เพิ่งมีคนสุ่มออกไป) · "
            "ตู้ <b>ยังไม่เปิด</b> = ผู้เล่นไม่เห็น · ตู้ <b>ปิดแล้ว</b> = เห็นและดูอัตราย้อนหลังได้ แต่หมุนไม่ได้</p>")
    stats = ""
    if m and m.get("stats"):
        s = m["stats"]
        cells = [("หมุนไปแล้ว", f"{s['total']:,} ครั้ง"), ("คนที่หมุน", f"{s['people']:,} คน"),
                 ("คุกกี้ที่ใช้ไป", f"{s['spent']:,}"), ("เศษคุกกี้ที่คืนไป", f"{s['crumbs']:,}")]
        rows = "".join(f"<div><small>{e(k)}</small><b>{e(v)}</b></div>" for k, v in cells)
        per = "".join(
            f"<tr><td><b>{e(t['name'])}</b></td><td class='r'>{e(t['rate'])}</td>"
            f"<td class='r'>{s['tiers'].get(t['tier'], {}).get('n', 0):,} ครั้ง</td>"
            f"<td class='r'>{(s['tiers'].get(t['tier'], {}).get('n', 0) / s['total'] * 100):.2f}%</td>"
            f"<td class='r'>{s['tiers'].get(t['tier'], {}).get('dups', 0):,}</td></tr>"
            if s["total"] else
            f"<tr><td><b>{e(t['name'])}</b></td><td class='r'>{e(t['rate'])}</td><td class='r'>0</td>"
            f"<td class='r'>—</td><td class='r'>0</td></tr>" for t in m["tiers"])
        stats = ("<h3 style='margin:18px 0 8px;font-size:15px'>สถิติของตู้นี้</h3>"
                 f"<div class='gnums'>{rows}</div>"
                 "<div style='overflow-x:auto;margin-top:12px'><table class='gtab'><thead><tr><th>ชั้น</th>"
                 "<th class='r'>ที่ตั้งไว้</th><th class='r'>ออกไปแล้ว</th><th class='r'>ออกจริง</th>"
                 "<th class='r'>ที่เป็นของซ้ำ</th></tr></thead><tbody>" + per + "</tbody></table></div>")
    title = "สร้างตู้ใหม่" if new else f"ตั้งค่าตู้ {m['name']}"
    return win(e(title), head + tiers + acts + note + stats, "gpanel")


# ---------------------------------------------------------------- JS

GJS = r"""
(()=>{
const S=JSON.parse(document.getElementById('state').textContent);
const $=(s,el=document)=>el.querySelector(s);const $$=(s,el=document)=>[...el.querySelectorAll(s)];
const fmt=n=>Number(n||0).toLocaleString('th-TH');
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const el=(tag,props={},kids=[])=>{const e=document.createElement(tag);
 for(const[k,v]of Object.entries(props)){if(k==='text')e.textContent=v;
  else if(k==='on')for(const[ev,f]of Object.entries(v))e.addEventListener(ev,f);
  else if(v!==false&&v!=null)e.setAttribute(k,v===true?'':v);}
 for(const c of kids)if(c!=null&&c!==false)e.append(c);return e;};
const nonce=()=>{const a=new Uint8Array(12);crypto.getRandomValues(a);
 return [...a].map(b=>b.toString(36)).join('').slice(0,24)+'-'+Date.now().toString(36);};
async function post(url,body){
 const r=await fetch(url,{method:'POST',credentials:'same-origin',
  headers:{'Content-Type':'application/json','X-CSRF-Token':S.csrf},body:JSON.stringify(body)});
 let d={};try{d=await r.json();}catch(e){}
 if(r.status===401){location.reload();throw new Error('login');}
 return {r,d};}

/* ---------------- หน้าตู้เดี่ยว: ปุ่มหมุน + เอฟเฟกต์ ---------------- */
const M=S.gacha;
const dlg=$('#gDlg'),ask=$('#gAsk');
if(M&&dlg){
 const stage=$('#gStage'),res=$('#gRes'),sum=$('#gSum'),err=$('#gErr'),ttl=$('#gDlgT'),skip=$('#gSkip'),
  close=$('#gClose'),retry=$('#gRetry');
 let busy=false,pend=null,timer=0,show=null;
 const KEY='cc-gacha-'+M.code;
 try{const saved=JSON.parse(sessionStorage.getItem(KEY)||'null');if(saved&&saved.nonce)pend=saved;}catch(e){}
 const keep=v=>{try{if(v)sessionStorage.setItem(KEY,JSON.stringify(v));else sessionStorage.removeItem(KEY);}catch(e){}};
 const costOf=n=>(M.prices.find(p=>p.n===n)||{}).cost||0;
 function stop(){clearTimeout(timer);dlg.classList.remove('gspin');}
 function reveal(rolls,data){
  stop();dlg.classList.add('gpop');
  ttl.textContent=rolls.length>1?('ผลทั้ง '+rolls.length+' ครั้ง'):'ได้ของแล้ว';
  res.replaceChildren(...rolls.map(x=>el('li',{class:x.dup?'':'new'},[
   x.image_url?el('img',{src:x.image_url,alt:'',loading:'lazy'}):null,
   el('b',{text:x.dup?('เศษคุกกี้ '+fmt(x.crumbs)):(x.name||'—')}),
   el('small',{text:x.tier_name+(x.dup?' · ได้ซ้ำ':'')})])));
  const got=rolls.filter(x=>!x.dup).length,cr=rolls.reduce((a,b)=>a+(b.crumbs||0),0);
  sum.textContent='ใช้ '+fmt(data.cost)+' คุกกี้ · ของใหม่ '+fmt(got)+' ชิ้น'
   +(cr?(' · เศษคุกกี้คืน '+fmt(cr)):'')+(got?' · ของเข้าคิวส่งเข้าเกมแล้ว':'');
  if(retry)retry.hidden=true;close.hidden=false;skip.hidden=true;show=null;}
 function refresh(data){
  if(data.state&&$('#topBal'))$('#topBal').textContent=fmt(data.state.balance);
  if(!data.machine)return;
  S.gacha=data.machine;const p=data.machine.pity||{};
  for(const k of ['soft','hard']){
   const box=$('#gP-'+k);if(!box)continue;
   const v=p[k];if(!v){box.hidden=true;continue;}
   box.hidden=false;$('.gline',box).textContent=v.line;
   const bar=$('.gbar i',box);if(bar)bar.style.transform='scaleX('+(v.done/v.every||0).toFixed(3)+')';}
  const tot=$('#gTotal');if(tot)tot.textContent=fmt(p.total||0);}
 async function go(n,again){
  if(busy)return;busy=true;err.textContent='';
  // ยอดเดิม = ชุดเดิม (กดซ้ำตอนไม่รู้ผลไม่หักซ้ำ) · เปลี่ยนยอด = ชุดใหม่
  if(!(again&&pend)&&!(pend&&pend.n===n))pend={n,nonce:nonce()};
  keep(pend);
  res.replaceChildren();sum.textContent='';close.hidden=true;skip.hidden=!!calm;
  if(retry)retry.hidden=true;
  ttl.textContent='กำลังหมุน '+n+' ครั้ง…';
  dlg.classList.remove('gpop');if(!calm)dlg.classList.add('gspin');
  if(!dlg.open)dlg.showModal();
  try{
   const {r,d}=await post('/api/gacha/spin',{machine:M.code,n:pend.n,nonce:pend.nonce,
    expected_cost:costOf(pend.n),ingame:($('#gName')?$('#gName').value.trim():'')});
   if(r.ok&&d.ok){pend=null;keep(null);show=()=>{reveal(d.rolls,d);refresh(d);};
    if(calm)show();else timer=setTimeout(show,1250);busy=false;return;}
   stop();ttl.textContent='หมุนไม่ได้';
   err.textContent=d.error||'หมุนไม่สำเร็จ ลองใหม่อีกครั้ง';
   if(d.code==='retry'&&retry)retry.hidden=false;else {pend=null;keep(null);}
   if(d.machine){S.gacha=d.machine;refresh(d);}
   close.hidden=false;skip.hidden=true;
  }catch(x){stop();ttl.textContent='หมุนไม่ได้';
   err.textContent='เน็ตหลุดหรือเว็บกำลังรีสตาร์ท กด "ลองอีกครั้ง" ได้เลย ไม่โดนหักซ้ำ';
   if(retry)retry.hidden=false;close.hidden=false;skip.hidden=true;}
  busy=false;}
 $$('[data-spin]').forEach(b=>b.addEventListener('click',()=>{
  const n=+b.dataset.spin;
  if(n>=100&&ask){
   $('#gAskCost').textContent=fmt(costOf(n));
   $('#gAskN').textContent=fmt(n);
   const bal=(S.me&&S.me.balance)||0;
   $('#gAskLeft').textContent=fmt(bal-costOf(n));
   $('#gAskWarn').hidden=bal>=costOf(n);
   ask.dataset.n=n;ask.showModal();return;}
  go(n,false);}));
 if(ask){$('#gAskGo').addEventListener('click',()=>{ask.close();go(+ask.dataset.n||100,false);});
  $$('#gAsk [data-close]').forEach(b=>b.addEventListener('click',()=>ask.close()));}
 if(skip)skip.addEventListener('click',()=>{clearTimeout(timer);skip.hidden=true;if(show)show();});
 if(close)close.addEventListener('click',()=>{dlg.close();if(!busy)location.reload();});
 if(retry)retry.addEventListener('click',()=>go(pend?pend.n:1,true));
 dlg.addEventListener('cancel',e=>{if(busy)e.preventDefault();});
}

/* ---------------- หน้าตั้งค่าตู้ (แอดมินเท่านั้น) ---------------- */
const F=$('#gaForm');
if(F&&S.edit){
 let T=(S.edit.tiers||[]).map(t=>({name:t.name,colour:t.colour,rate:(t.rate_bps/100),
  dup_crumbs:t.dup_crumbs,prizes:(t.prizes||[]).map(p=>({item_code:p.code,weight:p.weight,
   stock:p.stock,stock_loaded:p.stock}))}));
 if(!T.length)T=[{name:'ชั้นธรรมดา',colour:'c0',rate:100,dup_crumbs:0,prizes:[]}];
 const names=Object.fromEntries((S.edit.picks||[]).map(p=>[p.code.toLowerCase(),p.name]));
 const COLOURS=S.edit.tier_colours||['c0'];
 const box=$('#gaTiers'),msg=$('#gaMsg'),err=$('#gaErr'),pickTier=$('#gaPickTier');
 function num(v,d){const n=Number(String(v).replace(/,/g,''));return Number.isFinite(n)?n:d;}
 function draw(){
  box.replaceChildren(...T.map((t,i)=>{
   const colourSel=el('select',{'aria-label':'สีป้ายชั้น',on:{change:e=>{t.colour=e.target.value;}}},
    COLOURS.map(c=>el('option',{value:c,selected:c===t.colour,text:c})));
   const head=el('div',{class:'head'},[
    el('label',{class:'fld'},['ชื่อชั้นที่ '+(i+1),
     el('input',{value:t.name,maxlength:'40',on:{input:e=>{t.name=e.target.value;}}})]),
    el('label',{class:'fld'},['โอกาส (%)',
     el('input',{value:String(t.rate),inputmode:'decimal',
      on:{input:e=>{t.rate=num(e.target.value,0);total();}}})]),
    el('label',{class:'fld'},['ได้ซ้ำ = เศษคุกกี้',
     el('input',{value:String(t.dup_crumbs),inputmode:'numeric',
      on:{input:e=>{t.dup_crumbs=num(e.target.value,0);}}})]),
    el('label',{class:'fld'},['สีป้าย',colourSel]),
    el('button',{class:'btn alt sm',type:'button',text:'ลบชั้นนี้',
     on:{click:()=>{if(T.length<2){err.textContent='ตู้ต้องมีชั้นอย่างน้อย 1 ชั้น';return;}
      T.splice(i,1);draw();}}})]);
   const list=el('ul',{class:'plist'},t.prizes.map((p,k)=>el('li',{},[
    el('span',{text:names[p.item_code.toLowerCase()]||p.item_code,title:p.item_code}),
    el('input',{value:String(p.weight),inputmode:'numeric','aria-label':'น้ำหนัก',
     on:{input:e=>{p.weight=num(e.target.value,1);}}}),
    el('input',{value:String(p.stock),inputmode:'numeric','aria-label':'เหลือ (-1 = ไม่จำกัด)',
     on:{input:e=>{p.stock=num(e.target.value,-1);}}}),
    el('button',{class:'btn alt sm',type:'button',text:'×','aria-label':'เอาของนี้ออก',
     on:{click:()=>{t.prizes.splice(k,1);draw();}}})])));
   return el('div',{class:'gtier'},[head,
    el('p',{class:'gnote',style:'margin:0',text:'ของในชั้นนี้ · ช่องกลาง = น้ำหนัก (ยิ่งมากยิ่งออกบ่อย) · ช่องขวา = เหลือกี่ชิ้น (-1 = ไม่จำกัด)'}),
    t.prizes.length?list:el('p',{class:'gerr',style:'min-height:0',text:'ยังไม่มีของในชั้นนี้ — เลือกจากช่องล่างแล้วกดเพิ่ม'})]);}));
  pickTier.replaceChildren(...T.map((t,i)=>el('option',{value:String(i),text:'เข้าชั้น '+(i+1)+' · '+(t.name||'')})));
  total();}
 function total(){
  const sum=T.reduce((a,t)=>a+Math.round(t.rate*100),0);
  const s=$('#gaSum');s.textContent=(sum/100).toFixed(2).replace(/\.00$/,'')+'%';
  s.className=sum===10000?'':'bad';
  $('#gaCount').textContent=String(T.reduce((a,t)=>a+t.prizes.length,0));}
 $('#gaAddTier').addEventListener('click',()=>{
  if(T.length>=(S.edit.max_tiers||6)){err.textContent='ตู้มีได้ไม่เกิน '+(S.edit.max_tiers||6)+' ชั้น';return;}
  T.push({name:'ชั้นใหม่',colour:'c0',rate:0,dup_crumbs:0,prizes:[]});draw();});
 $('#gaAddPrize').addEventListener('click',()=>{
  err.textContent='';const code=$('#gaPick').value,i=+pickTier.value||0;
  if(!code){err.textContent='เลือกของจากในร้านก่อน';return;}
  const t=T[i];if(!t)return;
  if(t.prizes.some(p=>p.item_code.toLowerCase()===code.toLowerCase())){
   err.textContent='ชั้นนี้มีของชิ้นนี้อยู่แล้ว';return;}
  t.prizes.push({item_code:code,weight:1,stock:-1});draw();});
 function payload(){
  const f=F,g=k=>f[k]?String(f[k].value).trim():'';
  const colour=(F.querySelector('input[name=colour]:checked')||{}).value||'m1';
  return {action:'save',id:S.edit.id||0,
   machine:{code:g('code'),name:g('name'),blurb:g('blurb'),colour:colour,status:g('status'),
    price:g('price'),bulk10_pct:g('bulk10_pct'),bulk100_pct:g('bulk100_pct'),
    soft_every:g('soft_every'),soft_min_tier:g('soft_min_tier'),hard_at:g('hard_at'),
    hard_tier:g('hard_tier'),sort:g('sort')},
   tiers:T.map(t=>({name:t.name,colour:t.colour,rate_bps:Math.round(t.rate*100),
    dup_crumbs:t.dup_crumbs,prizes:t.prizes.map(p=>({item_code:p.item_code,weight:p.weight,
     stock:p.stock,stock_loaded:p.stock_loaded===undefined?null:p.stock_loaded}))}))};}
 async function send(body,btn,working){
  err.textContent='';msg.textContent=working;
  const b=btn;if(b)b.disabled=true;
  try{const {r,d}=await post('/api/admin/gacha',body);
   if(r.ok&&d.ok){msg.textContent='บันทึกแล้ว';
    location.href=d.deleted?'/gacha':('/gacha/'+encodeURIComponent(d.code));return;}
   msg.textContent='';err.textContent=d.error||'บันทึกไม่สำเร็จ';
  }catch(x){msg.textContent='';err.textContent='เน็ตหลุดหรือเว็บกำลังรีสตาร์ท ลองอีกครั้ง';}
  if(b)b.disabled=false;}
 $('#gaSave').addEventListener('click',e=>send(payload(),e.currentTarget,'กำลังบันทึก…'));
 let armed=0;
 const del=$('#gaDel');
 if(del)del.addEventListener('click',e=>{if(!armed){armed=1;del.textContent='กดอีกครั้งเพื่อลบจริง';return;}
  send({action:'delete',id:S.edit.id||0},e.currentTarget,'กำลังลบ…');});
 const op=$('#gaOpen'),cl=$('#gaClose');
 if(op)op.addEventListener('click',e=>send({action:'status',id:S.edit.id||0,status:'open'},
  e.currentTarget,'กำลังเปิดตู้…'));
 if(cl)cl.addEventListener('click',e=>send({action:'status',id:S.edit.id||0,status:'closed'},
  e.currentTarget,'กำลังปิดตู้…'));
 draw();
}
})();
"""


# ---------------------------------------------------------------- กล่องหมุน + กล่องยืนยัน

SPIN_DIALOG = (
    "<dialog id='gDlg' aria-labelledby='gDlgT'><div class='dlg gdlg' style='--m:var(--__M__)'>"
    "<h3 id='gDlgT'>กำลังหมุน…</h3>"
    "<div class='gstage' id='gStage'>__CASE__<span class='gball'></span><span class='gflash'></span></div>"
    "<ul class='gres' id='gRes'></ul><p class='gsum' id='gSum'></p>"
    "<p class='gerr' id='gErr' role='alert'></p>"
    "<div class='acts'><button class='btn alt' id='gSkip' type='button'>ข้ามเอฟเฟกต์</button>"
    "<button class='btn' id='gRetry' type='button' hidden>ลองอีกครั้ง</button>"
    "<button class='btn' id='gClose' type='button' hidden>ปิด</button></div></div></dialog>"
    "<dialog id='gAsk' aria-labelledby='gAskT'><div class='dlg'>"
    "<h3 id='gAskT'>ยืนยันหมุน <span id='gAskN'>100</span> ครั้ง</h3>"
    "<p>จะหักคุกกี้ <b id='gAskCost'>0</b> ครั้งเดียวทั้งชุด · เหลือหลังหัก <b id='gAskLeft'>0</b></p>"
    "<p class='gerr' id='gAskWarn' hidden>คุกกี้ไม่พอสำหรับชุดนี้</p>"
    "<div class='acts'><button class='btn alt' type='button' data-close>ยกเลิก</button>"
    "<button class='btn' id='gAskGo' type='button'>หมุนเลย</button></div></div></dialog>")


# ---------------------------------------------------------------- หน้ารวมตู้

def render_hub(machines: list, meta: dict, user: dict = None, csrf: str = "", login: bool = False,
               notice: str = "", nonce: str = "", editor: bool = False, picks: list = None) -> str:
    e = html.escape
    site = meta.get("site") or web_site.load("")
    meta = dict(meta, site=site)
    main = []
    live = [m for m in machines if m["status"] != "draft"] or machines

    if not machines:
        main.append(win("ยังไม่มีตู้สุ่ม",
                        "<p>ตู้คุกกี้คือตู้สุ่มของตกแต่งด้วยแต้มคุกกี้ "
                        "ของในตู้เป็นของตกแต่งกับป้ายล้วน ไม่มีอะไรทำให้ตัวละครเก่งขึ้น</p>"
                        + ("<p>กดสร้างตู้ใหม่ได้ที่ฟอร์มข้างล่าง</p>" if editor else
                           "<p>รอแอดมินเปิดตู้แรกได้เลย</p>"), "gpanel"))
    else:
        top = live[0]
        chips = []
        if top.get("prizes"):
            chips.append(f"ของ {top['prizes']} ชิ้น")
        if top.get("tiers"):
            chips.append(f"{top['tiers']} ชั้น")
        if top.get("hard_at"):
            chips.append(f"การันตีชั้นสูงสุดที่ครั้งที่ {top['hard_at']}")
        body = (f"<div class='ghero' style='--case-w:240px'><div>{case(top['colour'], '', 'ตู้ ' + top['name'])}</div>"
                f"<div>{_tag(top)}<h3 class='gbig'>{e(top['name'])}</h3>"
                f"<p>{e(top['blurb'] or 'ตู้สุ่มของตกแต่งด้วยแต้มคุกกี้')}</p>"
                f"<ul class='gpool' style='margin:12px 0 0'>"
                + "".join(f"<li>{px('grid', 12)}{e(c)}</li>" for c in chips)
                + f"</ul><div class='gspins'><a class='btn' href='/gacha/{e(top['code'])}'>เข้าตู้นี้</a>"
                  f"<span class='gtag'>{px('coin', 12)}หมุนละ {top['price']:,}</span></div></div></div>")
        main.append(win("ตู้มาใหม่", body, "gpanel"))
        rest = [m for m in machines if m["code"] != top["code"]]
        if rest:
            cards = []
            for m in rest:
                extra = "" if m["status"] == "open" else f"<small>{e(m['status_text'])}</small>"
                cards.append(
                    f"<a class='gmach{'' if m['status'] == 'open' else ' off'}' "
                    f"href='/gacha/{e(m['code'])}'><span class='pic' style='--m:var(--{e(m['colour'])})'>"
                    f"<svg class='gcase mini' viewBox='0 0 400 450' aria-hidden='true'>{CASE_BODY}</svg></span>"
                    f"<span class='tx'><h3>{e(m['name'])}</h3>"
                    f"<span class='cost'>{m['price']:,}{cookie(18)}</span>{extra}</span></a>")
            main.append(win("ตู้อื่นในตอนนี้", f"<div class='ggrid'>{''.join(cards)}</div>", "gpanel"))

    main.append(win("ของในตู้เป็นของตกแต่งเท่านั้น",
                    "<p>แต้มคุกกี้มาจากเงินจริง เพราะงั้นของที่ออกจากตู้เป็น<b>ของตกแต่งกับป้าย</b>เท่านั้น "
                    "ไม่มีอะไรที่ทำให้ตัวละครเก่งขึ้นหรือได้เปรียบคนอื่นในเกม</p>"
                    "<p>ของทุกชิ้นในตู้เป็นของที่อยู่ในร้านคุกกี้อยู่แล้ว ได้แล้วเข้าคิวส่งเข้าเกมเส้นเดียวกับ"
                    "การแลกของปกติ · ได้ของที่มีอยู่แล้วจะกลายเป็นเศษคุกกี้คืนเข้ากระเป๋า</p>", "gpanel"))

    if editor:
        main.append(_admin_panel(None, picks or []))

    state = {"csrf": csrf, "gacha": None, "me": user,
             "edit": {"id": 0, "tiers": [], "picks": picks or [], "max_tiers": gacha.MAX_TIERS,
                      "tier_colours": list(gacha.TIER_COLOURS)} if editor else None}
    return shell(active="gacha", title="ตู้คุกกี้ · " + (meta.get("title") or "Cookie Shop"), user=user,
                 meta=meta, login=login, editor=False, main=f"<div class='gmain'>{''.join(main)}</div>",
                 rail="", cats=[], state=state, page_js=GJS, nonce=nonce,
                 notice_html=notices(meta, notice), extra_css=GCSS)


# ---------------------------------------------------------------- หน้าตู้เดี่ยว

def render_machine(m: dict, meta: dict, user: dict = None, csrf: str = "", login: bool = False,
                   notice: str = "", nonce: str = "", editor: bool = False, picks: list = None) -> str:
    e = html.escape
    site = meta.get("site") or web_site.load("")
    meta = dict(meta, site=site)
    main = []
    can = m["open"] and bool(user)

    # ---- ปุ่มหมุน
    spins = []
    for p in m["prices"]:
        label = f"หมุน {p['n']} ครั้ง" if p["n"] > 1 else "หมุน 1 ครั้ง"
        save = f"<span class='gsave'>ลด {p['save']:,}</span>" if p["save"] else ""
        if can:
            spins.append(f"<button class='btn{'' if p['n'] == 1 else ' alt'}' type='button' "
                         f"data-spin='{p['n']}'>{label}<small>{p['cost']:,}</small>{cookie(18)}{save}</button>")
        else:
            spins.append(f"<button class='btn alt' type='button' disabled>{label}<small>{p['cost']:,}</small>"
                         f"{cookie(18)}{save}</button>")
    if not user:
        spins.append(f"<a class='btn' href='/login?next=/gacha/{e(m['code'])}'>เข้าสู่ระบบด้วย Discord</a>"
                     if login else "")
    elif not m["open"]:
        spins.append(f"<span class='gtag off'>{px('info-box', 12)}ตู้นี้หมุนไม่ได้แล้ว ดูอัตราย้อนหลังได้</span>")

    # ---- การันตี + ตัวนับของตัวเอง
    pity = m.get("pity") or {}
    bars = []
    for key, label in (("soft", "การันตีรอบย่อย"), ("hard", "การันตีใหญ่")):
        v = pity.get(key)
        hid = "" if v else " hidden"
        line = e(v["line"]) if v else ""
        width = (v["done"] / v["every"]) if v and v["every"] else 0
        bars.append(f"<div class='gpity' id='gP-{key}'{hid}><b class='gline'>{line}</b>"
                    f"<div class='gbar'><i style='transform:scaleX({width:.3f})'></i></div>"
                    f"<small style='color:var(--muted)'>{e(label)}</small></div>")
    counter = (f"<div class='gnums'><div><small>คุณหมุนตู้นี้ไปแล้ว</small>"
               f"<b id='gTotal'>{int(pity.get('total') or 0):,}</b></div>"
               f"<div><small>ของในตู้ทั้งหมด</small><b>{m['prizes']:,}</b></div>"
               f"<div><small>ราคาต่อครั้ง</small><b>{m['price']:,}</b></div></div>") if user else ""

    name_field = ""
    if m.get("needs_name") and user:
        name_field = (f"<label class='fld' style='margin:16px 0 0;max-width:320px'>ชื่อในเกมที่จะรับของ"
                      f"<input id='gName' maxlength='40' value='{e(user.get('ingame') or '')}' "
                      f"spellcheck='false'><small>ชื่อที่ใช้ล็อกอินเข้าเซิฟ (ไม่ใช่ชื่อตัวละคร)</small></label>")

    hero = (f"<div class='ghero'><div>{case(m['colour'], '', 'ตู้ ' + m['name'])}</div><div>{_tag(m)}"
            f"<h3 class='gbig'>หมุนหนึ่งที {m['price']:,}{cookie(26)}</h3>"
            f"<p>{e(m['blurb'] or 'ของในตู้เป็นของตกแต่งกับป้ายล้วน ไม่มีอะไรทำให้ตัวละครเก่งขึ้น')}</p>"
            f"<div class='gspins'>{''.join(spins)}</div>{name_field}"
            f"{''.join(bars)}{_odds(m)}</div></div>{counter}")
    main.append(win(e(m["name"]), hero, "gpanel"))

    main.append(win("โอกาสเต็มของตู้นี้", _rules(m) + _rate_table(m)
                    + "<p class='gnote'>ของที่คุณมีอยู่แล้วจะขึ้นว่า <b>มีแล้ว</b> — "
                      "สุ่มได้ของที่มีอยู่แล้วจะกลายเป็น<b>เศษคุกกี้</b>คืนเข้ากระเป๋าตามช่องขวาสุด · "
                      "ของที่ยังไม่มีจะเข้าคิวส่งเข้าเกมเส้นเดียวกับการแลกของจากร้าน</p>", "gpanel"))

    hist = _history(m)
    if hist:
        main.append(hist)

    if editor:
        main.append(_admin_panel(m, picks or []))

    state = {"csrf": csrf, "gacha": {k: m[k] for k in ("code", "name", "price", "prices", "open", "pity")},
             "me": {"balance": int((user or {}).get("balance") or 0)} if user else None,
             "edit": {"id": (m.get("raw") or {}).get("id") or 0, "tiers": m["tiers"], "picks": picks or [],
                      "max_tiers": gacha.MAX_TIERS, "tier_colours": list(gacha.TIER_COLOURS)} if editor else None}
    colour = m["colour"] if m["colour"] in gacha.COLOURS else "m1"
    dialogs = (SPIN_DIALOG.replace("__CASE__", case(colour)).replace("__M__", colour)) if can else ""
    return shell(active="gacha", title=f"{m['name']} · ตู้คุกกี้", user=user, meta=meta, login=login,
                 editor=False, main=f"<div class='gmain' style='--m:var(--{colour})'>{''.join(main)}</div>",
                 rail="", cats=[],
                 state=state, page_js=GJS, nonce=nonce, notice_html=notices(meta, notice),
                 extra_css=GCSS, dialogs=dialogs)

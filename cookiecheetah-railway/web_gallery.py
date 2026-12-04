"""สมุดภาพซีซัน (T-251) — แถบรวมซีซันบนหน้าแรก + หน้าอัลบั้มของซีซันนั้น

Pie 4 ธ.ค.: หัวหน้าแรกมีแถบเลื่อนซ้าย-ขวาทีละซีซัน การ์ดแต่ละซีซันวนฉายรูปในอัลบั้มของตัวเอง
กดเข้าไปเป็นสมุดภาพ จิ้มดูรูปเต็มหรือคลิปได้ และกดหัวใจให้รูปได้

ไฟล์นี้สร้างแค่ HTML/CSS/JS · ข้อมูลมาจาก backend ใน bot.py (gallery_strip / gallery_album)
รูปกับคลิปอัปเข้าเว็บเอง เก็บใน Volume เดียวกับรูปของในร้าน เสิร์ฟผ่าน /img/<ไฟล์> เส้นเดิม
ใช้ชุดสีกับกล่องของธีมแบรนด์เดิมทั้งหมด ไม่มีสีหรือฟอนต์ใหม่
"""
import html

import web_site
from web_art import px
from web_pixel import px_art
from web_ui import notices, shell, win

# ---------------------------------------------------------------- CSS

# CSS ของแถบซีซัน: หน้าแรกต้องใช้ด้วย (หน้าแรกไม่ได้โหลด CSS ของไฟล์นี้)
STRIP_CSS = """
.gmain{display:grid;gap:20px;min-width:0}
.gmain > *{min-width:0}
.galpanel .wc{padding:18px 20px;min-width:0}
.gok{color:var(--teal2);font-size:14px;margin:10px 0 0;min-height:20px}
.gerr{color:var(--bad);font-size:14px;margin:0;min-height:20px}
.gal{position:relative;min-width:0;max-width:100%}
.gal__row{display:flex;gap:16px;overflow-x:auto;max-width:100%;scroll-snap-type:x mandatory;scroll-behavior:smooth;
padding:4px 2px 10px;margin:0;list-style:none;scrollbar-width:thin}
.gal__row > li{scroll-snap-align:start;flex:0 0 clamp(220px,32vw,300px)}
.gal__card{display:flex;flex-direction:column;height:100%;overflow:hidden;text-decoration:none;color:var(--ink);
background:var(--card);border:var(--cut) solid var(--chrome);border-radius:var(--r-card);box-shadow:var(--sh)}
.gal__card:hover{translate:0 -2px}
.gal__shots{position:relative;aspect-ratio:4/3;background:var(--card2);overflow:hidden}
.gal__shots img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;
transition:opacity .6s ease}
.gal__shots img.on{opacity:1}
.gal__shots .none{position:absolute;inset:0;display:grid;place-items:center;color:var(--muted);font-size:13px}
.gal__tx{padding:12px 14px 14px;display:grid;gap:4px}
.gal__tx h3{margin:0;font-size:17px}
.gal__tx small{color:var(--muted);font-size:12.5px}
.gal__arrow{position:absolute;top:38%;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;
background:var(--card);color:var(--ink);box-shadow:inset 0 0 0 2px var(--outline),var(--sh-sm);border:0;
cursor:pointer;z-index:2}
.gal__arrow[hidden]{display:none}
.gal__arrow.l{left:-6px}.gal__arrow.r{right:-6px}
.gal__arrow:hover{translate:0 -2px}
.gal__draft{display:inline-block;padding:2px 10px;border-radius:var(--r-pill);background:var(--card2);
color:var(--teal2);font:700 11.5px/1.6 var(--f-body);box-shadow:inset 0 0 0 2px var(--line)}
/* ---- ลูกเล่นพิกเซลรอบแถบซีซัน (Pie 4 ธ.ค.) ---- */
.galpanel{overflow:hidden}
/* กรอบในของหน้าต่างเป็นที่วางของตกแต่ง + เว้นพื้นล่างไว้ให้แมวนอน */
.galpanel .wc{position:relative;padding-bottom:46px;
background-image:radial-gradient(circle at 1px 1px,color-mix(in srgb,var(--line2) 55%,transparent) 1px,transparent 0);background-size:14px 14px}
.galdeco{position:absolute;inset:0;pointer-events:none;z-index:0}
.galpanel .gal{position:relative;z-index:1}
.galdeco__plant,.galdeco__lamp{position:absolute;bottom:2px;width:34px;height:34px;opacity:.8}
.galdeco__plant{left:16px;transform-origin:50% 100%;animation:galsway 5.2s ease-in-out infinite}
.galdeco__lamp{left:58px;animation:galglow 4s ease-in-out infinite}
.galdeco__plant svg,.galdeco__lamp svg{width:100%;height:100%;image-rendering:pixelated}
@keyframes galsway{0%,100%{transform:rotate(-2.5deg)}50%{transform:rotate(2.5deg)}}
@keyframes galglow{0%,100%{opacity:.55}50%{opacity:1}}
.galdeco__cat{position:absolute;right:18px;bottom:4px;width:44px;height:44px;opacity:.95}
.galdeco__catimg{width:100%;height:100%;image-rendering:pixelated;transform-origin:50% 100%;
animation:galbreath 3.4s ease-in-out infinite}
@keyframes galbreath{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.94)}}
.galdeco__cat i{position:absolute;top:-6px;right:-4px;font:700 11px/1 var(--f-ui);color:var(--muted);
opacity:0;animation:galzzz 3.4s ease-out infinite}
.galdeco__cat i:nth-child(3){animation-delay:1.1s;font-size:13px}
.galdeco__cat i:nth-child(4){animation-delay:2.2s;font-size:15px}
@keyframes galzzz{0%{opacity:0;transform:translate(0,0) rotate(0)}
25%{opacity:.85}100%{opacity:0;transform:translate(16px,-26px) rotate(14deg)}}
.galdeco__spark{position:absolute;left:104px;bottom:14px;display:flex;gap:20px}
.galdeco__spark svg{width:13px;height:13px;opacity:0;animation:galspark 4.2s ease-in-out infinite}
.galdeco__spark svg:nth-child(2){animation-delay:1.4s}
.galdeco__spark svg:nth-child(3){animation-delay:2.8s}
@keyframes galspark{0%,70%,100%{opacity:0;transform:scale(.6)}
80%{opacity:.8;transform:scale(1)}90%{opacity:.35;transform:scale(.85)}}
@media (prefers-reduced-motion:reduce){
.galdeco__catimg,.galdeco__cat i,.galdeco__spark svg,.galdeco__plant,.galdeco__lamp{animation:none}
.galdeco__cat i,.galdeco__spark svg{opacity:.5}}
@media (max-width:640px){.galdeco__cat{display:none}}
"""

GCSS = STRIP_CSS + """
/* ---- หน้าอัลบั้ม ---- */
.alb{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:16px;margin:0;padding:0;
list-style:none}
.alb li{position:relative}
.alb__shot{display:block;width:100%;padding:0;border:0;cursor:zoom-in;background:var(--card2);
border-radius:var(--r-card);overflow:hidden;box-shadow:inset 0 0 0 2px var(--line)}
.alb__shot img,.alb__shot video{display:block;width:100%;aspect-ratio:4/3;object-fit:cover}
.alb__shot:hover{translate:0 -2px}
.alb__play{position:absolute;top:10px;left:10px;display:inline-flex;align-items:center;gap:5px;padding:3px 10px;
border-radius:var(--r-pill);background:var(--card);color:var(--ink);font:700 11.5px/1.7 var(--f-body);
box-shadow:inset 0 0 0 2px var(--outline);pointer-events:none}
.alb__foot{display:flex;align-items:center;gap:8px;margin:6px 2px 0;font-size:13px;color:var(--muted)}
.alb__cap{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.heart{display:inline-flex;align-items:center;gap:5px;padding:3px 11px;border-radius:var(--r-pill);
background:var(--card);color:var(--muted);font:700 12.5px/1.7 var(--f-body);cursor:pointer;
box-shadow:inset 0 0 0 2px var(--line);border:0}
.heart b{font-family:var(--f-body);font-weight:700}
.heart i{font-style:normal;line-height:1}
.heart[aria-pressed=true]{background:var(--teal);color:var(--on-teal);box-shadow:inset 0 0 0 2px var(--outline)}
.heart:hover{translate:0 -1px}
.heart[disabled]{cursor:default;opacity:.75}
.heart.pop i{animation:heartpop .35s ease-out}
@keyframes heartpop{0%{transform:scale(1)}45%{transform:scale(1.45)}100%{transform:scale(1)}}
/* ---- จอดูรูปเต็ม ---- */
#galDlg::backdrop{background:rgba(26,22,19,.82)}
#galDlg{border:0;background:transparent;width:auto;max-width:96vw;max-height:96vh;padding:0;overflow:visible}
.lb{display:grid;gap:10px;justify-items:center}
/* กล่องรูป: พอดีจอเป็นค่าเริ่มต้น · กดที่รูปสลับเป็นขนาดต้นฉบับ 1:1 แล้วเลื่อนดูได้ (Pie 4 ธ.ค.) */
#lbBox{max-width:96vw;max-height:82vh;overflow:auto;border-radius:var(--r-card);
display:grid;place-items:center;overscroll-behavior:contain}
.lb img{max-width:96vw;max-height:82vh;width:auto;height:auto;border-radius:var(--r-card);
box-shadow:var(--sh);background:var(--card2);cursor:zoom-in}
/* ขนาดต้นฉบับ: ไม่ย่อ ไม่ขยาย พิกเซลคมเหมือนในเกม */
#lbBox.full{place-items:start}
#lbBox.full img{max-width:none;max-height:none;cursor:zoom-out;image-rendering:pixelated}
/* คลิป: ต้องมีขนาดตั้งต้น ไม่งั้นเบราว์เซอร์วางกล่อง 300×150 จิ๋วก่อนอ่านไฟล์เสร็จ */
.lb video{width:min(900px,94vw);max-width:94vw;max-height:82vh;height:auto;aspect-ratio:16/9;
border-radius:var(--r-card);box-shadow:var(--sh);background:#000}
.lb__bar{display:flex;align-items:center;gap:10px;flex-wrap:wrap;justify-content:center;
background:var(--card);border-radius:var(--r-pill);padding:7px 14px;box-shadow:var(--sh-sm);max-width:94vw}
.lb__cap{color:var(--ink);font-size:14px;max-width:46vw;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.lb__zoom{height:38px;padding:0 14px;border-radius:var(--r-pill);border:0;cursor:pointer;
background:var(--card);color:var(--ink);font:600 13px var(--f-ui);box-shadow:inset 0 0 0 2px var(--outline)}
.lb__zoom[hidden]{display:none}
.lb__nav{width:38px;height:38px;border-radius:50%;border:0;cursor:pointer;background:var(--card);color:var(--ink);
box-shadow:inset 0 0 0 2px var(--outline)}
.lb__nav:hover{translate:0 -2px}
/* ---- หน้าจัดอัลบั้มของแอดมิน ---- */
.galadm{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px}
.galadm .fld input,.galadm .fld select{width:100%;box-sizing:border-box}
.galadm .fld.w{grid-column:1/-1}
.galnote{margin:12px 0 0;padding:10px 14px;background:var(--card2);border-radius:14px;font-size:13.5px;
color:var(--muted)}
.galnote b{color:var(--ink)}
.galrow{display:flex;gap:10px;align-items:flex-end;flex-wrap:wrap;margin:14px 0 0}
.galrow .fld{flex:1 1 180px;margin:0}
@media (max-width:640px){.gal__arrow{display:none}}
"""


# ---------------------------------------------------------------- แถบซีซันบนหน้าแรก

# ลูกเล่นรอบแถบ (Pie 4 ธ.ค.: "ดูจืดๆ อยากให้มี pixel ขยับๆ") — ธงราว + แมวนอนกรน + ประกายไฟ
DECO = ("<span class='galdeco' aria-hidden='true'>"
        + "<span class='galdeco__plant'>" + px_art("px-plant") + "</span>"
        + "<span class='galdeco__lamp'>" + px_art("px-lamp") + "</span>"
        + "<span class='galdeco__cat'>" + px_art("px-cat", "galdeco__catimg")
        + "<i>z</i><i>z</i><i>z</i></span>"
        + "<span class='galdeco__spark'>" + px_art("px-spark") + px_art("px-spark")
        + px_art("px-spark") + "</span></span>")


def strip_html(albums: list, editor: bool = False) -> str:
    """แถบเลื่อนซ้าย-ขวาทีละซีซัน · การ์ดวนฉายรูปของอัลบั้มตัวเอง · '' = ยังไม่มีอัลบั้มให้โชว์"""
    e = html.escape
    if not albums:
        if not editor:
            return ""
        return win("สมุดภาพซีซัน",
                   "<p>ยังไม่มีอัลบั้มสักอัน — สร้างได้ที่หน้าอัลบั้ม กดปุ่ม “สมุดภาพ” บนเมนูซ้าย</p>"
                   "<div class='acts' style='padding:10px 0 0'>"
                   "<a class='btn' href='/album'>ไปสร้างอัลบั้มแรก</a></div>", "galpanel")
    cards = []
    for a in albums:
        shots = "".join(
            f"<img src='{e(u)}' alt='' loading='lazy'{' class=on' if i == 0 else ''}>"
            for i, u in enumerate(a["shots"]))
        if not shots:
            shots = "<span class='none'>ยังไม่มีรูปในอัลบั้มนี้</span>"
        tag = "<span class='gal__draft'>ยังไม่เปิด</span>" if a["status"] != "open" else ""
        sub = e(a["blurb"]) if a["blurb"] else f"{a['count']:,} ภาพ"
        cards.append(f"<li><a class='gal__card' href='/album/{e(a['code'])}'>"
                     f"<span class='gal__shots'>{shots}</span>"
                     f"<span class='gal__tx'><h3>{e(a['title'])}</h3><small>{sub}</small>{tag}</span></a></li>")
    body = (f"<div class='gal'>"
            f"<button class='gal__arrow l' type='button' data-gal='-1' aria-label='ซีซันก่อนหน้า' hidden>"
            f"{px('chevron-left', 24)}</button>"
            f"<ul class='gal__row' id='galRow'>{''.join(cards)}</ul>"
            f"<button class='gal__arrow r' type='button' data-gal='1' aria-label='ซีซันถัดไป'>"
            f"{px('chevron-right', 24)}</button></div>")
    return win("สมุดภาพซีซัน", DECO + body, "galpanel")


# ---------------------------------------------------------------- หน้าอัลบั้ม

def _tile(m: dict, user, editor: bool = False) -> str:
    e = html.escape
    if m["kind"] == "video":
        shot = (f"<video src='{e(m['url'])}' preload='metadata' muted playsinline></video>"
                f"<span class='alb__play'>{px('play', 12)}คลิป</span>")
    else:
        shot = f"<img src='{e(m['url'])}' alt='{e(m['caption'])}' loading='lazy'>"
    pressed = "true" if m["mine"] else "false"
    extra = "" if user else " disabled title='ล็อกอินก่อนถึงจะกดหัวใจได้'"
    return (f"<li data-id='{m['id']}'>"
            f"<button class='alb__shot' type='button' data-open='{m['id']}'>{shot}</button>"
            f"<p class='alb__foot'><span class='alb__cap'>{e(m['caption'])}</span>"
            f"<button class='heart' type='button' data-heart='{m['id']}' aria-pressed='{pressed}'"
            f"{extra}><i>{'♥' if m['mine'] else '♡'}</i><b>{m['hearts']:,}</b></button></p>"
            + (f"<p class='alb__foot'><button class='btn alt sm' type='button' data-rm='{m['id']}'>"
               f"ลบรูปนี้</button></p>" if editor else "")
            + "</li>")


def _admin_panel(album: dict) -> str:
    e = html.escape
    new = album is None
    a = album or {}
    stat = "".join(f"<option value='{k}'{' selected' if (a.get('status') or 'draft') == k else ''}>{v}</option>"
                   for k, v in (("draft", "ยังไม่เปิด (เห็นเฉพาะแอดมิน)"), ("open", "เปิดให้ทุกคนดู")))
    form = (f"<form id='albForm' class='galadm'>"
            f"<label class='fld'>รหัสอัลบั้ม (ใช้ในลิงก์)<input name='code' maxlength='24' spellcheck='false' "
            f"value='{e(a.get('code') or '')}' placeholder='เช่น ss1'></label>"
            f"<label class='fld'>ชื่ออัลบั้ม<input name='title' maxlength='60' "
            f"value='{e(a.get('title') or '')}' placeholder='เช่น ซีซัน 1'></label>"
            f"<label class='fld w'>คำโปรย (ว่าง = โชว์จำนวนภาพแทน)<input name='blurb' maxlength='200' "
            f"value='{e(a.get('blurb') or '')}'></label>"
            f"<label class='fld'>สถานะ<select name='status'>{stat}</select></label>"
            f"<label class='fld'>ลำดับในแถบ (น้อย = ซ้ายสุด)<input name='sort' inputmode='numeric' "
            f"value='{int(a.get('sort') or 0)}'></label></form>"
            "<div class='acts' style='padding:14px 0 0'>"
            f"<button class='btn' id='albSave' type='button'>{'สร้างอัลบั้ม' if new else 'บันทึกอัลบั้ม'}</button>"
            + ("" if new else "<button class='btn danger' id='albDel' type='button'>ลบอัลบั้มนี้</button>")
            + "</div><p id='albMsg' class='gok' role='status'></p><p id='albErr' class='gerr' role='alert'></p>")
    upload = ""
    if not new:
        upload = ("<h3 style='margin:18px 0 8px;font-size:15px'>เพิ่มภาพหรือคลิป</h3>"
                  "<form id='albUp' class='galrow'>"
                  "<label class='fld'>ไฟล์<input type='file' name='file' "
                  "accept='image/png,image/jpeg,image/webp,image/gif,video/mp4,video/webm'></label>"
                  "<label class='fld'>คำบรรยาย (ใส่หรือไม่ใส่ก็ได้)<input name='caption' maxlength='120'></label>"
                  "<button class='btn' id='albUpBtn' type='submit'>อัปขึ้น</button></form>"
                  "<p id='albUpMsg' class='gok' role='status'></p>"
                  "<p class='galnote'>รูปไม่เกิน <b>8 MB</b> ต่อไฟล์ · คลิปไม่เกิน <b>20 MB</b> ต่อไฟล์ "
                  "(mp4 หรือ webm) · ไฟล์เก็บในพื้นที่เดียวกับรูปของในร้าน "
                  "<b>คลิปกินที่เร็วกว่ารูปมาก</b> ดูพื้นที่เหลือใน Railway ก่อนอัปเยอะๆ · "
                  "ลบรูปทีละใบได้ที่ปุ่มใต้รูป</p>")
    return win("จัดอัลบั้ม" if not new else "สร้างอัลบั้มใหม่", form + upload, "galpanel")


# ---------------------------------------------------------------- JS

# แถบซีซัน: ใช้ได้ทั้งหน้าแรก (ซึ่งรัน JS ของหน้าร้าน) และหน้าสมุดภาพ จึงแยกเป็นก้อนของตัวเอง
STRIP_JS = r"""
(()=>{
const $=(s,el=document)=>el.querySelector(s);const $$=(s,el=document)=>[...el.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const row=$('#galRow');
if(row){
 const arrows=$$('[data-gal]');
 const sync=()=>{const max=row.scrollWidth-row.clientWidth-4;
  arrows.forEach(b=>{const d=+b.dataset.gal;b.hidden=(d<0?row.scrollLeft<=4:row.scrollLeft>=max);});};
 arrows.forEach(b=>b.addEventListener('click',()=>{
  const step=row.clientWidth*0.9*(+b.dataset.gal);
  row.scrollBy({left:step,behavior:calm?'auto':'smooth'});}));
 row.addEventListener('scroll',sync);sync();
 if(!calm)$$('.gal__shots',row).forEach(box=>{
  const pics=$$('img',box);if(pics.length<2)return;let i=0;
  setInterval(()=>{pics[i].classList.remove('on');i=(i+1)%pics.length;pics[i].classList.add('on');},
   3200+Math.round(Math.random()*1200));});
}
})();
"""

GJS = STRIP_JS + r"""
(()=>{
const S=JSON.parse(document.getElementById('state').textContent);
const $=(s,el=document)=>el.querySelector(s);const $$=(s,el=document)=>[...el.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* ---------------- หน้าอัลบั้ม: จอดูรูปเต็ม + หัวใจ ---------------- */
const dlg=$('#galDlg');
if(dlg&&S.album){
 const M=S.album.media||[];
 const box=$('#lbBox'),cap=$('#lbCap'),heart=$('#lbHeart'),zoom=$('#lbZoom');let at=0;
 /* กดที่รูป (หรือปุ่ม) สลับ พอดีจอ <-> ขนาดต้นฉบับ · ปุ่มโผล่เฉพาะรูปที่ใหญ่กว่าจอ */
 function fit(){box.classList.remove('full');if(zoom){zoom.hidden=true;zoom.textContent='ขนาดต้นฉบับ';}}
 function tog(){const on=box.classList.toggle('full');if(zoom)zoom.textContent=on?'พอดีจอ':'ขนาดต้นฉบับ';}
 if(zoom)zoom.addEventListener('click',tog);
 function paint(){
  const m=M[at];if(!m)return;
  box.replaceChildren();fit();box.scrollTo(0,0);
  /* ไม่ตั้ง autoplay: เบราว์เซอร์บล็อกคลิปที่มีเสียง แล้วค้างเป็นจอดำเหมือนโหลดไม่ขึ้น */
  if(m.kind==='video'){const v=document.createElement('video');v.src=m.url;v.controls=true;
   v.preload='metadata';v.playsInline=true;box.append(v);}
  else{const im=document.createElement('img');im.src=m.url;im.alt=m.caption||'';
   im.addEventListener('click',tog);
   im.addEventListener('load',()=>{if(!zoom)return;
    zoom.hidden=!(im.naturalWidth>im.clientWidth+2||im.naturalHeight>im.clientHeight+2);});
   box.append(im);}
  cap.textContent=m.caption||'';
  if(heart){heart.dataset.heart=m.id;heart.setAttribute('aria-pressed',m.mine?'true':'false');
   $('i',heart).textContent=m.mine?'♥':'♡';$('b',heart).textContent=Number(m.hearts).toLocaleString('th-TH');}
 }
 function open(id){const k=M.findIndex(x=>x.id===id);if(k<0)return;at=k;paint();
  if(!dlg.open)dlg.showModal();}
 function step(d){at=(at+d+M.length)%M.length;paint();}
 $$('[data-open]').forEach(b=>b.addEventListener('click',()=>open(+b.dataset.open)));
 $$('[data-lb]').forEach(b=>b.addEventListener('click',()=>step(+b.dataset.lb)));
 $('#lbClose').addEventListener('click',()=>dlg.close());
 dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close();});
 document.addEventListener('keydown',e=>{if(!dlg.open)return;
  if(e.key==='ArrowRight')step(1);else if(e.key==='ArrowLeft')step(-1);});

 /* หัวใจ: กดได้คนละครั้งต่อรูป กดซ้ำ = เอาออก · ต้องล็อกอินก่อน */
 let busy=false;
 async function tap(btn){
  if(busy||btn.disabled)return;busy=true;
  const id=+btn.dataset.heart;
  try{
   const r=await fetch('/api/gallery/heart',{method:'POST',credentials:'same-origin',
    headers:{'Content-Type':'application/json','X-CSRF-Token':S.csrf},body:JSON.stringify({id:id})});
   let d={};try{d=await r.json();}catch(e){}
   if(r.status===401){location.href='/login?next=/album/'+encodeURIComponent(S.album.code);return;}
   if(r.ok&&d.ok){
    const m=M.find(x=>x.id===id);if(m){m.mine=d.on;m.hearts=d.hearts;}
    $$('[data-heart="'+id+'"]').forEach(b=>{b.setAttribute('aria-pressed',d.on?'true':'false');
     $('i',b).textContent=d.on?'♥':'♡';$('b',b).textContent=Number(d.hearts).toLocaleString('th-TH');
     if(d.on&&!calm){b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop');}});
   }else if(window.CC_toast)CC_toast((d&&d.error)||'กดหัวใจไม่สำเร็จ ลองใหม่อีกครั้ง');
  }catch(x){if(window.CC_toast)CC_toast('เน็ตหลุด ลองใหม่อีกครั้ง');}
  busy=false;}
 document.addEventListener('click',e=>{const b=e.target.closest('[data-heart]');if(b)tap(b);});
}

/* ---------------- จัดอัลบั้ม (แอดมินเท่านั้น) ---------------- */
const F=$('#albForm');
if(F&&S.edit){
 const msg=$('#albMsg'),err=$('#albErr');
 async function send(body,btn,working){
  err.textContent='';msg.textContent=working;if(btn)btn.disabled=true;
  try{
   const r=await fetch('/api/admin/gallery',{method:'POST',credentials:'same-origin',
    headers:{'X-CSRF-Token':S.csrf},body:body});
   let d={};try{d=await r.json();}catch(e){}
   if(r.status===401){location.reload();return;}
   if(r.ok&&d.ok){msg.textContent='บันทึกแล้ว';
    location.href=d.deleted?'/album':('/album/'+encodeURIComponent(d.code||S.edit.code));return;}
   msg.textContent='';err.textContent=d.error||'บันทึกไม่สำเร็จ';
  }catch(x){msg.textContent='';err.textContent='เน็ตหลุดหรือเว็บกำลังรีสตาร์ท ลองอีกครั้ง';}
  if(btn)btn.disabled=false;}
 function form(extra){const fd=new FormData();
  for(const[k,v]of Object.entries(extra))fd.set(k,v);return fd;}
 $('#albSave').addEventListener('click',e=>{
  const g=k=>F[k]?String(F[k].value).trim():'';
  send(form({action:'album',id:String(S.edit.id||0),code:g('code'),title:g('title'),
   blurb:g('blurb'),status:g('status'),sort:g('sort')}),e.currentTarget,'กำลังบันทึก…');});
 let armed=0;const del=$('#albDel');
 if(del)del.addEventListener('click',e=>{if(!armed){armed=1;del.textContent='กดอีกครั้งเพื่อลบจริง';return;}
  send(form({action:'album_delete',id:String(S.edit.id||0)}),e.currentTarget,'กำลังลบ…');});
 const up=$('#albUp');
 if(up)up.addEventListener('submit',e=>{e.preventDefault();
  const f=up.file.files[0];
  if(!f){err.textContent='เลือกไฟล์ก่อน';return;}
  const fd=new FormData();fd.set('action','upload');fd.set('id',String(S.edit.id||0));
  fd.set('caption',String(up.caption.value||'').trim());fd.set('file',f);
  send(fd,$('#albUpBtn'),'กำลังอัป…');});
 document.addEventListener('click',e=>{const b=e.target.closest('[data-rm]');if(!b)return;
  if(b.dataset.armed!=='1'){b.dataset.armed='1';b.textContent='กดอีกครั้งเพื่อลบ';return;}
  send(form({action:'media_delete',media:b.dataset.rm}),b,'กำลังลบ…');});
}
})();
"""

LIGHTBOX = ("<dialog id='galDlg' aria-label='ดูภาพเต็ม'><div class='lb'><div id='lbBox'></div>"
            "<div class='lb__bar'>"
            "<button class='lb__nav' type='button' data-lb='-1' aria-label='ภาพก่อนหน้า'>‹</button>"
            "<span class='lb__cap' id='lbCap'></span>"
            "<button class='lb__zoom' type='button' id='lbZoom' hidden>ขนาดต้นฉบับ</button>"
            "__HEART__"
            "<button class='lb__nav' type='button' data-lb='1' aria-label='ภาพถัดไป'>›</button>"
            "<button class='lb__nav' type='button' id='lbClose' aria-label='ปิด'>×</button>"
            "</div></div></dialog>")


# ---------------------------------------------------------------- หน้าอัลบั้ม / หน้ารวมอัลบั้ม

def render_albums(albums: list, meta: dict, user: dict = None, csrf: str = "", login: bool = False,
                  notice: str = "", nonce: str = "", editor: bool = False) -> str:
    """หน้ารวมอัลบั้ม /album — คนทั่วไปเห็นเป็นแถบเดียวกับหน้าแรก · คนแก้ร้านได้ฟอร์มสร้างอัลบั้มด้วย"""
    site = meta.get("site") or web_site.load("")
    meta = dict(meta, site=site)
    main = [strip_html(albums, editor) or
            win("สมุดภาพซีซัน", "<p>ยังไม่มีอัลบั้มให้ดูตอนนี้ รอแอดมินเปิดได้เลย</p>", "galpanel")]
    if editor:
        main.append(_admin_panel(None))
    state = {"csrf": csrf, "album": None, "edit": {"id": 0, "code": ""} if editor else None}
    return shell(active="album", title="สมุดภาพซีซัน · " + (meta.get("title") or "Cookie Shop"), user=user,
                 meta=meta, login=login, editor=False, main=f"<div class='gmain'>{''.join(main)}</div>",
                 rail="", cats=[], state=state, page_js=GJS, nonce=nonce,
                 notice_html=notices(meta, notice), extra_css=GCSS)


def render_album(album: dict, meta: dict, user: dict = None, csrf: str = "", login: bool = False,
                 notice: str = "", nonce: str = "", editor: bool = False) -> str:
    e = html.escape
    site = meta.get("site") or web_site.load("")
    meta = dict(meta, site=site)
    main = []
    media = album["media"]
    head = f"<p>{e(album['blurb'])}</p>" if album["blurb"] else ""
    if album["status"] != "open":
        head += "<p class='galnote'><b>อัลบั้มนี้ยังไม่เปิด</b> — ตอนนี้เห็นได้เฉพาะคนแก้ร้าน</p>"
    if not user and login and media:
        head += ("<p class='galnote'>อยากกดหัวใจให้รูป "
                 f"<a href='/login?next=/album/{e(album['code'])}'>เข้าสู่ระบบด้วย Discord</a> ก่อนนะ</p>")
    if media:
        tiles = "".join(_tile(m, user, editor) for m in media)
        body = head + f"<ul class='alb'>{tiles}</ul>"
    else:
        body = head + "<p>ยังไม่มีภาพในอัลบั้มนี้</p>"
    main.append(win(e(album["title"]), body, "galpanel"))
    if editor:
        main.append(_admin_panel(album))

    heart_btn = ("<button class='heart' type='button' id='lbHeart' data-heart='0' aria-pressed='false'"
                 + ("" if user else " disabled title='ล็อกอินก่อนถึงจะกดหัวใจได้'")
                 + "><i>♡</i><b>0</b></button>")
    dialogs = LIGHTBOX.replace("__HEART__", heart_btn) if media else ""
    state = {"csrf": csrf, "album": {"code": album["code"], "media": media},
             "edit": {"id": album["id"], "code": album["code"]} if editor else None}
    return shell(active="album", title=f"{album['title']} · สมุดภาพซีซัน", user=user, meta=meta, login=login,
                 editor=False, main=f"<div class='gmain'>{''.join(main)}</div>", rail="", cats=[],
                 state=state, page_js=GJS, nonce=nonce, notice_html=notices(meta, notice),
                 extra_css=GCSS, dialogs=dialogs)

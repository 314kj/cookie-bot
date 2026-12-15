"""หน้า Donate บนเว็บ — เลือกแพ็ก/ของ → จ่ายเงินบนเว็บได้เลย (Stripe: PromptPay QR / บัตร)

บอทโพสต์สรุปรายการ + สถานะ (รอจ่าย → จ่ายแล้ว → ส่งของ) ในห้อง Donate ส่วนตัวบน Discord ให้เอง
คนแก้ร้านจัดรายการ Donate เก่าได้ที่ /donate/items (T-252 — ผู้เล่นไม่เห็นรายการพวกนี้แล้วตั้งแต่ T-250)
ไฟล์นี้สร้างแค่ HTML/CSS/JS — ข้อมูลทั้งหมดมาจาก backend ใน bot.py (donate_catalog / donate_orders)
"""
import html

import web_art
import web_i18n
import web_pixel
import web_site
from season import DEFAULT_FEE_BPS, DEFAULT_TIERS, TIERS as TIER_DEFS, net_of, tier_info, tier_of
from web_art import art, cookie, px
from web_theme import DAY_CSS, DAY_FONTS
from web_ui import category_list, json_for_html, notices, shell, win

# ประเภท → (รูป, สีพื้น, ชื่อ)
KIND = {"pack": ("jar", "c2", "แพ็กคุกกี้"), "game": ("parcel", "c0", "ของส่งเข้าเกม"),
        "manual": ("admin", "c3", "แอดมินส่งให้")}


def baht(satang) -> str:
    satang = int(satang or 0)
    return f"฿{satang // 100:,}" if satang % 100 == 0 else f"฿{satang / 100:,.2f}"


DCSS = """
.dmain{display:grid;gap:20px;min-width:0}
.dpanel .wc{padding:18px 20px}
.dhero{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:18px;min-height:220px;padding:26px 30px;
overflow:hidden;color:#fff}
.dhero .bgimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.dhero .pat{position:absolute;inset:0;opacity:.18;background-image:radial-gradient(#000 2px,transparent 2.4px);background-size:22px 22px}
.dhero .tx{position:relative;z-index:1;min-width:0}
.dhero h1{margin:0;font:italic 700 clamp(36px,4.4vw,64px)/1 var(--f-ui);text-transform:uppercase;text-shadow:4px 4px 0 #000,-1px -1px 0 #000}
.dhero p{margin:10px 0 0;max-width:52ch;font-size:15.5px;font-weight:600;text-shadow:0 2px 0 rgba(0,0,0,.5)}
.dhero ol{margin:16px 0 0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:8px;counter-reset:h}
.dhero ol li{counter-increment:h;display:flex;align-items:center;gap:8px;padding:4px 12px 4px 4px;background:#000;border:2px solid #fff;
font-size:13.5px;font-weight:600}
.dhero ol li::before{content:counter(h);width:24px;height:24px;display:grid;place-items:center;background:var(--gold);color:#000;
font:22px/1 var(--f-px)}
.dhero .art{position:relative;z-index:1;width:290px;transform:rotate(-8deg);filter:drop-shadow(6px 7px 0 rgba(0,0,0,.45))}
.dhero .art img{width:100%;height:auto;display:block}
.dhwin .hbox{padding:0}
.dhwin .sedit{top:44px;right:12px}
.dgrid{grid-template-columns:repeat(auto-fill,minmax(172px,1fr));gap:14px}
.dtile{text-align:center;cursor:pointer}
.dtile:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.dtile .pic{aspect-ratio:1/1}
.dtile .cover{width:100%;height:100%;display:grid;place-items:center;color:#7E6F8C}
.dtile .cover img{width:100%;height:100%;object-fit:contain;padding:10%}
.dtile .cover img.ck-foil{padding:16%}
.dtile .body{padding:8px 10px 0;align-items:center;gap:4px}
.dtile h2{font:700 16px/1.3 var(--f-ui)}
.dtile .desc{display:none}
.dtile .meta{justify-content:center;margin-top:0;padding-top:2px}
.dtile .price,.grid .dtile .price{justify-content:center;align-items:center;flex-direction:row;padding:4px 10px 12px;min-height:0}
.dtile .price b{font-size:32px}
.idpic .cover{width:100%;height:100%;display:grid;place-items:center;color:#7E6F8C}
.idpic .cover img{width:100%;height:100%;object-fit:contain;padding:10%}
.idpic .cover svg{width:96px;height:96px}
.meta .gain{color:#000;background:var(--gold);border-color:#000;font-weight:600}
.dorders .none{color:var(--dim);margin:0}
.dlist{list-style:none;margin:0;padding:0;display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));align-items:start}
.dord{display:flex;flex-direction:column;background:var(--card);border:2px solid var(--line2);padding:14px 16px;box-shadow:4px 4px 0 rgba(0,0,0,.5)}
.dord.st-pending,.dord.st-review,.dord.st-expired{border-color:var(--teal)}
.dord.st-cancelled{opacity:.65}
.dord .da{margin-top:auto;padding-top:10px}
.dh{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.dh b{font:26px/1 var(--f-px);font-weight:400;color:var(--teal2)}
.tag{font:17px/22px var(--f-px);padding:0 8px;border:2px solid #000;white-space:nowrap}
.tag.wait{background:var(--gold);color:#000}.tag.ok{background:#45E856;color:#000}
.tag.go{background:var(--teal);color:var(--on-teal)}.tag.off{background:var(--line2);color:var(--ink)}
.amt{margin-left:auto;font:26px var(--f-px)}
.steps{display:flex;list-style:none;margin:14px 0 4px;padding:0;counter-reset:s}
.steps li{flex:1;position:relative;text-align:center;font-size:12.5px;color:var(--dim);padding-top:30px;min-width:0}
.steps li::before{content:counter(s);counter-increment:s;position:absolute;top:0;left:50%;margin-left:-13px;width:26px;height:26px;
background:var(--card2);border:2px solid var(--line2);font:22px/22px var(--f-px);color:var(--muted);z-index:1;box-sizing:border-box}
.steps li::after{content:"";position:absolute;top:11px;right:50%;width:100%;height:4px;background:var(--line);z-index:0}
.steps li:first-child::after{display:none}
.steps li.done,.steps li.cur{color:var(--ink)}
.steps li.done::before{content:"✓";background:#45E856;border-color:#000;color:#000;font-family:var(--f-ui);font-size:15px}
.steps li.cur::before{background:var(--gold);border-color:#000;color:#000}
.steps li.done::after,.steps li.cur::after{background:#45E856}
.st-expired .steps li.cur::before{background:var(--line2);color:var(--ink)}
.dl{font-size:13.5px;color:var(--muted);margin:6px 0 0}
.when{font:16px var(--f-px);color:var(--dim)}
.exp{font-size:12.5px;color:var(--gold);margin:4px 0 0}
.prog{list-style:none;padding:0;margin:8px 0 0}
.prog li{display:flex;gap:8px;align-items:flex-start;font-size:13.5px;padding:3px 0}
.prog .dot{margin-top:5px;flex-shrink:0}
.da{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.btn.ghost{color:var(--muted);background:transparent;box-shadow:inset 0 0 0 2px var(--line2)}
.btn.ghost:hover{color:var(--bad);box-shadow:inset 0 0 0 2px var(--bad)}
.btn.ghost.arm{color:#2a0505;background:linear-gradient(180deg,#FFA4A4,#F04343 60%,#E22B2B);box-shadow:none}
.da .linkbtn{color:var(--muted);text-decoration:none;display:inline-flex;align-items:center;gap:4px;margin-left:auto}
.da .linkbtn:hover{color:var(--ink)}
.oerr{color:var(--bad);font-size:13.5px;margin:8px 0 0}
.oname{display:grid;gap:4px;margin-top:10px;font-size:13.5px;color:var(--muted)}
.oname .ing{height:38px;margin:0}
.dnote{margin:0;padding:12px 16px;border:2px solid #000;background:#45E856;color:#05220a;font-weight:600;display:flex;align-items:center;gap:12px;
box-shadow:4px 4px 0 rgba(0,0,0,.5)}
.dnote.wait{background:var(--card);color:var(--ink);border-color:var(--line2);border-left:8px solid var(--gold);font-weight:400}
.dnote.bad{background:var(--card);color:var(--ink);border-color:var(--line2);border-left:8px solid var(--bad);font-weight:400}
.minnote{font-size:13px;color:var(--muted)}
.minnote.neg{color:var(--bad)}
.paynote{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;font-size:12.5px;color:var(--muted);margin-top:-2px}
.paynote svg.px{color:var(--gold)}
.pend{margin:10px 0 0;padding:10px 12px;background:var(--card);border:2px solid var(--line2);font-size:13.5px}
.fixbox{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.tbox{display:grid;gap:8px;padding:0 20px 6px}
.tbox .row{display:flex;align-items:center;gap:10px}
.tbox input{flex:1;min-width:0;height:50px;padding:0 14px;border:2px solid var(--line2);background:#0D0D12;font:32px var(--f-px)}
.tbox input:focus{outline:0;border-color:var(--teal)}
.tbox .get{display:flex;align-items:center;gap:6px;font:28px var(--f-px);color:var(--gold)}
.tbox small{color:var(--dim)}
.quick{display:flex;flex-wrap:wrap;gap:6px}
.quick button{border:0;border-radius:999px;padding:2px 14px;cursor:pointer;font:22px var(--f-px);color:#111;
background:linear-gradient(180deg,#FAFAFC,#BFBFC9);box-shadow:inset 0 2px 0 rgba(255,255,255,.6)}
.quick button:hover{filter:brightness(1.08)}
.off-card .wc{padding:28px 22px;text-align:center}
.off-card img{display:block;margin:0 auto 8px}
.off-card h2{margin:0;font:700 24px var(--f-ui)}
.off-card p{color:var(--muted)}
.how{margin:0;padding-left:24px;display:grid;gap:6px;font-size:14px}
.how li::marker{font:20px var(--f-px);color:var(--teal)}
.rinfo .info{margin:12px 0 0;padding:8px 11px;border:2px solid #000;background:var(--teal);color:var(--on-teal);font-weight:600;font-size:13.5px}
.rinfo small{display:block;margin-top:8px;color:var(--dim);font:17px/1.2 var(--f-px)}
.guest .heart{color:var(--teal)}
@media (max-width:900px){.dlist{grid-template-columns:1fr}.dhero{grid-template-columns:1fr;padding:22px;min-height:180px}
.dhero .art{position:absolute;right:-30px;bottom:-14px;width:200px;opacity:.55}}
@media (max-width:620px){.dgrid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.dtile h2{font-size:14.5px}
.dtile .price b{font-size:27px}.dpanel .wc{padding:14px 12px}}
"""


def _tile(i: dict, e, editor: bool = False, adm_only: bool = False) -> str:
    key, color, label = KIND[i["kind"]]
    meta = []
    if i["cookies"]:
        meta.append(f"<span class='gain'>ได้ {i['cookies']:,}{cookie(16)}</span>")
    if i["ckx"]:
        meta.append(f"<span>{px('truck', 12)}ส่งเข้าเกมเอง</span>")
    elif not i["cookies"]:
        meta.append(f"<span>{px('user', 12)}แอดมินส่งให้</span>")
    if adm_only:
        meta.append("<span>ปิดอยู่</span>")
    if i.get("image_url"):
        cover = f"<img src='{e(i['image_url'])}' alt='' loading='lazy'>"
    elif i["kind"] == "pack":
        cover = f"<img src='{web_art.COOKIE_PACK}' alt='' loading='lazy'>"
    else:
        cover = art(key, 48)
    desc = f"<p class='desc'>{e(i['description'])}</p>" if i.get("description") else ""
    edit = (f"<button class='ebtn' type='button' data-dedit='{e(i['code'])}' aria-label='แก้ {e(i['name'])}'>"
            f"{px('edit', 24)}</button>" if editor else "")
    return (f"<article class='item dtile{' adm-only' if adm_only else ''}' tabindex='0' data-code='{e(i['code'])}' "
            f"data-kind='{i['kind']}' data-name='{e(i['name'])}' data-label='{e(label)}'>"
            f"<div class='pic'><span class='cover'>{cover}</span>{edit}</div>"
            f"<div class='body'><h2>{e(i['name'])}</h2>{desc}<div class='meta'>{''.join(meta)}</div></div>"
            f"<div class='price'><b>{baht(i['price'])}</b></div></article>")


DITEM_JS = r"""
(()=>{
const S=JSON.parse(document.getElementById('state').textContent);
const $=(s,el=document)=>el.querySelector(s);const $$=(s,el=document)=>[...el.querySelectorAll(s)];
const store={set(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}};
if(!S.dadmin)return;
const dlg=$('#dEditDlg'),form=$('#dEditForm'),err=$('#dEditErr');let delArm=0,tm=0,prevURL=null;
function openEdit(code){const raw=code?S.dadmin[code]:null;form.reset();err.textContent='';delArm=0;clearTimeout(tm);
 const f=form.elements;f.original.value=code||'';
 const v=raw||{code:'',name:'',price:'',cookies:0,ckx:'',description:'',active:true,sort:0,image_url:''};
 for(const k of['code','name','price','cookies','ckx','description','sort'])f[k].value=v[k]==null?'':v[k];
 f.active.checked=!!v.active;f.remove_image.checked=false;if(prevURL){URL.revokeObjectURL(prevURL);prevURL=null;}
 const pv=$('#dImgPrev');pv.hidden=!v.image_url;if(v.image_url)pv.src=v.image_url;$('#dRemWrap').hidden=!v.image_url;
 $('#dDel').hidden=!code;$('#dDel').textContent='ลบรายการนี้';
 $('#dEditTitle').textContent=code?'แก้รายการ Donate: '+(v.name||code):'เพิ่มรายการ Donate';
 dlg.showModal();f.name.focus();}
$$('[data-dedit]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();openEdit(b.dataset.dedit);}));
$$('[data-add-ditem]').forEach(b=>b.addEventListener('click',()=>openEdit(null)));
$$('[data-close]').forEach(b=>b.addEventListener('click',()=>b.closest('dialog').close()));
form.elements.image.addEventListener('change',()=>{const fl=form.elements.image.files[0];const pv=$('#dImgPrev');
 if(fl){if(prevURL)URL.revokeObjectURL(prevURL);prevURL=URL.createObjectURL(fl);pv.src=prevURL;pv.hidden=false;}});
const post=async(url,body,isForm)=>{const r=await fetch(url,{method:'POST',credentials:'same-origin',
 headers:isForm?{'X-CSRF-Token':S.csrf}:{'Content-Type':'application/json','X-CSRF-Token':S.csrf},
 body:isForm?body:JSON.stringify(body)});
 let d={};try{d=await r.json();}catch(e){}if(r.status===401)location.reload();return{ok:r.ok&&d.ok,d};};
const done=()=>{store.set('cc-edit',1);location.reload();};
form.addEventListener('submit',async e=>{e.preventDefault();err.textContent='';const fd=new FormData(form);
 fd.set('active',form.elements.active.checked?'1':'0');fd.set('remove_image',form.elements.remove_image.checked?'1':'0');
 const fl=form.elements.image.files[0];if(!fl)fd.delete('image');else if(fl.size>8*1024*1024){err.textContent='รูปใหญ่เกิน 8 MB';return;}
 const b=$('#dSave');b.disabled=true;
 try{const r=await post('/api/admin/donate-item',fd,true);if(r.ok)return done();err.textContent=r.d.error||'บันทึกไม่สำเร็จ';}
 catch(x){err.textContent='เน็ตหลุด ลองใหม่อีกครั้ง';}b.disabled=false;});
$('#dDel').addEventListener('click',async()=>{const b=$('#dDel');if(!delArm){delArm=1;b.textContent='กดอีกครั้งเพื่อลบจริง';
 tm=setTimeout(()=>{delArm=0;b.textContent='ลบรายการนี้';},4000);return;}
 try{const r=await post('/api/admin/donate-item/delete',{code:form.elements.original.value});if(r.ok)return done();
  err.textContent=r.d.error||'ลบไม่สำเร็จ';}catch(x){err.textContent='เน็ตหลุด ลองใหม่อีกครั้ง';}});
})();
"""

DITEM_DIALOG = (
    "<dialog id='dEditDlg' aria-labelledby='dEditTitle'><form class='dlg' id='dEditForm' method='dialog'>"
    "<h3 id='dEditTitle'>รายการ Donate</h3><div class='scroll'><input type='hidden' name='original'>"
    "<label class='fld'>รหัส<input name='code' required maxlength='20' pattern='[A-Za-z0-9_\\-]{1,20}'>"
    "<small>อังกฤษ/ตัวเลข/_ - เช่น P100</small></label>"
    "<label class='fld'>ราคา (บาท)<input name='price' required inputmode='decimal' placeholder='เช่น 100 หรือ 49.50'></label>"
    "<label class='fld w'>ชื่อที่ผู้เล่นเห็น<input name='name' required maxlength='80'></label>"
    "<label class='fld'>ได้คุกกี้ (แพ็ก)<input name='cookies' type='number' min='0' max='10000000'>"
    "<small>0 = ไม่ใช่แพ็กคุกกี้</small></label>"
    "<label class='fld'>ลำดับ (น้อยขึ้นก่อน)<input name='sort' type='number'></label>"
    "<label class='fld w'>รหัส Cookie Express (ของในเกม)<textarea name='ckx' rows='2' "
    "placeholder='CX-79MN-V4KT*2 CV-AMMF-Z6LF'></textarea><small>จ่ายแล้วส่งเข้าเกมเอง · ว่าง = ไม่มีของในเกม "
    "(ถ้าไม่ใช่แพ็กด้วย = แอดมินส่งเอง)</small></label>"
    "<label class='fld w'>คำอธิบาย<textarea name='description' maxlength='200'></textarea></label>"
    "<div class='fld w'>รูป (ไม่ใส่ = รูปเริ่มต้นตามประเภท)<div class='imgrow'><img id='dImgPrev' alt='' hidden>"
    "<input name='image' type='file' accept='image/png,image/jpeg,image/webp,image/gif'></div>"
    "<label class='fld chk' id='dRemWrap'><input type='checkbox' name='remove_image'>ลบรูปเดิม</label></div>"
    "<label class='fld chk w'><input type='checkbox' name='active'>เปิดให้ Donate (ไม่ติ๊ก = ซ่อน)</label>"
    "<p class='err w' id='dEditErr' role='alert'></p></div>"
    "<div class='acts'><button class='btn danger' id='dDel' type='button'>ลบรายการนี้</button>"
    "<button class='btn alt' type='button' data-close>ยกเลิก</button>"
    "<button class='btn' id='dSave' type='submit'>บันทึก</button></div></form></dialog>")


def render_donate_items(catalog: dict, meta: dict, user: dict = None, csrf: str = "", login: bool = False,
                        notice: str = "", nonce: str = "", admin_items: list = None) -> str:
    """หน้าจัดรายการ Donate /donate/items — คนแก้ร้านเท่านั้น (T-252 ย้ายมาจาก ?classic=1 ที่เลิกใช้แล้ว)

    หน้า Donate ที่ผู้เล่นเห็นไม่ได้โชว์รายการพวกนี้แล้ว (T-250) แต่รายการยังอยู่ในระบบ
    และยังใช้กับบิลเก่า/ของที่สั่งค้างไว้ จึงต้องมีที่แก้ของมันเอง
    """
    e = html.escape
    admin_items = admin_items or []
    site = meta.get("site") or web_site.load("")
    meta = dict(meta, site=site)
    public = {i["code"] for i in (catalog.get("items") or [])}
    cats = category_list([], None, site, {}, False)

    tiles = [_tile(i, e, True, adm_only=i["code"] not in public) for i in admin_items]
    head = win("DONATE_ITEMS.EXE",
               "<p>รายการที่ตั้งไว้ให้ซื้อเป็นชิ้นๆ ตอน Donate · "
               "หน้า Donate ที่ผู้เล่นเห็นไม่ได้โชว์รายการพวกนี้แล้ว แต่บิลเก่าและของที่ค้างอยู่ยังอ้างถึงมัน</p>"
               "<p class='galnote'>อยากให้ผู้เล่นซื้อของเป็นชิ้นๆ ให้เอาไปลงที่ "
               "<a href='/'>ร้านคุกกี้</a> แทน · รายการตรงนี้เก็บไว้เพื่อไม่ให้บิลเก่าเสีย</p>"
               f"<p class='galrow'><button class='btn' type='button' data-add-ditem>{px('plus', 24)}"
               "เพิ่มรายการ Donate</button></p>", "dpanel")
    body = (f"<h3 class='pick'>รายการทั้งหมด ({len(tiles)})</h3>"
            f"<div class='grid dgrid' id='dgrid'>{''.join(tiles)}</div>"
            if tiles else "<p class='empty'>ยังไม่มีรายการ Donate ในระบบ</p>")
    main = f"<div class='dmain'>{head}{win('LIST.EXE', body, 'dpanel')}</div>"
    rail = [win("ที่นี่คืออะไร",
                "<p>หน้านี้มีไว้ให้คนแก้ร้านดูแลรายการ Donate เก่าเท่านั้น ผู้เล่นเข้าไม่ได้</p>"
                "<ol class='how'><li>กดรูปดินสอบนรายการเพื่อแก้</li>"
                "<li>ติ๊ก \"เปิดให้ Donate\" ออก = ซ่อนจากผู้เล่น แต่บิลเก่ายังอ่านชื่อของได้</li>"
                "<li>ลบจริงเฉพาะของที่ไม่เคยมีใครซื้อ</li></ol>", "rinfo")]
    state = {"csrf": csrf, "dadmin": {i["code"]: i["raw"] for i in admin_items}}
    return shell(active="donate", title=f"จัดรายการ Donate · {meta.get('title') or 'Cookie Shop'}", user=user,
                 meta=meta, login=login, editor=True, main=main, rail="".join(rail), cats=cats, state=state,
                 page_js=DITEM_JS, nonce=nonce, notice_html=notices(meta, notice),
                 dialogs=DITEM_DIALOG, extra_css=DCSS, body_cls="dpage")

# ======================================================================================
# หน้า Donate ตัวใหม่ — ธีม "ส้มเป็นหลัก + โหมดมืด" (T-211 · Pie เคาะ 3 ธ.ค. 2026 รอบแก้ที่ 2)
#
# เล่าเรื่องจากบนลงล่าง 5 ส่วน: นี่คือใคร+ตอนนี้เป็นยังไง (หลอดเดียวของทั้งหน้า + ภาพวาด)
# → 1 เลือกยอดที่ไหว → 2 เงินไปไหน (บิล) → 3 ของตอบแทน → ท้ายหน้า
# ตัวเลขทุกตัวมาจาก WebShop.season_public() + season_me() (T-213) — ไฟล์นี้ไม่คิดเลขเงินเอง
# ค่าสี/ฟอนต์อยู่ใน web_theme.DAY_CSS ที่เดียว · ปิด JS แล้วอ่านได้ครบ (ยอดสำเร็จรูป + โหมดสี = radio+CSS)
# ======================================================================================

# ภาพวาด 4 สถานะที่ Gemini วาดไว้ เลิกใช้ตั้งแต่รอบแก้ที่ 6 (T-221) — ฉากเป็นลายเส้นวาดในหน้าแทน
# ไฟล์ยังอยู่ใน assets/web และค่านี้เก็บไว้ตามที่สั่ง (ภาพต้นแบบของสัดส่วนอยู่ kb/ref/T-211-donate/art-scene)
ART = tuple(web_art.asset(f"donate-s{i}.jpg") for i in (1, 2, 3, 4))

# ฉากลายเส้น (SVG ในหน้า ไม่มีไฟล์รูป) — ยกจาก kb/ref/T-211-donate/mock-H-line.html ที่ Pie เคาะ 3 ธ.ค.
# กฎการวาดอยู่ใน kb/ref/web-theme-3dec.md §8.2 · ของที่ห้ามใส่กลับอยู่ §8.4
# ฟ้านอกหน้าต่างเปลี่ยนด้วยคลาส p12/p38/p66/p100 ที่ <html> (มาจาก stage_of) ไม่ใช่สีในนี้
SCENE_SKY = ("นอกหน้าต่างฟ้ายังมืด", "นอกหน้าต่างฟ้ายังมืด เริ่มมีแสงจาง",
             "นอกหน้าต่างฟ้าเริ่มสาง", "นอกหน้าต่างฟ้าสว่างแล้ว")
# ฉากพิกเซลของหน้าโดเนท (Pie เคาะ 4 ธ.ค. แทนฉากลายเส้น 3 ธ.ค.)
# ตัวฉากอยู่ใน web_pixel.SCENE ซึ่ง generate จาก cookie-ops/designs/t243-brand-4dec/pixel_scene.py
# ฟ้านอกหน้าต่างยังเปลี่ยนด้วยคลาส p12/p38/p66/p100 ที่ <html> เหมือนเดิม (ผูกผ่าน --px-sky ใน DAY_CSS)
SCENE_SVG = web_pixel.SCENE

LEDE_TAIL = ("ยอดของซีซันนี้เพิ่งเริ่มเดิน", "ยอดของซีซันนี้มาได้สักพักแล้ว",
             "ยอดมาได้เกินครึ่งของซีซันแล้ว", "เหลืออีกนิดเดียวก็ครบยอดของซีซันนี้")

# ของที่ได้แต่ละขั้น — ตามตาราง T-212 §3 (ไม่โฆษณาโบนัสแต้ม เพราะยังไม่ได้ต่อเข้าการเติมแต้มจริง)
TIER_PERKS = (("tag สมาชิกในดิส", "ห้องแชทสมาชิก", "ชื่ออยู่บนหน้าเว็บคนเลี้ยงเซิฟ", "กระเป๋าของขั้นชานม"),
              ("ของขั้นชานมทั้งหมด", "กระเป๋าของขั้นกาแฟ", "ป้ายข้างชื่อในเกม"),
              ("ของขั้นกาแฟทั้งหมด", "กระเป๋าของขั้น Matcha", "เข้าเซิฟได้ก่อนตอนคนเต็ม (เร็วๆ นี้)", "เสนอหัวข้อโหวตเรื่องเซิฟ"),
              ("ของขั้น Matcha ทั้งหมด", "กระเป๋าของขั้นเหล้า", "คำขอส่วนตัว 1 เรื่องต่อซีซัน",
               "ชื่อขึ้นเครดิตตอนปิดซีซัน"))
# ของตกแต่งที่ได้ต่อขั้น (ของวางประดับในเกม ไม่ทำให้ตัวละครแข็งแกร่งขึ้น) — ชื่อตามสเปก §7
TIER_GIFT = ("แก้วชานมไข่มุก", "แก้วกาแฟร้อน", "ชุดชามัทฉะ", "ขวดเหล้ากับแก้ว")
# รูปของตกแต่งเป็นลายเส้นในหน้าเหมือนฉาก (§8.3) ชิ้นละ 1 จุดส้ม · ยกจาก mock-H
TIER_ART = (
    "<svg class='tier__art' viewBox='0 0 86 86' aria-hidden='true'>"
    "<path class='ln-2' d='M26 30h34l-5 44H31z'/>"
    "<path class='ln-2' d='M23 26h40a3 3 0 010 6H23a3 3 0 010-6z'/>"
    "<path class='ln-2' d='M48 26l6-14' stroke='var(--brand)' stroke-width='5'/>"
    "<circle cx='36' cy='64' r='3.4' fill='var(--ink)'/><circle cx='46' cy='66' r='3.4' fill='var(--ink)'/>"
    "<circle cx='41' cy='56' r='3.4' fill='var(--ink)'/></svg>",
    "<svg class='tier__art' viewBox='0 0 86 86' aria-hidden='true'>"
    "<path d='M22 34h34v26a13 13 0 01-13 13h-8a13 13 0 01-13-13z' fill='var(--brand)'/>"
    "<path class='ln-2' d='M22 34h34v26a13 13 0 01-13 13h-8a13 13 0 01-13-13z'/>"
    "<path class='ln-2' d='M56 40h6a9 9 0 010 18h-6'/>"
    "<path class='ln-3' d='M32 26c5-6-3-10 2-16M44 26c5-6-3-10 2-16'/></svg>",
    "<svg class='tier__art' viewBox='0 0 86 86' aria-hidden='true'>"
    "<path class='ln-2' d='M16 42h54v8a27 27 0 01-27 27 27 27 0 01-27-27z'/>"
    "<path class='ln-3' d='M24 50h38'/>"
    "<path class='ln-2' d='M54 42V18' stroke='var(--brand)' stroke-width='5'/>"
    "<path class='ln-3' d='M48 42c0-10 3-16 6-16s6 6 6 16'/></svg>",
    "<svg class='tier__art' viewBox='0 0 86 86' aria-hidden='true'>"
    "<path class='ln-2' d='M30 16h12v14c10 6 12 14 12 24v20H18V54c0-10 2-18 12-24z'/>"
    "<path d='M18 40h36v10H18z' fill='var(--brand)'/>"
    "<path class='ln-2' d='M18 40h36'/>"
    "<path class='ln-2' d='M60 52h14v14a7 7 0 01-7 7 7 7 0 01-7-7z'/></svg>",
)


def stage_of(pct) -> int:
    """สถานะภาพจาก % จริงของหลอด (0–25 / 25–60 / 60–90 / 90%+) — ไม่ใช่ให้คนกดเลือก"""
    try:
        pct = max(0.0, float(pct or 0))
    except (TypeError, ValueError):
        pct = 0.0
    return 1 if pct < 25 else 2 if pct < 60 else 3 if pct < 90 else 4


def _n(satang) -> str:
    """สตางค์ -> ตัวเลขบาทอ่านง่าย (ไม่มีสัญลักษณ์ ใช้กับ .num)"""
    satang = int(satang or 0)
    return f"{satang // 100:,}" if satang % 100 == 0 else f"{satang / 100:,.2f}"


def _tier_reached(paid: int, cuts) -> str:
    """ขั้นที่ยอดนี้ไปถึง (ชื่อขั้นสั้นๆ ไว้โชว์ในกล่อง 'ได้อะไร')"""
    info = tier_info(tier_of(paid, cuts))
    return info["name"] if info["tier"] else "ยังไม่ถึงขั้นแรก"


def _people_left(left: int, net: int) -> int:
    """ถ้าทุกคนช่วยเท่ายอดนี้ ต้องอีกกี่คนถึงจะครบ (ปัดขึ้น) · ครบแล้วหรือยอดเป็น 0 = 0"""
    left, net = max(0, int(left or 0)), max(0, int(net or 0))
    return -(-left // net) if left and net else 0


def _day_head(title: str, desc: str, e, sky: str = "p12") -> str:
    """หัวเอกสาร · คลาส sky ที่ <html> คือช่วงความคืบหน้า (ฟ้านอกหน้าต่างของฉากอ่านค่าจากตรงนี้)"""
    return (f"<!DOCTYPE html><html lang='th' class='{sky}'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width, initial-scale=1'>"
            f"<title>{e(title)}</title><meta name='description' content='{e(desc)}'>"
            f"{DAY_FONTS}<style>{DAY_CSS}</style>")


def _day_top(user, login: bool, e, on: bool = False, bar: dict = None) -> str:
    """แถบบน: ชื่อเว็บ + ความคืบหน้าย่อ + ลิงก์ข้ามฉาก + สลับโหมดสี 3 ทาง"""
    bar = bar or {}
    live = ""
    if on and int(bar.get("total") or 0) > 0:
        pct = min(100.0, float(bar.get("pct") or 0))
        left = int(bar.get("left") or 0)
        note = (f"<span class='live__note'>เหลือ <span class='num'>{_n(left)}</span> ฿</span>"
                if left > 0 else "<span class='live__note'>ครบเป้าแล้ว</span>")
        live = (f"<span class='live'><span class='live__pct'>{pct:.0f}%</span>"
                f"<span class='live__mini' role='img' aria-label='ความคืบหน้าของซีซัน {pct:.0f}%'>"
                f"<i style='width:{pct:.2f}%'></i></span>{note}</span>")
    if user:
        avatar = f"<img src='{e(user.get('avatar') or '')}' alt=''>" if user.get("avatar") else ""
        who = f"<span class='who'>{avatar}{e(user.get('name') or '')}</span>"
    elif login:
        who = "<a class='btn btn--ghost btn--sm' href='/login?next=/donate'>เข้าสู่ระบบด้วย Discord</a>"
    else:
        who = ""
    return ("<header class='top'><div class='wrap top__in'>"
            "<a class='mark' href='/'>Cookie <b>Cheetah</b></a><nav>"
            f"{live}"
            "<a href='#give'>ช่วยออกค่าเช่า</a><a href='#bill'>บิลของเซิฟ</a><a href='/'>ร้านคุกกี้</a><a href='/report'>แจ้งปัญหา</a>"
            f"{who}"
            "<div class='modes' role='group' aria-label='โหมดสีของหน้า'>"
            "<label for='m-auto'>ตามเครื่อง</label><label for='m-light'>สว่าง</label>"
            "<label for='m-dark'>มืด</label></div>"
            + web_i18n.SWITCH
            + "</nav></div></header>")


def _day_hero(on: bool, sn: dict, bar: dict, e) -> str:
    """ฉากที่ 1: ลายเส้นวาดในหน้า + หลอดเดียวของทั้งหน้า (ฟ้านอกหน้าต่างเปลี่ยนตาม % จริงของหลอด)"""
    pct = float(bar.get("pct") or 0) if on else 0.0
    st = stage_of(pct)
    alt = ("ภาพพิกเซล: ห้องคนดูแลเซิฟตอนดึก มีโต๊ะคอม แมวส้มนั่งบนโต๊ะ และโถคุกกี้ "
           + SCENE_SKY[st - 1])
    art = f"<div class='draw'>{SCENE_SVG.format(alt=e(alt))}</div>"
    total = int(bar.get("total") or 0) if on else 0
    done = on and total > 0 and int(bar.get("left") or 0) <= 0
    if on and total > 0:
        lede = ("เซิฟนี้ไม่มีสปอนเซอร์ ค่าเช่าเครื่องออกกันเองทุกเดือน "
                + ("ครบยอดของซีซันนี้แล้ว" if done else LEDE_TAIL[st - 1]))
        carry = []
        if int(sn.get("carry_in") or 0) > 0:
            carry.append(f"รวมยอดที่ทบมาจากซีซันก่อน {_n(sn['carry_in'])} บาทแล้ว")
        if int(sn.get("carry_out") or 0) > 0:
            carry.append(f"เกินเป้ามา {_n(sn['carry_out'])} บาท ทบไปเป็นทุนตั้งต้นของซีซันหน้า")
        p = min(100.0, pct)
        # ป้าย % อยู่ในหลอดเมื่อหลอดยาวพอ ไม่งั้นย้ายออกมาข้างนอก (ตัวเลขน้อยๆ จะได้ไม่ถูกตัด)
        # หลอดเกือบเต็ม: หยุดป้ายไว้ที่ 88% ไม่งั้นไปทับเลขเป้าที่ปลายหลอด
        inside = p >= 16
        at = min(p, 88.0) if inside else p
        pct_lbl = (f"<span class='track__pct{'' if inside else ' track__pct--out'}' "
                   f"style='inset-inline-start:{at:.2f}%;translate:{'-115%' if inside else '10%'} 0'>"
                   f"{pct:.0f}%</span>")
        people = int(sn.get("people") or 0)
        tail = (f"<span>เหลืออีก <b class='num'>{_n(bar.get('left'))}</b> ฿"
                + (f" · คนช่วยแล้ว <b class='num'>{people:,}</b> คน" if people else "") + "</span>"
                if int(bar.get("left") or 0) > 0 else "<span>ครบเป้าของซีซันนี้แล้ว</span>")
        gauge = (
            "<div class='gauge'><div class='track' role='img' "
            f"aria-label='ได้มาแล้ว {_n(bar.get('have'))} จาก {_n(bar.get('total'))} บาท "
            f"คิดเป็น {pct:.0f} เปอร์เซ็นต์'>"
            f"<div class='track__have' style='width:{p:.2f}%'></div>"
            f"<div class='track__you' id='you' style='inset-inline-start:{p:.2f}%;"
            f"width:{max(0.0, 100 - pct):.2f}%'></div>"
            f"{pct_lbl}<span class='track__goal'>{_n(bar.get('total'))} ฿</span></div>"
            f"<p class='gauge__under'><span>ได้มาแล้ว <b class='num'>{_n(bar.get('have'))}</b> ฿</span>"
            f"{tail}</p>"
            + (f"<p class='lbl' style='margin-top:var(--s-xs)'>{' · '.join(carry)}</p>" if carry else "")
            + "</div>")
    elif on:
        # เปิดซีซันแล้วแต่ยังไม่ได้กรอกรายจ่าย = ยังไม่มีเป้า · ห้ามขึ้นหลอดหรือคำว่าครบเป้า (เป้าเป็น 0)
        lede = "เซิฟนี้ไม่มีสปอนเซอร์ ค่าเช่าเครื่องออกกันเองทุกเดือน ซีซันนี้เพิ่งเปิด"
        gauge = ("<p class='msg'>ซีซันนี้ยังไม่ได้ตั้งเป้า (ยังไม่ได้กรอกรายจ่าย) "
                 "ยอดที่ช่วยตอนนี้ยังถูกเก็บเป็นทุนไว้ให้ครบถ้วน หลอดจะขึ้นตอนตั้งเป้าแล้ว</p>")
    else:
        lede = "เซิฟนี้ไม่มีสปอนเซอร์ ค่าเช่าเครื่องออกกันเองทุกเดือน รอบใหม่กำลังจะเปิด"
        gauge = "<p class='msg'>ยังไม่เปิดรอบซีซัน หลอดกับบิลจะขึ้นตอนเปิดรอบใหม่</p>"
    return ("<section class='hero'>" + art
            + "<div class='wrap hero__over'><div class='hero__grid'><div>"
            "<h1>ซื้อกาแฟกับเวลาพัก <em>ให้คนดูแลเซิฟ</em></h1>"
            f"<p class='hero__lede'>{lede}</p>"
            "<div class='hero__row'><a class='btn' href='#give'>ช่วยออกค่าเช่า</a>"
            "<a class='btn btn--ghost' href='#bill'>ขอดูบิลก่อน</a></div></div>"
            f"<div>{gauge}</div></div></div></section>")


def _day_give(catalog: dict, cuts, on: bool, fee_bps: int, bar: dict, me: dict, user,
              login: bool, enabled: bool, orders: list, e) -> tuple:
    """ฉากที่ 2 (ขั้นตอนที่ 1): เลือกยอดที่ไหว — ยอดสำเร็จรูป 4 ปุ่ม (radio+CSS) + ช่องกรอกเอง (JS ช่วยคิดสด)

    คืน (html, css ของหลอดส่วนของคุณ, ยอดที่เลือกได้เป็นบาท)
    """
    rate = int(catalog.get("rate") or 0)
    low = int(catalog.get("min") or 0)
    top_max = int(catalog.get("topup_max") or 0)
    paid = int(me.get("paid") or 0) if me.get("on") else 0
    left = int(bar.get("left") or 0) if on else 0

    picks = [c for c in cuts if c >= low and (not top_max or c <= top_max * 100)][:4]
    bahts = [-(-c // 100) for c in picks]  # ปัดขึ้น: จ่ายแล้วต้องถึงจุดตัดจริง
    default = 2 if len(bahts) > 1 else 1

    radios, labels, gauge_css = [], [], []
    rows = {"net": [], "fee": [], "pts": [], "tier": [], "people": [], "btn": []}
    for i, baht_i in enumerate(bahts, start=1):
        satang = baht_i * 100
        net = net_of(satang, fee_bps)
        radios.append(f"<input class='vh' type='radio' name='amt' id='a{i}' value='{baht_i}'"
                      f"{' checked' if i == default else ''}>")
        labels.append(f"<label for='a{i}'>{baht_i:,} ฿</label>")
        rows["net"].append(f"<span class='v{i}'>{_n(net)}</span>")
        rows["fee"].append(f"<span class='v{i}'>{_n(satang - net)}</span>")
        rows["pts"].append(f"<span class='v{i}'>{baht_i * rate:,}</span>")
        rows["tier"].append(f"<span class='v{i}'>{e(_tier_reached(paid + satang, cuts))}</span>")
        rows["people"].append(f"<span class='v{i}'>{_people_left(left, net):,}</span>")
        rows["btn"].append(f"<span class='v{i}'>{baht_i:,}</span>")
        # ส่วนของคุณต่อท้ายหลอด: เทียบกับยอดที่ยังขาด (ไม่ใช่เป้าทั้งก้อน) ตามแบบที่ Pie เห็น
        frac = min(1.0, net / left) if left > 0 else 0.0
        gauge_css.append(f":root:has(#a{i}:checked) .track__you{{transform:scaleX({frac:.4f})}}")
    for key in rows:  # ช่องที่ JS เติมตอนกรอกยอดเอง (คลาส k-<ชื่อช่อง> ให้ JS หาเจอ)
        rows[key].append(f"<span class='vLive k-{key}'>–</span>")

    def swap(key, tail=""):
        return f"<span class='swap'>{''.join(rows[key])}</span>{tail}"

    if not picks:  # จุดตัดขั้นต่ำกว่ายอดขั้นต่ำของการจ่าย -> เหลือแต่ช่องกรอกเอง
        labels.append("<span class='lbl'>กรอกยอดที่ช่องข้างล่างได้เลย</span>")

    own = ("<p class='own' data-js hidden><label class='lbl' for='own'>หรือกรอกเอง</label>"
           f"<input id='own' type='number' inputmode='numeric' min='{max(1, low // 100)}'"
           f"{f' max={top_max}' if top_max else ''} step='10' placeholder='500'"
           " aria-describedby='ownNote'><span>บาท</span></p>"
           f"<p class='lbl' id='ownNote'>ขั้นต่ำ {baht(low)} ต่อรอบ"
           + (f" · สูงสุด ฿{top_max:,}" if top_max else "") + "</p>")

    if not enabled:
        act = "<p class='msg'>ตอนนี้ปิดรับเงินบนเว็บอยู่ชั่วคราว กลับมาใหม่เร็ว ๆ นี้นะ</p>"
    elif not user:
        act = ("<p style='margin-top:var(--s-lg)'><a class='btn' href='/login?next=/donate'>"
               "เข้าสู่ระบบด้วย Discord ก่อน</a></p>" if login
               else "<p class='msg'>ช่วยค่าเช่าได้ที่ห้อง Donate บน Discord</p>")
    elif rate <= 0:
        act = "<p class='msg'>ตอนนี้ยังไม่เปิดให้กรอกยอดเอง เลือกจากรายการข้างล่างได้เลย</p>"
    else:
        label = f"ช่วยออกค่าเช่า {swap('btn')} บาท" if picks else "ช่วยออกค่าเช่าตามยอดที่กรอก"
        act = ("<p style='margin-top:var(--s-lg)'><button class='btn' id='payBtn' type='button' data-js hidden>"
               f"{label}</button></p>"
               "<noscript><p class='msg'>ช่องกรอกยอดกับปุ่มจ่ายเงินต้องเปิด JavaScript "
               "(ข้อมูลทั้งหน้าอ่านได้ปกติ)</p></noscript>")

    fee_text = (f"ช่องนี้คิดค่าธรรมเนียมให้เลย จ่าย 100 เซิฟได้จริง {_n(net_of(10_000, fee_bps))} "
                f"เพราะหักค่าธรรมเนียมตอนรับเงิน {fee_bps / 100:g}% แต่ขั้นสมาชิกนับยอดที่คุณจ่าย ไม่ใช่ยอดหลังหัก"
                if fee_bps else "ยอดที่จ่ายเข้าเซิฟเต็มจำนวน ไม่มีค่าธรรมเนียม")

    recv_rows = [f"<dt>เข้าหลอดจริง</dt><dd><em>{swap('net')}</em> ฿</dd>"] if on else []
    if fee_bps:
        recv_rows.append(f"<dt>ค่าธรรมเนียม {fee_bps / 100:g}%</dt><dd>{swap('fee')} ฿</dd>")
    if rate > 0:
        recv_rows.append(f"<dt>แต้มคุกกี้ที่ได้</dt><dd>{swap('pts')}</dd>")
    if on:
        recv_rows.append(f"<dt>ขั้นสมาชิกที่ถึง</dt><dd>{swap('tier')}</dd>")
    recv_line = (f"<p class='recv__line'>ถ้าทุกคนช่วยเท่าคุณ อีก <b>{swap('people')}</b> คนก็ครบซีซันนี้</p>"
                 if on and left > 0 else "")
    recv = f"<div class='recv'><dl>{''.join(recv_rows)}</dl>{recv_line}</div>" if recv_rows else ""

    # ---- รายการของฉัน (เรนเดอร์จากเซิฟ ปิด JS ก็เห็นสถานะ)
    mine = ""
    if user and orders:
        lis = []
        for o in orders[:4]:
            lines = " · ".join(f"{e(l['name'])} × {int(l['qty'])}" for l in (o.get("lines") or []))
            acts = []
            if o.get("pay_url"):
                acts.append(f"<a class='btn btn--sm' href='{e(o['pay_url'])}'>จ่ายเงิน</a>")
            elif "pay" in (o.get("actions") or []) or "renew" in (o.get("actions") or []):
                acts.append(f"<button class='btn btn--sm' type='button' data-js hidden "
                            f"data-pay='{int(o['id'])}'>"
                            + ("สร้างบิลใหม่" if "renew" in o["actions"] else "ยืนยันและจ่าย") + "</button>")
            if "check" in (o.get("actions") or []):
                acts.append(f"<button class='btn btn--ghost btn--sm' type='button' data-js hidden "
                            f"data-check='{int(o['id'])}'>เช็คสถานะ</button>")
            if "cancel" in (o.get("actions") or []):
                acts.append(f"<button class='btn btn--ghost btn--sm' type='button' data-js hidden "
                            f"data-cancel='{int(o['id'])}'>ยกเลิก</button>")
            lis.append(f"<li class='ord'><div class='oh'><b>{e(o.get('label') or '')}</b>"
                       f"<span class='chip'>{e(o.get('text') or '')}</span>"
                       f"<span class='amt'>{baht(o.get('total'))}</span></div>"
                       f"<p class='ol'>{lines}</p>"
                       + (f"<div class='oa'>{''.join(acts)}</div>" if acts else "") + "</li>")
        mine = f"<h3 style='margin-top:var(--s-xl)'>รายการล่าสุดของคุณ</h3><ol class='ords'>{''.join(lis)}</ol>"

    html_out = ("<section class='scene' id='give'><div class='wrap'>"
                "<span class='step'><i>1</i>เลือกยอดที่ไหว</span>"
                "<h2>ใส่เท่าไหร่ก็ได้ แล้วดูว่าขยับหลอดไปแค่ไหน</h2>"
                f"<p class='scene__lede'>{fee_text}</p>"
                f"<div class='give'><div><div class='picks'>{''.join(labels)}</div>{own}{act}"
                "<p class='msg' id='msg' hidden role='status'></p></div>"
                f"{recv}</div>{mine}</div></section>")
    return html_out, "".join(gauge_css), radios


def _day_bill(on: bool, sn: dict, segs: list, tgt: dict, fee_bps: int, e) -> str:
    """ฉากที่ 3 (ขั้นตอนที่ 2): เงินไปไหน — บิลแยกเป็นใบๆ (Pie เปิดให้คนนอกเห็นทุกบรรทัด 2 ธ.ค.)"""
    head = ("<span class='step'><i>2</i>เงินไปไหน</span>"
            "<h2>บิลใบเดียวกับที่จ่ายจริงทุกเดือน</h2>")
    if not on or not segs:
        why = ("ซีซันนี้เปิดแล้วแต่ยังไม่ได้กรอกรายการค่าใช้จ่าย บิลจะขึ้นตรงนี้ทันทีที่กรอก"
               if on else "รายการค่าใช้จ่ายจะขึ้นตอนเปิดรอบใหม่")
        return ("<section class='scene' id='bill'><div class='wrap'>" + head
                + f"<p class='msg'>{why}</p></div></section>")
    months = int(sn.get("months") or 0)
    left = int((sn.get("bar") or {}).get("left") or 0)
    slips = []
    for s in segs:
        amount = int(s.get("amount") or 0)
        if s.get("id") is None:  # ช่วงค่าธรรมเนียม (ไม่ใช่รายการที่ Pie กรอก)
            when, stamp = f"{fee_bps / 100:g}% ของยอดที่รับ", "คิดจากยอด"
        elif s.get("every_month") and months > 0:
            when, stamp = f"{_n(amount // months)} × {months} เดือน", "ทุกเดือน"
        else:
            when, stamp = "จ่ายรอบเดียวของซีซันนี้", "ครั้งเดียวจบ"
        slips.append(f"<div class='slip'><span class='slip__k'>{e(s.get('label') or '')}</span>"
                     f"<span class='slip__v'>{_n(amount)}</span>"
                     f"<span class='slip__when'>{when}</span>"
                     f"<span class='slip__stamp'>{stamp}</span></div>")
    total_stamp = f"ยังขาด {_n(left)}" if left > 0 else "ครบแล้ว"
    slips.append("<div class='slip slip--total'><span class='slip__k'>รวมทั้งซีซัน</span>"
                 f"<span class='slip__v'>{_n(tgt.get('total'))}</span>"
                 f"<span class='slip__when'>ซีซันนี้ยาว {months} เดือน</span>"
                 f"<span class='slip__stamp'>{total_stamp}</span></div>")
    return ("<section class='scene' id='bill'><div class='wrap'>" + head
            + "<p class='scene__lede'>ไม่มีอะไรซ่อน ทุกใบคือยอดรวมทั้งซีซันแล้ว "
              "ใบที่เขียนว่า \"ทุกเดือน\" บอกยอดต่อเดือนไว้ข้างล่าง</p>"
            + f"<div class='slips'>{''.join(slips)}</div>"
            + "</div></section>")


def _day_tiers(cuts, names, my_tier: int, on: bool, e) -> str:
    """ฉากที่ 4 (ขั้นตอนที่ 3): ช่วยแล้วได้อะไรกลับบ้าง"""
    cards = []
    for i, cut in enumerate(cuts[:4]):
        info = names[i] if i < len(names) else dict(TIER_DEFS[i])
        perks = "".join(f"<li>{p}</li>" for p in TIER_PERKS[i])
        mine = ("<p class='here'><span class='chip'>ขั้นของคุณตอนนี้</span></p>" if my_tier == i + 1 else "")
        cards.append(f"<div class='tier tier--{i + 1}{' tier--on' if my_tier == i + 1 else ''}'>"
                     "<span class='tier__fx' aria-hidden='true'><i></i><i></i><i></i></span>"
                     f"{TIER_ART[i]}<h3>{e(str(info.get('name') or ''))}</h3>"
                     f"<span class='num'>ตั้งแต่ {_n(cut)} ฿</span>"
                     f"<p class='tier__gift'>ของตกแต่ง: <b>{TIER_GIFT[i]}</b></p>"
                     f"<ul>{perks}</ul>{mine}</div>")
    lede = ("นับยอดที่ช่วยในซีซันนี้เท่านั้น แต้มคุกกี้ที่มีอยู่เดิมไม่เกี่ยว "
            "ขั้นที่ได้แล้วไม่ลดกลางซีซัน เว้นแต่มีการคืนเงิน")
    if not on:
        lede += " · ตัวเลขนี้เป็นของรอบที่แล้ว รอบใหม่ตั้งใหม่ได้"
    return ("<section class='scene'><div class='wrap'>"
            "<span class='step'><i>3</i>ของตอบแทน</span>"
            "<h2>Cookie Tier Donator</h2>"
            f"<p class='scene__lede'>{lede}</p>"
            f"<div class='tiers'>{''.join(cards)}</div>"
            "<p class='fine'>ของตกแต่งเป็นของวางประดับในเกม "
            "<b>ไม่มีอะไรทำให้ตัวละครแข็งแกร่งขึ้น</b> "
            "· ของบางอย่างยังทำอยู่ ทยอยเปิดให้ในซีซันนี้</p>"
            "</div></section>")


def _day_foot(meta: dict, editor_link: bool, e) -> str:
    extra = " · <a href='/donate/items'>จัดรายการ Donate</a>" if editor_link else ""
    invite = (f" · <a href='{e(meta.get('invite_url') or '')}'>ดิสคอร์ด</a>" if meta.get("invite_url") else "")
    return ("<footer class='foot'><div class='wrap'>"
            "<nav><a href='/'>ร้านคุกกี้</a><a href='#give'>ช่วยออกค่าเช่า</a><a href='#bill'>บิลของเซิฟ</a></nav>"
            "<p>เงินที่ได้ใช้จ่ายค่าเช่าเครื่องกับค่าดูแลเซิฟตามบิลข้างบน ส่วนที่เกินเป้าทบเป็นทุนของซีซันหน้า</p>"
            f"<p>{e(meta.get('footer') or '')}{invite}{extra}</p>"
            "</div></footer>")


# จำธีมที่เลือกไว้ร่วมกับหน้าอื่นของเว็บ (คีย์เดียวกับ web_ui.RESTORE_JS) — Pie 4 ธ.ค.
THEME_MEMORY_JS = r"""
(()=>{try{
 const t=localStorage.getItem('cc-theme');
 if(t==='dark'||t==='light'){const el=document.getElementById(t==='dark'?'m-dark':'m-light');
  if(el)el.checked=true;}
 const l=localStorage.getItem('cc-lang');
 if(l==='en'||l==='th'){const el=document.getElementById(l==='en'?'lg-en':'lg-th');if(el)el.checked=true;}
 addEventListener('change',e=>{const i=e.target;if(!i)return;
  if(i.name==='ckLang'){try{localStorage.setItem('cc-lang',i.id==='lg-en'?'en':'th');}catch(x){}return;}
  if(i.name!=='mode')return;
  if(i.id==='m-auto'){try{localStorage.removeItem('cc-theme');}catch(x){}return;}
  try{localStorage.setItem('cc-theme',i.id==='m-dark'?'dark':'light');}catch(x){}},true);
}catch(e){}})();
"""

DAY_JS = r"""
(()=>{
const S=JSON.parse(document.getElementById('state').textContent);
const $=(s,r=document)=>r.querySelector(s);const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const fmt=n=>Number(n).toLocaleString('th-TH');
const baht=s=>'฿'+fmt(Math.round((+s||0)/100));
const safe=u=>typeof u==='string'&&u.startsWith('https://');
$$('[data-js]').forEach(x=>{x.hidden=false;});
const box=$('#msg');
function msg(t,bad){if(!box)return;box.textContent=t||'';box.hidden=!t;box.className='msg'+(bad?' msg--bad':'');}
async function post(url,body){
 try{const r=await fetch(url,{method:'POST',credentials:'same-origin',
  headers:{'Content-Type':'application/json','X-CSRF-Token':S.csrf},body:JSON.stringify(body)});
 let d=null;try{d=await r.json();}catch(e){}
 if(r.status===401){location.reload();return{kind:'reload'};}
 if(r.ok&&d&&d.ok)return{kind:'ok',d:d};
 if(d&&d.ok===false&&r.status>=400&&r.status<500)return{kind:'refused',d:d};
 return{kind:'unknown',d:d};}catch(e){return{kind:'unknown',d:null};}}
const uuid=()=>crypto.randomUUID?crypto.randomUUID():String(Date.now())+Math.random().toString(16).slice(2);
// ---------- กรอกยอดเอง: คิดสดให้ดู (เลขที่โชว์เท่านั้น ยอดจริงเซิฟคิดใหม่ตอนสร้างบิล) ----------
const own=$('#own');
const feeOf=s=>Math.ceil(s*S.fee_bps/10000);              // เหมือน season.fee_of (ปัดขึ้น)
const money=s=>s%100?(s/100).toLocaleString('th-TH',{minimumFractionDigits:2,maximumFractionDigits:2}):fmt(s/100);
const tierOf=s=>{let i=0;S.cuts.forEach((c,n)=>{if(s>=c)i=n+1;});
 i=Math.max(i,S.tier||0);                                  // ขั้นที่ได้แล้วไม่ลดกลางซีซัน (เหมือน member_view)
 return i?S.tier_names[i-1]:'ยังไม่ถึงขั้นแรก';};
let keep=null;   // ปุ่มสำเร็จรูปที่ถอดติ๊กไว้ตอนกรอกเอง (ป้ายจะได้ไม่โกหก และกดปุ่มเดิมซ้ำได้)
function live(){
 if(!own)return;
 const b=Math.floor(+own.value||0);
 const y=$('#you');
 if(b<=0){document.body.classList.remove('own-on');if(y)y.style.transform='';
  if(keep){const p=document.getElementById(keep);if(p)p.checked=true;keep=null;}return;}
 const now=$('input[name=amt]:checked');
 if(now){keep=now.id;now.checked=false;}
 const s=b*100,fee=feeOf(s),net=s-fee;
 const put=(k,v)=>{$$('.vLive.k-'+k).forEach(el=>{el.textContent=v;});};
 put('net',money(net));put('fee',money(fee));
 put('pts',fmt(b*S.rate));put('tier',tierOf(S.paid+s));put('btn',fmt(b));
 put('people',S.left>0?fmt(Math.ceil(S.left/Math.max(1,net))):'0');
 document.body.classList.add('own-on');
 if(y&&S.left>0)y.style.transform='scaleX('+Math.min(1,net/S.left).toFixed(4)+')';}
if(own){own.addEventListener('input',live);live();}
$$('input[name=amt]').forEach(r=>r.addEventListener('change',()=>{
 keep=null;if(own&&own.value){own.value='';live();}}));
// ---------- จ่ายเงิน (ทางเดิมของ Stripe ทั้งหมด) ----------
function picked(){const b=own?Math.floor(+own.value||0):0;if(b>0)return b;
 const r=$('input[name=amt]:checked');return r?Math.floor(+r.value)||0:0;}
let busy=false,hold=null;
async function send(btn,key,make,label){
 if(busy)return;
 let body;
 if(hold&&hold.key===key)body=hold.body;else{body=make();hold={key:key,body:body};}
 busy=true;const old=btn.innerHTML;btn.disabled=true;btn.textContent=label;msg('');
 const r=await post('/api/donate/checkout',body);
 busy=false;btn.disabled=false;btn.innerHTML=old;
 if(r.kind==='reload')return;
 if(r.kind==='ok'){hold=null;if(safe(r.d.pay_url)){btn.disabled=true;location.href=r.d.pay_url;return;}
  msg(r.d.paid?'จ่ายแล้ว ขอบคุณที่ช่วยออกค่าเช่านะ':'สร้างรายการแล้ว ดูสถานะได้ที่รายการล่าสุด');
  setTimeout(()=>location.reload(),1500);return;}
 if(r.kind==='refused'){hold=null;msg((r.d&&r.d.error)||'ส่งไม่สำเร็จ ลองใหม่อีกครั้ง',1);
  if(r.d&&r.d.code==='changed')setTimeout(()=>location.reload(),2500);return;}
 msg('ยังไม่รู้ผล (เน็ตหรือเซิฟสะดุด) — กดอีกครั้งได้เลย ระบบจะไม่สร้างบิลซ้ำ',1);}
const payBtn=$('#payBtn');
if(payBtn)payBtn.addEventListener('click',()=>{
 const b=picked();
 if(!b){msg('ใส่ยอดที่อยากช่วยก่อนนะ',1);if(own)own.focus();return;}
 if(b*100<S.min){msg('ขั้นต่ำ '+baht(S.min)+' ต่อรอบ',1);return;}
 if(S.topup_max&&b>S.topup_max){msg('สูงสุด ฿'+fmt(S.topup_max)+' ต่อรอบ',1);return;}
 send(payBtn,'topup:'+b,()=>({nonce:uuid(),ingame:'',topup:b,expected_total:b*100,items:[]}),'กำลังสร้างบิล…');});
async function act(btn,url,id,label){if(busy)return;busy=true;const old=btn.textContent;
 btn.disabled=true;btn.textContent=label;msg('');
 const r=await post(url,{id:id});busy=false;btn.disabled=false;btn.textContent=old;
 if(r.kind==='reload')return;
 if(r.kind==='ok'){location.reload();return;}
 msg((r.d&&r.d.error)||'ทำไม่สำเร็จ ลองใหม่อีกครั้ง',1);}
$$('[data-pay]').forEach(b=>b.addEventListener('click',async()=>{if(busy)return;busy=true;
 const old=b.textContent;b.disabled=true;b.textContent='กำลังสร้างบิล…';msg('');
 const body={id:+b.dataset.pay};  // ชื่อในเกมใช้ของที่เก็บไว้ในออเดอร์ (หน้านี้ไม่มีช่องกรอกแล้ว)
 const r=await post('/api/donate/pay',body);busy=false;b.disabled=false;b.textContent=old;
 if(r.kind==='reload')return;
 if(r.kind==='ok'){if(safe(r.d.pay_url)){b.disabled=true;location.href=r.d.pay_url;return;}location.reload();return;}
 msg((r.d&&r.d.error)||'สร้างบิลไม่สำเร็จ ลองใหม่อีกครั้ง',1);}));
$$('[data-check]').forEach(b=>b.addEventListener('click',()=>act(b,'/api/donate/check',+b.dataset.check,'กำลังเช็ค…')));
$$('[data-cancel]').forEach(b=>{let arm=0,tm=0;b.addEventListener('click',()=>{
 if(!arm){arm=1;b.textContent='กดอีกครั้งเพื่อยกเลิก';tm=setTimeout(()=>{arm=0;b.textContent='ยกเลิก';},4000);return;}
 clearTimeout(tm);act(b,'/api/donate/cancel',+b.dataset.cancel,'กำลังยกเลิก…');});});
// ---------- กลับมาจากหน้าจ่ายเงิน (?paid=ID) ----------
(()=>{if(!S.csrf)return;const p=new URLSearchParams(location.search);const id=+p.get('paid')||0;if(!id)return;
 try{history.replaceState(null,'',location.pathname+'#give');}catch(e){}
 const o=(S.orders||[]).find(x=>x.id===id);
 if(o&&o.step>=2){msg('ได้รับยอด '+o.label+' แล้ว ขอบคุณที่ช่วยออกค่าเช่านะ');return;}
 msg('กำลังเช็คยอดกับระบบจ่ายเงิน…');let k=0;
 const tick=async()=>{const r=await post('/api/donate/check',{id:id});const x=r.d&&r.d.order;
  if(x&&x.step>=2){msg('ได้รับยอดแล้ว ขอบคุณที่ช่วยออกค่าเช่านะ');setTimeout(()=>location.reload(),1800);return;}
  if(++k>=12){msg('ยังไม่เห็นยอด — ถ้าจ่ายแล้วรอสักครู่แล้วกด "เช็คสถานะ" ที่รายการล่าสุด');return;}
  setTimeout(tick,4000);};tick();})();
})();
"""


def render_donate(catalog: dict, meta: dict, user: dict = None, csrf: str = "", login: bool = False,
                  notice: str = "", nonce: str = "", orders: list = None, enabled: bool = True,
                  admin_items: list = None, season: dict = None, me: dict = None) -> str:
    """หน้า Donate ตัวใหม่ (T-211 รอบแก้ 2) — 5 ส่วนเล่าเรื่องจากบนลงล่าง สร้างจากข้อมูลจริงทั้งหมด

    season: WebShop.season_public() · me: WebShop.season_me(uid) (None = ยังไม่ล็อกอิน)
    catalog/orders/enabled: ของเดิมจาก donate_catalog() / donate_orders() — ทางจ่ายเงินไม่เปลี่ยน
    """
    e = html.escape
    orders = orders or []
    sn = season if isinstance(season, dict) else {}
    me = me if isinstance(me, dict) else {}
    on = bool(sn.get("on"))
    bar = sn.get("bar") or {}
    tgt = sn.get("target") or {}
    segs = sn.get("segments") or []
    cuts = list(sn.get("tiers") or DEFAULT_TIERS)
    names = list(sn.get("tier_names") or TIER_DEFS)
    fee_bps = int(sn.get("fee_bps") or 0) if on else DEFAULT_FEE_BPS
    my_tier = int(me.get("tier") or 0) if me.get("on") else 0
    editor = bool(user and user.get("editor") and admin_items is not None)

    give, gauge_css, radios = _day_give(catalog, cuts, on, fee_bps, bar, me, user, login,
                                        enabled, orders, e)
    head_notice = ""
    if notice or meta.get("notice"):
        head_notice = f"<div class='wrap'><p class='msg'>{e(notice or meta.get('notice') or '')}</p></div>"
    # ขั้นตั้งต้นจากยอดโดเนทก่อนมีระบบซีซัน (T-228) — ของเจ้าตัวคนเดียว ไม่ใช่ยอดคนอื่น
    fnd = (me.get("founder") or {}) if isinstance(me, dict) else {}
    if int(fnd.get("total") or 0) > 0:
        head_notice += ("<div class='wrap'><p class='msg'>🏅 "
                        + e(str(fnd.get("badge") or ""))
                        + " · ยอดที่เคยให้มาก่อนหน้านี้รวม "
                        + baht(fnd.get("total"))
                        + (" → ขั้นตั้งต้น "
                           + e(str(fnd.get("emoji") or "")) + " "
                           + e(str(fnd.get("name") or "")) if int(fnd.get("tier") or 0) else "")
                        + "</p></div>")
    if not on:
        head_notice += ("<div class='wrap'><p class='msg'>ยังไม่เปิดรอบซีซัน — ยอดที่จ่ายช่วงนี้"
                        "จะยังไม่ถูกนับเข้าหลอดหรือขั้นสมาชิก</p></div>")

    modes = ("<input class='vh' type='radio' name='mode' id='m-auto' checked>"
             "<input class='vh' type='radio' name='mode' id='m-light'>"
             "<input class='vh' type='radio' name='mode' id='m-dark'>"
             + web_i18n.SWITCH_INPUTS          # ช่องจริงของปุ่มไทย/EN (ป้ายอยู่บนแถบบน)
             + f"<script nonce='{e(nonce)}'>{THEME_MEMORY_JS}</script>")
    # CSS ก้อนเล็กที่ต้องคิดจากตัวเลขจริง: ส่วนของคุณบนหลอดต่อยอดสำเร็จรูปแต่ละปุ่ม (ไม่มีค่าสีในนี้)
    page_css = f"<style>{gauge_css}</style>" if gauge_css else ""
    state = {"csrf": csrf if user else "", "min": int(catalog.get("min") or 0),
             "topup_max": int(catalog.get("topup_max") or 0), "rate": int(catalog.get("rate") or 0),
             "fee_bps": fee_bps, "cuts": [int(c) for c in cuts],
             "tier_names": [str(t.get("name") or "") for t in names],
             "paid": int(me.get("paid") or 0) if me.get("on") else 0,
             "tier": int(me.get("tier") or 0) if me.get("on") else 0,
             "left": int(bar.get("left") or 0) if on else 0, "orders": orders}
    title = f"ช่วยออกค่าเช่าเซิฟ · {meta.get('title') or 'Cookie Cheetah'}"
    desc = ("ซื้อกาแฟกับเวลาพักให้คนดูแลเซิฟ Cookie Cheetah — เปิดบิลค่าใช้จ่ายของเซิฟทุกบรรทัด "
            "พร้อมหลอดซีซันและของตอบแทนตามขั้น")
    # ช่วงความคืบหน้าของฉาก: ฟ้านอกหน้าต่างอ่านจากคลาสที่ <html> (ไม่ใช่ของที่คนกดเลือก)
    sky = ("p12", "p38", "p66", "p100")[stage_of(float(bar.get("pct") or 0) if on else 0.0) - 1]
    doc = (_day_head(title, desc, e, sky) + page_css + "</head><body>"
            + modes + "".join(radios)
            + _day_top(user, login, e, on, bar) + "<main>" + head_notice
            + _day_hero(on, sn, bar, e) + give
            + _day_bill(on, sn, segs, tgt, fee_bps, e)
            + _day_tiers(cuts, names, my_tier, on, e)
            + "</main>" + _day_foot(meta, editor, e)
            + f"<script type='application/json' id='state'>{json_for_html(state)}</script>"
            + f"<script nonce='{e(nonce)}'>{DAY_JS}</script></body></html>")
    return web_i18n.bilingual(doc)

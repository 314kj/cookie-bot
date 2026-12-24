"""หน้า Patch Update (/updates): แพตช์แต่ละรอบเป็นตารางข้อมูลสำหรับผู้เล่น + แท็บ Tier อาวุธ

ข้อมูลและกติกาอยู่ใน updates.py · ไฟล์นี้สร้างแค่ HTML/CSS/JS ในธีมเดิมของเว็บ
แพตช์ที่ยังไม่เปิด (live=False) เห็นเฉพาะคนแก้ร้าน
"""
import html
import re
from urllib.parse import quote

import updates
import web_site
import web_weapons
from web_art import px
from web_ui import notices, shell, win

NAME = {k: n for k, n, _ in updates.TOPICS}
ICON = {k: i for k, _, i in updates.TOPICS}

# หน้านี้พื้นดำเป็นค่าเริ่มต้น (Pie: พื้นสว่างแสบตา) กดสลับสว่างได้ และจำแยกจากหน้าอื่น
UCSS = """
:root{--tile:color-mix(in srgb,var(--ink) 7%,transparent)}
:root:has(#th-dark:checked){--page:#0B0B0D;--bg:#0B0B0D;--panel:#131316;--card:#19191D;--card2:#222228;--line:#2C2C33;--line2:#42424B;
--outline:#000;--ink:#EDEBE7;--muted:#ABA8A2;--dim:#8D8A85;--chrome:#1D1D22;--chrome-d:#0F0F12;--paper:#19191D;--paper-dot:#222228}
:root:has(#th-dark:checked) :is(.upwi i,.wps,.mats i){filter:drop-shadow(0 0 1px rgba(255,255,255,.5))}
:root:has(#th-dark:checked) body::before{background:#0B0B0D}
:root:has(#th-dark:checked) body::after{opacity:0}
.uptabs{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}
.uptabs a{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 18px;border:2px solid var(--line2);
border-radius:999px;background:var(--card);color:var(--ink);font:600 15.5px var(--f-ui);text-decoration:none}
.uptabs a:hover{border-color:var(--teal)}
.uptabs a[aria-current]{background:var(--teal);color:var(--on-teal);border-color:var(--outline)}
.uphead{display:flex;flex-wrap:wrap;gap:12px;align-items:end;justify-content:space-between;margin:0 0 14px}
.uphead h2{margin:0;font-size:27px;line-height:1.25}.uphead p{margin:2px 0 0;color:var(--muted)}
.upbar{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px;align-items:center}
.upbar button,.upbar select,.upb{display:inline-flex;align-items:center;gap:7px;height:38px;padding:0 14px;border-radius:999px;
border:2px solid var(--line2);background:var(--card);color:var(--ink);font:600 14px var(--f-ui);cursor:pointer;white-space:nowrap}
.upbar button:hover,.upbar select:hover,.upb:hover{border-color:var(--teal)}
.upbar button[aria-pressed=true]{background:var(--ink);color:var(--page);border-color:var(--ink)}
.upb.main{background:var(--teal);color:var(--on-teal);border-color:var(--outline)}
.upb.bad{color:var(--bad)}
.upl{color:var(--muted);font-weight:600;font-size:14px}
.uplist{display:grid;gap:26px}
.uppost{min-width:0}
.upcredit{margin:0 0 12px;color:var(--muted);font-size:13px;line-height:1.6}
.uph{display:grid;grid-template-columns:44px minmax(0,1fr) auto;gap:14px;align-items:center;margin:0 0 10px}
.upic{width:44px;height:44px;display:grid;place-items:center;color:#1A1613}
.u-weapon{background:#F2A0B8}.u-mod{background:#B8E6A0}.u-item{background:#F2D58A}.u-system{background:#D5B6F2}
.u-news{background:#9ED8F2}
.uph h3{margin:0;font-size:20px;line-height:1.35}.uph p{margin:1px 0 0;color:var(--muted);font-size:14.5px}
.uptodo{display:inline-block;margin:0 0 10px;padding:7px 12px;background:var(--teal);color:var(--on-teal);font-weight:700}
.upnotes{margin:0 0 14px}.upnotes h4{margin:14px 0 4px;font-size:17px}.upnotes ul{margin:0;padding-left:22px;line-height:1.75}.upnotes p{margin:0 0 6px}
.uptw{overflow-x:auto;margin:0 0 14px;border:2px solid var(--line2);background:var(--card)}
.uptw table{width:100%;border-collapse:separate;border-spacing:0;font-size:15px}
.uptw caption{text-align:left;padding:10px 14px;font:700 15px var(--f-ui);background:var(--card2);border-bottom:2px solid var(--line2)}
.uptw th,.uptw td{padding:9px 14px;border-bottom:2px solid var(--line);text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.uptw thead th{color:var(--muted);font:600 13.5px var(--f-ui)}
.uptw th:first-child{text-align:left;position:sticky;left:0;background:var(--card);z-index:1}
.uptw tbody th{font-weight:600}
.uptw td.tx,.uptw th.tx{text-align:left;white-space:normal;min-width:120px}
.uptw tr>*+*{border-left:2px solid var(--line)}
.uptw thead th{background:var(--card2);border-bottom-color:var(--line2)}
.uptw thead th:first-child{background:var(--card2)}
.uptw tr>:first-child{border-right:2px solid var(--line2)}.uptw tr>:nth-child(2){border-left:0}
.uptw tbody tr:last-child>*{border-bottom:0}
.uptw tbody tr:hover>*{background:var(--card2)}
.upw{display:flex;align-items:center;gap:12px}
.upwi{flex:none;width:48px;height:48px;display:grid;place-items:center;background:var(--tile);border-radius:10px}
.upwi i{display:block;flex:none;width:32px;height:32px;background:url(/a/weapons.png) no-repeat;image-rendering:pixelated}
.upwi.g i{background-image:url(/a/mats.png)}
.uptw tbody tr:has(.upw)>*{padding-top:5px;padding-bottom:5px}
.upblog{max-width:860px;width:100%;margin:0 auto;border:2px solid var(--line2);background:var(--card)}
.upblog img{display:block;width:100%;height:auto;border-bottom:2px solid var(--line2)}
.upblog>div{padding:26px 32px 30px}
.upblog .uped{float:right;margin:0 0 8px 12px}
.upblog .meta{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin:0 0 10px;color:var(--muted);font-size:14.5px}
.upblog .meta b{padding:2px 12px;background:var(--teal);color:var(--on-teal);font-size:13.5px}
.upblog h3{margin:0 0 8px;font-size:34px;line-height:1.25}
.upblog h4{margin:26px 0 8px;font-size:21px;line-height:1.35}
.upblog ul{margin:0 0 12px;padding-left:22px;font-size:16.5px;line-height:1.75}
.upblog .lead{margin:0 0 20px;padding:0 0 20px;border-bottom:2px solid var(--line2);font-size:18px;color:var(--muted)}
.upblog .txt{margin:0 0 12px;font-size:16.5px;line-height:1.75}
.upblog .uptodo{display:block;margin:20px 0 0;padding:14px 18px}
.upblog .uptw{margin:18px 0 0}
.tier{flex:none;min-width:26px;padding:0 7px;text-align:center;font:800 14px/24px var(--f-ui);font-style:normal;color:#1A1613;border-radius:7px}
.tS{background:#F2A0B8}.tA{background:#F2D58A}.tB{background:#B8E6A0}.tC{background:#9ED8F2}.tD{background:#C9C3B8}
.st{font-size:20px;line-height:1.2}
.rtab tbody tr>*{vertical-align:middle}.uptw.rtab tbody th:first-child{width:44%;min-width:380px;padding:14px 16px;white-space:normal}
.rtab .upw{font-size:17px}
.rc{margin:10px 0 0;border:2px solid var(--line);border-left:4px solid var(--teal);border-radius:0 10px 10px 0;background:var(--tile);font-weight:400;font-size:14.5px}
.rc summary{display:flex;align-items:center;gap:8px;padding:6px 12px;font:700 14px var(--f-ui);color:var(--teal2);cursor:pointer;list-style:none}
.rc summary::-webkit-details-marker{display:none}.rc summary::after{content:"+";margin-left:auto;font-size:17px;line-height:1}.rc[open] summary::after{content:"–"}
.rc .mats{padding:0 12px 8px!important}
.rm{display:flex;flex-wrap:wrap;align-items:center;gap:4px 10px;margin:0;padding:6px 12px;border-top:2px solid var(--line)}
.rm em{min-width:66px;font-style:normal;font-size:13px;color:var(--muted)}.rm b{color:var(--teal2)}
.it{display:inline-flex;align-items:center;gap:6px;margin-right:14px}.it i{flex:none;width:24px;height:24px;background:url(/a/mats.png) no-repeat;background-size:768px auto;background-position:var(--p);image-rendering:pixelated}
.rc.no{display:flex;flex-wrap:wrap;align-items:center;border-left-color:var(--line2)}.rc.no .rm{border:0;padding-left:0}.rc.no .rm em{min-width:0}.rno{margin:0;padding:6px 12px;font:700 14px var(--f-ui);color:var(--dim)}
.uptw thead button{display:inline-flex;align-items:center;gap:7px;padding:4px 0;border:0;background:none;color:inherit;font:inherit;cursor:pointer;white-space:nowrap}
.uptw thead button:hover,.uptw th[aria-sort] button{color:var(--ink)}
.uptw thead i{display:grid;gap:2px}.uptw thead i::before,.uptw thead i::after{content:"";width:0;height:0;border:4px solid transparent;opacity:.45}
.uptw thead i::before{border-top:0;border-bottom:5px solid currentColor}.uptw thead i::after{border-bottom:0;border-top:5px solid currentColor}
.uptw th[aria-sort=ascending] i::before,.uptw th[aria-sort=descending] i::after{opacity:1;color:var(--teal)}
.upsort{display:none}
.best{color:var(--teal2)}
.chips{display:flex;flex-wrap:wrap;gap:5px}.chips span{padding:1px 10px;border-radius:999px;background:var(--tile);font-size:14px;white-space:nowrap}
.upgo{text-decoration:none;border-radius:7px}.upgo:hover .tier{box-shadow:0 0 0 2px var(--ink)}
.uptool{margin:0 0 14px;padding:12px 12px 2px;border:2px solid var(--line2);background:var(--card2)}.uptool .upbar{margin:0 0 10px}
.upfind{display:flex;align-items:center;gap:8px;flex:1;min-width:210px;height:38px;padding:0 14px;border:2px solid var(--line2);border-radius:999px;background:var(--card);color:var(--muted)}
.upfind:focus-within{border-color:var(--teal)}.upfind input{flex:1;min-width:0;border:0;outline:0;background:none;color:var(--ink);font:400 15px "IBM Plex Sans Thai",sans-serif}
.upcnt{margin-left:auto;color:var(--muted);font-weight:600;font-size:14px;white-space:nowrap}
.uptw tbody tr{transition:background-color .12s}.uptw tbody tr:hover>*:first-child{box-shadow:inset 4px 0 0 var(--teal)}
.uppost+.uppost:not(.upblog){padding-top:26px;border-top:2px dashed var(--line2)}
@media (min-width:1280px){.uptw{overflow:visible}.uptw thead th{position:sticky;top:var(--uptop,70px);z-index:3}.uptw thead th:first-child{z-index:4}}
.upzero{color:var(--dim)}
.upstate{display:inline-block;margin-left:8px;padding:1px 10px;border-radius:999px;border:2px dashed var(--line2);color:var(--muted);
font:600 13px/1.7 var(--f-ui);vertical-align:4px}
.upstate.on{border:2px solid var(--outline);background:#5BC46B;color:#1A1613}
.upnone{padding:20px;color:var(--muted)}
.uped{display:flex;gap:6px}.uped .upb{height:34px;padding:0 11px}
.updlg{width:min(860px,96vw);max-height:94vh;border:2px solid var(--line2);background:var(--panel);color:var(--ink);padding:20px}
.updlg::backdrop{background:rgba(26,22,19,.72)}
.updlg h2{margin:0 0 12px;font-size:21px}
.updlg label{display:grid;gap:4px;margin:0 0 12px;font-weight:600;font-size:14.5px}
.updlg label small{font-weight:400;color:var(--muted)}
.updlg input,.updlg select,.updlg textarea{padding:9px 12px;border:2px solid var(--line2);background:var(--card);color:var(--ink);
font:400 15px/1.5 "IBM Plex Sans Thai",sans-serif;width:100%}
.updlg textarea[name=tables]{font-family:Consolas,"IBM Plex Sans Thai",monospace;font-size:14px;white-space:pre;overflow:auto}
.updlg .two{display:grid;grid-template-columns:190px minmax(0,1fr);gap:12px}
.updlg .acts{display:flex;gap:8px;justify-content:flex-end;align-items:center}
.updlg .err{flex:1;margin:0;color:var(--bad);font-weight:600}
@media (max-width:640px){.uph{grid-template-columns:40px minmax(0,1fr)}.uph>.uped{grid-column:1/3}.upic{width:40px;height:40px}
.updlg .two{grid-template-columns:minmax(0,1fr);gap:0}
.upsort{display:flex;align-items:center;gap:10px;padding:10px 14px;border-bottom:2px solid var(--line2);font-weight:600;font-size:14px;color:var(--muted)}
.upsort select{flex:1;min-width:0;height:40px;padding:0 10px;border:2px solid var(--line2);background:var(--card);color:var(--ink);font:600 14.5px var(--f-ui)}
.upfind{flex-basis:100%}
.rtab table,.rtab tbody,.rtab caption,.rtab tbody th{display:block}.rtab thead{display:none}
.rtab tbody tr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-bottom:2px solid var(--line2)}.rtab tbody tr[hidden]{display:none}
.uptw.rtab tbody th:first-child{grid-column:1/-1;max-width:none;min-width:0;width:auto;border-right:0;padding:14px 14px 8px}
.uptw.rtab tbody td{border:0!important;padding:6px 14px 12px;min-width:0;text-align:left;white-space:normal}
.rtab td:has(.chips){grid-column:span 2}.rtab td::before{content:attr(data-h);display:block;margin:0 0 2px;color:var(--muted);font-size:12.5px;font-weight:600}
.upblog>div{padding:18px 18px 22px}.upblog h3{font-size:24px}
.uptw th,.uptw td{padding:8px 11px}
.uptw th:first-child{white-space:normal;min-width:150px;max-width:165px}
.upw{gap:9px}.upwi{width:42px;height:42px}}
"""

UJS = r"""
(()=>{const $=i=>document.getElementById(i),all=s=>[...document.querySelectorAll(s)],S=JSON.parse($('state').textContent);let tp='';
function topic(){let n=0;all('.uppost').forEach(p=>{p.hidden=!!tp&&p.dataset.up!==tp;if(!p.hidden)n++});
 all('[data-ut]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.ut===tp));if($('upNone'))$('upNone').hidden=n>0}
if($('upPick'))$('upPick').onchange=e=>{location.href='/updates?p='+encodeURIComponent(e.target.value)};
async function send(body,err){const no=t=>{if(err)err.textContent=t;else alert(t)};
 try{const r=await fetch('/api/admin/updates',{method:'POST',credentials:'same-origin',headers:{'Content-Type':'application/json','X-CSRF-Token':S.csrf},body:JSON.stringify({...body,rev:S.rev})});
  const j=await r.json();if(!j.ok){no(j.error||'บันทึกไม่สำเร็จ');return}if(j.go===location.pathname+location.search)location.reload();else location.href=j.go}
 catch(e){no('ต่อเซิร์ฟเว็บไม่ได้ ลองใหม่อีกครั้ง')}}
function skill(p){const g=s=>p.querySelector(s),s=(g('[data-us][aria-pressed=true]')||{dataset:{us:''}}).dataset.us,q=((g('[data-uq]')||{}).value||'').trim().toLowerCase(),
  tk=[...p.querySelectorAll('[data-uk]:checked')].map(x=>x.dataset.uk);let n=0,all=0;
 p.querySelectorAll('.uptw').forEach(t=>{const r=[...t.querySelectorAll('tbody tr')];
  r.forEach(x=>{all++;x.hidden=!!s&&x.dataset.sk!==s||!tk.every(k=>k in x.dataset)||!!q&&!x.textContent.toLowerCase().includes(q);if(!x.hidden)n++});t.hidden=r.every(x=>x.hidden)});
 g('.upnohit').hidden=n>0;g('.upcnt').textContent=n===all?all+' ชิ้น':'เจอ '+n+' จาก '+all+' ชิ้น'}
const val=(tr,i)=>{if(!i)return tr.dataset.n||'';const s=tr.children[i].textContent.trim(),n=s.replace(/,/g,'');return n!==''&&!isNaN(n)?+n:s};
function sort(t,i,d){const b=t.tBodies[0];[...b.rows].sort((x,y)=>{const a=val(x,i),c=val(y,i);return(typeof a==='number'&&typeof c==='number'?a-c:String(a).localeCompare(String(c),'th'))*d}).forEach(r=>b.append(r));
 [...t.tHead.rows[0].cells].forEach((h,n)=>n===i?h.setAttribute('aria-sort',d>0?'ascending':'descending'):h.removeAttribute('aria-sort'));
 const p=t.parentNode.querySelector('[data-sp]');if(p)p.value=i+','+d}
document.addEventListener('change',e=>{const x=e.target;if(x.matches('[data-uk]'))skill(x.closest('.uppost'));
 if(x.matches('[data-sp]')){const[i,d]=x.value.split(',').map(Number);sort(x.closest('.uptw').querySelector('table'),i,d);x.value=i+','+d}});
document.addEventListener('input',e=>{if(e.target.matches('[data-uq]'))skill(e.target.closest('.uppost'))});
document.addEventListener('click',e=>{const b=e.target.closest('[data-ut],[data-ua],[data-us],[data-so],[data-uf],[data-ux]');if(!b)return;const x=b.dataset,P=b.closest('.uppost');
 if('us'in x){P.querySelectorAll('[data-us]').forEach(o=>o.setAttribute('aria-pressed',o===b));skill(P);return}
 if('so'in x){const h=b.parentNode,i=+x.so,c=h.getAttribute('aria-sort');sort(b.closest('table'),i,c?(c==='descending'?1:-1):h.classList.contains('nu')?-1:1);return}
 if('uf'in x){const l=[...P.querySelectorAll('details.rc')],o=l.some(d=>d.open);l.forEach(d=>d.open=!o);b.textContent=o?'กางสูตรทั้งหมด':'พับสูตรทั้งหมด';return}
 if('ux'in x){P.querySelectorAll('[data-uk]').forEach(o=>o.checked=false);P.querySelector('[data-uq]').value='';P.querySelectorAll('[data-us]').forEach(o=>o.setAttribute('aria-pressed',o.dataset.us===''));skill(P);return}
 if('ut'in x){tp=x.ut;topic();return}const D=S.edit||{},a=x.ua;
 if(a==='close'){b.closest('dialog').close();return}
 if(a==='post'){const f=$('upForm'),p=(D.posts||{})[x.id]||{};f.reset();f.post.value=x.id||'';['topic','title','sum','todo','notes','tables'].forEach(k=>{if(p[k]!=null)f[k].value=p[k]});
  $('upFormT').textContent=x.id?'แก้เรื่องนี้':'เพิ่มเรื่องใหม่';f.querySelector('.err').textContent='';$('upDlg').showModal();return}
 if(a==='patch'){const f=$('upPForm');f.reset();f.patch.value=x.id||'';if(x.id){f.title.value=D.title;f.date.value=D.date}
  $('upPT').textContent=x.id?'แก้ชื่อแพตช์':'แพตช์ใหม่';f.querySelector('.err').textContent='';$('upPDlg').showModal();return}
 if(x.ask&&!confirm(x.ask))return;send({action:a,patch:S.patch,post:x.id,on:x.on==='1'})});
[['upForm','post'],['upPForm','patch']].forEach(([i,a])=>{const f=$(i);if(f)f.onsubmit=e=>{e.preventDefault();const d=Object.fromEntries(new FormData(f));
 if(a==='post')d.patch=S.patch;send({...d,action:a},f.querySelector('.err'))}});topic();const tb=document.querySelector('.topbar');if(tb)document.documentElement.style.setProperty('--uptop',tb.offsetHeight+'px')})();
"""


def cell(c: str) -> tuple:
    """(HTML ของช่อง, เป็นข้อความไหม)"""
    plain = c.replace(",", "").replace("%", "").strip()
    try:
        v = float(plain)
        return f"<span class='upzero'>{html.escape(c)}</span>" if v == 0 else html.escape(c), False
    except ValueError:
        return html.escape(c) or "<span class='upzero'>-</span>", bool(c)


def item(x: str) -> str:
    """'ชื่อ x8' / 'ชื่อ 10 ครั้ง' → ไอคอนในเกม + ชื่อ + จำนวน"""
    m = re.match(r"(.*?)(?:\s*[x×]\s*(\d+)|\s+(\d+)\s*ครั้ง)?$", x)
    n = web_weapons.MATS.get(m[1])
    pic = "" if n is None else f"<i style='--p:-{n % 32 * 24}px -{n // 32 * 24}px'></i>"
    q = f" <b>×{m[2]}</b>" if m[2] else f" <b>{m[3]} ครั้ง</b>" if m[3] else ""
    return f"{pic}<span>{html.escape(m[1])}{q}</span>"


def recipe(c: str) -> str:
    """คอลัมน์ "สูตร" ไปอยู่ใต้ชื่อ: 'ของ x8, ของ x4 / เครื่องมือ: ค้อน / สกิล: เชื่อมโลหะ 7 / หาได้ที่: ร้าน' · ไม่มีของ = คราฟต์ไม่ได้"""
    mats, more = [], ""
    for part in filter(None, (x.strip() for x in c.split(" / "))):
        key, _, val = part.partition(": ")
        if not val:
            mats += [x.strip() for x in part.split(",") if x.strip()]
            continue
        vals = [x.strip() for x in val.split(",") if x.strip()]
        body = ("".join(f"<span class='it'>{item(x)}</span>" for x in vals) if key == "เครื่องมือ" else
                " · ".join(re.sub(r" ([\d-]+)(?= |$)", r" <b>\1</b>", html.escape(x)) if key == "สกิล" else html.escape(x) for x in vals))
        more += f"<p class='rm'><em>{html.escape(key)}</em><span>{body}</span></p>"
    if not mats:
        return f"<div class='rc no'><p class='rno'>คราฟต์ไม่ได้</p>{more}</div>"
    return ("<details class='rc' open><summary>สูตร</summary><ul class='mats'>"
            + "".join(f"<li>{item(x)}</li>" for x in mats) + f"</ul>{more}</details>")


def stat(c: str) -> tuple:
    """ช่องค่าพลัง: ตัวเลขใหญ่"""
    out, is_text = cell(c)
    return (out, True) if is_text or not c else (f"<b class='st'>{out}</b>", False)


def chips(c: str) -> tuple:
    """คอลัมน์ "ซ่อมด้วย": 'เทป, กาว' → ป้ายเล็กๆ"""
    if not c or c.startswith("ซ่อมไม่ได้"):
        return f"<span class='upzero'>{html.escape(c) or '-'}</span>", True
    return "<span class='chips'>" + "".join(f"<span>{html.escape(x.strip())}</span>" for x in c.split(",")) + "</span>", True


def table(t: dict, tier: bool = False) -> str:
    e = html.escape
    k = t["head"].index("สูตร") if "สูตร" in t["head"][1:] else 0
    cut = lambda r: [x for i, x in enumerate(r) if i != k or not k]
    head, src = cut(t["head"]), [cut(r) for r in t["rows"]]
    grid = [[cell(r[0])] + [chips(c) if h == "ซ่อมด้วย" else stat(c) for h, c in zip(head[1:], r[1:])] for r in src]
    tx = [any(r[i][1] for r in grid) for i in range(len(head))]
    names, sk = web_weapons.names() if head[0] == "อาวุธ" else {}, [""] * len(grid)
    for j, r in enumerate(grid):  # คอลัมน์แรก: รูป + ชื่อ + เทียร์ แล้วแถบสูตรข้างใต้
        name, badge, pic = src[j][0], "", ""
        if names:  # ชื่อเต็มก่อน แล้วลองตัดวงเล็บ
            d = names.get(name.lower()) or names.get(name.lower().split(" (")[0]) or {}
            n, sk[j] = d.get("i", -1), (f" data-sk='{d['y']}'{' data-craft' if d['s'] != 'drop' else ''}"
                                        f"{' data-fix' if d['r'] else ''}") if d else " data-sk='?'"
            if d:
                badge = f"<em class='tier t{d['t']}' title='เทียร์ {d['t']}'>{d['t']}</em>"
                if tier:
                    badge = f"<a class='upgo' href='/updates?v=tier&amp;w={quote(d['n'])}' title='ดูในหน้า Tier'>{badge}</a>"
        else:
            n = web_weapons.MATS.get(name, -1)
            if "ใส่ที่" in head:
                sk[j] = f" data-sk='{e(src[j][head.index('ใส่ที่')])}'"
        sk[j] += f" data-n='{e(name)}'"
        if n >= 0:
            pic = f"<span class='upwi{'' if names else ' g'}'><i aria-hidden='true' style='background-position:-{n % 32 * 32}px -{n // 32 * 32}px'></i></span>"
        r[0] = (f"<div class='upw'>{pic}<span>{r[0][0]}</span>{badge}</div>" + (recipe(t["rows"][j][k]) if k else ""), True)
    cls = [f" class='{'tx' if x else 'nu'}' data-h='{e(h)}'" for h, x in zip(head, tx)]
    num = lambda c: float(c.replace(",", "")) if re.fullmatch(r"[\d,]+(\.\d+)?", c) else 0
    now = -1  # คอลัมน์ที่ข้อมูลเรียงมากไปน้อยอยู่แล้ว = ลูกศรติดไว้ให้
    for i in range(1, len(head)):
        v = [num(x[i]) for x in src]
        if len(v) > 2 and not tx[i] and v[0] > v[-1]:
            if now < 0 and v == sorted(v, reverse=True):
                now = i
        if not tx[i] and len(v) > 2 and max(v) > min(v):  # ตัวที่มากสุดของคอลัมน์ เน้นสีให้
            for j, x in enumerate(v):
                if x == max(v):
                    grid[j][i] = (grid[j][i][0].replace("class='st'", "class='st best' title='มากสุดในตารางนี้'"), False)
    can = len(grid) > 2
    hd = "".join(f"<th scope='col'{cls[i] if i else ''}{' aria-sort=descending' if i == now else ''}>"
                 + (f"<button type='button' data-so='{i}'>{e(h)}<i aria-hidden='true'></i></button>" if can else e(h)) + "</th>"
                 for i, h in enumerate(head))
    pick = ""
    if can and k:  # มือถือไม่มีหัวตาราง ใช้ช่องเลือกแทน
        pick = ("<label class='upsort'>เรียงตาม<select data-sp>" + "".join(
            f"<option value='{i},{d}'{' selected' if i == now and d < 0 else ''}>{e(h)} {w}</option>" for i, h in enumerate(head)
            for d, w in (((1, "ก-ฮ / A-Z"),) if tx[i] else ((-1, "มากไปน้อย"), (1, "น้อยไปมาก")))) + "</select></label>")
    rows = "".join(f"<tr{sk[j]}>" + "".join(f"<th scope='row'>{c[0]}</th>" if i == 0 else f"<td{cls[i]}>{c[0]}</td>"
                                            for i, c in enumerate(r)) + "</tr>" for j, r in enumerate(grid))
    cap = f"<caption>{e(t['title'])}</caption>" if t["title"] else ""
    return f"<div class='uptw{' rtab' if k else ''}' tabindex='0'>{pick}<table>{cap}<thead><tr>{hd}</tr></thead><tbody>{rows}</tbody></table></div>"


def blog(notes: list) -> str:
    """รายละเอียดของเรื่อง: '# หัวข้อย่อย' · '- ข้อ' · บรรทัดธรรมดา = ย่อหน้า"""
    out, items = "", []
    for n in notes + [""]:
        if n.startswith("- "):
            items.append(f"<li>{html.escape(n[2:])}</li>")
            continue
        if items:
            out, items = out + "<ul>" + "".join(items) + "</ul>", []
        if n.startswith("#"):
            out += f"<h4>{html.escape(n.lstrip('# '))}</h4>"
        elif n:
            out += f"<p class='txt'>{html.escape(n)}</p>"
    return out


def post(p: dict, editor: bool, tier: bool, date: str = "") -> str:
    e = html.escape
    k = p["topic"]
    ed = (f"<span class='uped'><button type='button' class='upb' data-ua='post' data-id='{e(p['id'])}'>{px('edit', 16)}แก้</button>"
          f"<button type='button' class='upb bad' data-ua='post_delete' data-id='{e(p['id'])}' "
          f"data-ask='ลบเรื่องนี้ออกจากแพตช์ กู้คืนไม่ได้'>ลบ</button></span>") if editor else ""
    if k == "news":  # ประกาศแผ่นเดียว: รูปปก + ข้อความ
        img = f"<img src='/a/{e(p['cover'])}' alt='' width='1600' height='700'>" if p.get("cover") else ""
        return (f"<article class='uppost upblog' data-up='{k}'>{img}<div>{ed}<p class='meta'><b>{NAME[k]}</b>{e(date)}</p><h3>{e(p['title'])}</h3>"
                + (f"<p class='lead'>{e(p['sum'])}</p>" if p["sum"] else "")
                + blog(p["notes"]) + "".join(table(t) for t in p["tables"])
                + (f"<p class='uptodo'>สิ่งที่ต้องทำ: {e(p['todo'])}</p>" if p["todo"] else "") + "</div></article>")
    out = (f"<article class='uppost' data-up='{k}'><header class='uph'><span class='upic u-{k}'>{px(ICON[k], 24)}</span>"
           f"<div><h3>{e(p['title'])}</h3><p>{NAME[k]}{' · ' + e(p['sum']) if p['sum'] else ''}</p></div>{ed}</header>")
    if p["todo"]:
        out += f"<p class='uptodo'>สิ่งที่ต้องทำ: {e(p['todo'])}</p>"
    if p["notes"]:
        out += f"<div class='upnotes'>{blog(p['notes'])}</div>"
    tables = "".join(table(t, tier) for t in p["tables"])
    total = sum(len(t["rows"]) for t in p["tables"])
    if total >= 8:  # แถบเครื่องมือ: ค้นหา · กรอง · พับสูตร · นับจำนวน
        have = [(s, n) for s, n in web_weapons.load()["types"] if f" data-sk='{s}'" in tables]
        label = "ดูตามสกิล"
        if not have:
            label = "ดูตามที่ใส่"
            have = [(s, s) for s in dict.fromkeys(re.findall(r" data-sk='([^']+)'", tables))]
        out += "<div class='uptool'><div class='upbar'>"
        out += f"<span class='upfind'>{px('search', 18)}<input type='search' data-uq placeholder='ค้นหาชื่อ หรือของที่ใช้' aria-label='ค้นหาในตาราง'></span>"
        if "data-craft" in tables:
            out += ("<label class='wptk'><input type='checkbox' data-uk='craft'>คราฟต์ได้</label>"
                    "<label class='wptk'><input type='checkbox' data-uk='fix'>ซ่อมได้</label>")
        if "<details" in tables:
            out += "<button type='button' data-uf>พับสูตรทั้งหมด</button>"
        out += f"<span class='upcnt' aria-live='polite'>{total} ชิ้น</span></div>"
        if len(have) > 1:
            out += (f"<div class='upbar' role='group' aria-label='{label}'><span class='upl'>{label}</span>"
                    "<button type='button' data-us='' aria-pressed='true'>ทั้งหมด</button>"
                    + "".join(f"<button type='button' data-us='{html.escape(s)}' aria-pressed='false'>{n}</button>" for s, n in have) + "</div>")
        out += "</div><p class='upnone upnohit' hidden>ไม่เจอชิ้นที่ตรงกับที่เลือก <button type='button' class='upb' data-ux>ล้างตัวกรอง</button></p>"
    out += tables
    if any(t["head"][0] in ("อาวุธ", "เสื้อผ้า", "กระเป๋า") for t in p["tables"]):
        out += f"<p class='upcredit'>{web_weapons.CREDIT}</p>"
    if k == "weapon" and tier:
        out += "<a class='upb main' href='/updates?v=tier' style='text-decoration:none'>เปิดดู Tier อาวุธ</a>"
    return out + "</article>"


def _dialogs() -> str:
    opts = "".join(f"<option value='{k}'>{n}</option>" for k, n, _ in updates.TOPICS)
    acts = ("<div class='acts'><p class='err' role='alert'></p><button type='button' class='upb' data-ua='close'>ยกเลิก</button>"
            "<button class='upb main'>บันทึก</button></div>")
    return (
        "<dialog id='upDlg' class='updlg' aria-labelledby='upFormT'><form id='upForm'><h2 id='upFormT'>เพิ่มเรื่องใหม่</h2>"
        "<input type='hidden' name='post'><div class='two'>"
        f"<label>หมวด<select name='topic'>{opts}</select></label><label>หัวข้อ<input name='title' required maxlength='80'></label></div>"
        "<label>สรุปบรรทัดเดียว<input name='sum' maxlength='160'></label>"
        "<label>ผู้เล่นต้องทำอะไรไหม <small>เว้นว่างถ้าไม่ต้อง</small><input name='todo' maxlength='160'></label>"
        "<label>รายละเอียด <small>ขึ้นต้นบรรทัดด้วย # เป็นหัวข้อย่อย ขึ้นต้นด้วย - เป็นข้อ เว้นว่างได้</small><textarea name='notes' rows='3'></textarea></label>"
        "<label>ตารางตัวเลข <small>บรรทัดแรก # ชื่อตาราง ต่อด้วยหัวคอลัมน์ แล้วแถวข้อมูล คั่นช่องด้วย | · คอลัมน์ชื่อ สูตร จะไปอยู่ใต้ชื่อ พิมพ์แบบ ตะปู x4, เชือก x1 / เครื่องมือ: ค้อน / สกิล: ช่างไม้ 3 แล้วไอคอนขึ้นเอง · คราฟต์ไม่ได้ให้ใส่แค่ หาได้ที่: ร้านปืน</small>"
        "<textarea name='tables' rows='9' placeholder='# อาวุธที่คราฟต์ได้&#10;อาวุธ | สูตร | แรงต่อครั้ง&#10;Viking Axe | แท่งหล่อเหล็กกล้า x8 / เครื่องมือ: ค้อน / สกิล: ดูแลรักษา 6 | 58.5'></textarea></label>"
        f"{acts}</form></dialog>"
        "<dialog id='upPDlg' class='updlg' aria-labelledby='upPT' style='width:min(480px,96vw)'><form id='upPForm'><h2 id='upPT'>แพตช์ใหม่</h2>"
        "<input type='hidden' name='patch'><label>ชื่อแพตช์<input name='title' required maxlength='80'></label>"
        "<label>วันที่ <small>พิมพ์อะไรก็ได้ เช่น 5 ม.ค. 2027</small><input name='date' maxlength='40'></label>" + acts + "</form></dialog>")


def render_updates(data: dict, meta: dict, user: dict = None, csrf: str = "", login: bool = False, notice: str = "",
                   nonce: str = "", editor: bool = False, pick: str = "", view: str = "") -> str:
    e = html.escape
    meta = dict(meta, site=meta.get("site") or web_site.load(""))
    v = updates.visible(data, editor)
    ps, tier = v["patches"], v["tier"]
    show_tier = view == "tier" and tier
    cur = next((p for p in ps if p["id"] == pick), ps[0] if ps else None)
    state = {"csrf": csrf, "rev": updates.rev(data) if editor else "", "patch": cur["id"] if cur else ""}
    tabs = ""
    if tier:
        tabs = ("<nav class='uptabs' aria-label='ในหน้า Patch Update'>"
                f"<a href='/updates'{'' if show_tier else ' aria-current=page'}>{px('notification', 20)}อัปเดตล่าสุด</a>"
                f"<a href='/updates?v=tier'{' aria-current=page' if show_tier else ''}>{px('sword', 20)}Tier อาวุธ</a></nav>")
    js, css, dlg = UJS, web_weapons.TICK + UCSS, ""
    if show_tier:
        state["weapons"] = dict(web_weapons.load(), mats=web_weapons.MATS)
        bar = ""
        if editor:
            on = bool(data.get("tier"))
            bar = (f"<div class='upbar'><span class='upstate{' on' if on else ''}'>{'ผู้เล่นเห็นแล้ว' if on else 'เห็นแค่แอดมิน'}</span>"
                   f"<button type='button' data-ua='tier' data-on='{0 if on else 1}'>{'ซ่อนจากผู้เล่น' if on else 'เปิดให้ผู้เล่นเห็น'}</button></div>")
        main = tabs + win("Tier อาวุธประชิด", bar + web_weapons.body())
        js, css = web_weapons.WJS + UJS, web_weapons.WCSS + UCSS
    else:
        body = ""
        if editor:
            body += (f"<div class='upbar'><button type='button' data-ua='patch'>{px('plus', 16)}แพตช์ใหม่</button>")
            if cur:
                body += (f"<button type='button' data-ua='post'>{px('plus', 16)}เพิ่มเรื่อง</button>"
                         f"<button type='button' data-ua='patch' data-id='{e(cur['id'])}'>{px('edit', 16)}แก้ชื่อและวันที่</button>"
                         f"<button type='button' data-ua='live' data-on='{0 if cur.get('live') else 1}'>"
                         f"{'ซ่อนจากผู้เล่น' if cur.get('live') else 'เปิดให้ผู้เล่นเห็น'}</button>"
                         "<button type='button' class='upb bad' data-ua='patch_delete' data-ask='ลบแพตช์นี้ทั้งอัน กู้คืนไม่ได้'>ลบแพตช์</button>")
                state["edit"] = {"title": cur["title"], "date": cur["date"], "posts": {
                    p["id"]: dict(p, notes="\n".join(p["notes"]), tables=updates.tables_text(p["tables"])) for p in cur["posts"]}}
            body += "</div>"
            dlg = _dialogs()
        if cur:
            st = "" if not editor else (f"<span class='upstate{' on' if cur.get('live') else ''}'>"
                                        f"{'ผู้เล่นเห็นแล้ว' if cur.get('live') else 'ร่าง เห็นแค่แอดมิน'}</span>")
            sel = ""
            if len(ps) > 1:
                sel = ("<div class='upbar' style='margin:0'><select id='upPick' aria-label='เลือกแพตช์'>" + "".join(
                    f"<option value='{e(p['id'])}'{' selected' if p is cur else ''}>{e(p['title'])}</option>" for p in ps) + "</select></div>")
            body += f"<div class='uphead'><div><h2>{e(cur['title'])}{st}</h2><p>{e(cur['date'])}</p></div>{sel}</div>"
            have = [t for t in updates.TOPICS if any(p["topic"] == t[0] for p in cur["posts"])]
            if len(have) > 1:
                body += ("<div class='upbar' role='group' aria-label='เลือกเรื่อง'><button type='button' data-ut=''>ทุกเรื่อง</button>"
                         + "".join(f"<button type='button' data-ut='{k}'>{px(i, 16)}{n}</button>" for k, n, i in have) + "</div>")
            body += (f"<div class='uplist'>{''.join(post(p, editor, tier, cur['date']) for p in cur['posts'])}</div>"
                     f"<p class='upnone' id='upNone' hidden>แพตช์นี้ยังไม่มีเรื่องในหมวดนี้</p>")
        else:
            body += "<p class='upnone'>ยังไม่มีแพตช์ รอติดตามได้ที่หน้านี้</p>"
        main = tabs + win("Patch Update", body)
    page = shell(active="updates", title="Patch Update · " + (meta.get("title") or "Cookie Cheetah"), user=user, meta=meta,
                 login=login, editor=editor, main=main, rail="", cats=[], state=state, page_js=js, nonce=nonce,
                 notice_html=notices(meta, notice), dialogs=dlg, extra_css=css)
    return (page.replace("id='th-light' checked>", "id='th-light'>").replace("id='th-dark'>", "id='th-dark' checked>", 1)
            .replace("'cc-theme'", "'cc-theme-updates'"))

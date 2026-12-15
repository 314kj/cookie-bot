"""ธีมเว็บร้าน Cookie Cheetah — พื้นดำเลื่อมชมพู · หน้าต่างแบบ Win95 · ปุ่มเม็ดยาไล่สี · ฟอนต์พิกเซล (VT323)

สีทั้งหมดเป็นตัวแปร (--teal = สีหลัก ค่าเริ่มต้นชมพูมิกุ, --glit = สีเลื่อม) — สีธีมที่แก้บนเว็บมาทับใน :root ทีหลัง
"""

# เลื่อม: ฝุ่นละเอียด (A, ไทล์ 240px) + ดาวประกาย (B, ไทล์ 380px กระพริบ) — SVG สีขาวใช้เป็น mask, สีจริง = --glit
GLIT_A = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Ccircle cx='108.8' cy='134.1' r='1.2' fill-opacity='0.75'/%3E%3Ccircle cx='121.9' cy='140.6' r='0.8' fill-opacity='1'/%3E%3Ccircle cx='114.3' cy='146.9' r='0.8' fill-opacity='0.25'/%3E%3Ccircle cx='107.4' cy='35.5' r='1.5' fill-opacity='0.25'/%3E%3Ccircle cx='142.5' cy='95.5' r='1.2' fill-opacity='1'/%3E%3Ccircle cx='155.4' cy='149.1' r='1.5' fill-opacity='0.25'/%3E%3Ccircle cx='16.1' cy='46.9' r='0.8' fill-opacity='1'/%3E%3Ccircle cx='9.1' cy='111.5' r='1.2' fill-opacity='1'/%3E%3Ccircle cx='200.8' cy='124.5' r='1' fill-opacity='0.75'/%3E%3Ccircle cx='3.1' cy='22.1' r='1' fill-opacity='0.75'/%3E%3Ccircle cx='237.4' cy='237.0' r='0.6' fill-opacity='0.55'/%3E%3Ccircle cx='76.4' cy='56.2' r='1' fill-opacity='0.25'/%3E%3Ccircle cx='18.6' cy='182.8' r='1.2' fill-opacity='0.25'/%3E%3Ccircle cx='201.8' cy='93.2' r='0.6' fill-opacity='0.25'/%3E%3Ccircle cx='52.4' cy='220.8' r='0.6' fill-opacity='0.75'/%3E%3Ccircle cx='90.6' cy='169.3' r='1.2' fill-opacity='0.25'/%3E%3Ccircle cx='135.6' cy='48.8' r='1' fill-opacity='0.55'/%3E%3Ccircle cx='22.6' cy='80.5' r='1.2' fill-opacity='0.25'/%3E%3Ccircle cx='33.8' cy='168.9' r='0.6' fill-opacity='0.25'/%3E%3Ccircle cx='111.7' cy='116.9' r='1.5' fill-opacity='0.4'/%3E%3Ccircle cx='107.6' cy='47.0' r='0.8' fill-opacity='0.75'/%3E%3Ccircle cx='153.9' cy='29.5' r='1.2' fill-opacity='0.4'/%3E%3Ccircle cx='2.1' cy='206.0' r='1.5' fill-opacity='0.55'/%3E%3Ccircle cx='237.5' cy='6.6' r='0.8' fill-opacity='0.75'/%3E%3Ccircle cx='237.0' cy='144.1' r='1.5' fill-opacity='0.25'/%3E%3Ccircle cx='11.9' cy='36.5' r='1.2' fill-opacity='0.55'/%3E%3Ccircle cx='4.3' cy='146.0' r='1' fill-opacity='0.75'/%3E%3Ccircle cx='19.3' cy='23.3' r='1.5' fill-opacity='0.4'/%3E%3Ccircle cx='5.7' cy='89.0' r='1.5' fill-opacity='0.75'/%3E%3Ccircle cx='32.0' cy='140.6' r='1.5' fill-opacity='0.4'/%3E%3Ccircle cx='206.5' cy='45.1' r='0.8' fill-opacity='0.55'/%3E%3Ccircle cx='216.4' cy='195.0' r='0.8' fill-opacity='0.4'/%3E%3Ccircle cx='39.4' cy='150.4' r='1.5' fill-opacity='0.4'/%3E%3Ccircle cx='164.1' cy='93.6' r='1.2' fill-opacity='1'/%3E%3Ccircle cx='20.5' cy='13.2' r='0.6' fill-opacity='0.25'/%3E%3Ccircle cx='122.9' cy='62.2' r='1.2' fill-opacity='0.55'/%3E%3Ccircle cx='101.3' cy='215.5' r='1.2' fill-opacity='0.55'/%3E%3Ccircle cx='124.7' cy='221.3' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='55.9' cy='134.0' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='19.5' cy='52.1' r='0.8' fill-opacity='0.25'/%3E%3Ccircle cx='18.3' cy='99.1' r='0.8' fill-opacity='0.25'/%3E%3Ccircle cx='13.0' cy='68.5' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='231.6' cy='23.8' r='0.8' fill-opacity='0.75'/%3E%3Ccircle cx='233.4' cy='157.0' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='225.5' cy='141.2' r='0.6' fill-opacity='0.75'/%3E%3Ccircle cx='216.8' cy='167.4' r='0.6' fill-opacity='0.25'/%3E%3Ccircle cx='143.2' cy='19.7' r='0.6' fill-opacity='0.55'/%3E%3Ccircle cx='77.3' cy='237.8' r='0.6' fill-opacity='0.75'/%3E%3Ccircle cx='130.9' cy='175.9' r='0.8' fill-opacity='0.55'/%3E%3Ccircle cx='85.0' cy='163.7' r='0.6' fill-opacity='0.75'/%3E%3Ccircle cx='224.8' cy='9.1' r='1.2' fill-opacity='1'/%3E%3Ccircle cx='5.4' cy='158.3' r='1.2' fill-opacity='1'/%3E%3Ccircle cx='4.9' cy='19.1' r='0.6' fill-opacity='0.25'/%3E%3Ccircle cx='236.4' cy='209.6' r='1' fill-opacity='0.75'/%3E%3Ccircle cx='222.5' cy='165.8' r='1.2' fill-opacity='0.75'/%3E%3Ccircle cx='111.2' cy='129.7' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='9.0' cy='143.9' r='1.2' fill-opacity='0.25'/%3E%3Ccircle cx='56.3' cy='166.8' r='1.2' fill-opacity='1'/%3E%3Ccircle cx='157.8' cy='116.8' r='0.6' fill-opacity='0.55'/%3E%3Ccircle cx='73.0' cy='162.0' r='0.8' fill-opacity='1'/%3E%3Ccircle cx='42.0' cy='215.8' r='1.2' fill-opacity='0.75'/%3E%3Ccircle cx='212.4' cy='79.2' r='1' fill-opacity='0.4'/%3E%3Ccircle cx='151.7' cy='191.7' r='0.8' fill-opacity='0.4'/%3E%3Ccircle cx='92.7' cy='139.6' r='1' fill-opacity='0.4'/%3E%3Ccircle cx='34.1' cy='119.2' r='0.6' fill-opacity='0.25'/%3E%3Ccircle cx='226.2' cy='67.3' r='0.8' fill-opacity='0.25'/%3E%3Ccircle cx='108.4' cy='66.9' r='0.8' fill-opacity='0.75'/%3E%3Ccircle cx='92.3' cy='124.7' r='1' fill-opacity='1'/%3E%3Ccircle cx='108.8' cy='19.6' r='0.6' fill-opacity='0.55'/%3E%3Ccircle cx='208.0' cy='11.8' r='1' fill-opacity='1'/%3E%3Ccircle cx='85.6' cy='155.2' r='1.5' fill-opacity='0.25'/%3E%3Ccircle cx='153.3' cy='97.6' r='0.8' fill-opacity='0.25'/%3E%3Ccircle cx='183.5' cy='64.9' r='0.8' fill-opacity='0.25'/%3E%3Ccircle cx='234.2' cy='29.2' r='0.6' fill-opacity='1'/%3E%3Ccircle cx='156.6' cy='192.5' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='49.0' cy='114.1' r='0.8' fill-opacity='0.25'/%3E%3Ccircle cx='180.2' cy='128.2' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='55.4' cy='185.7' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='120.1' cy='237.2' r='0.8' fill-opacity='0.75'/%3E%3Ccircle cx='202.3' cy='167.2' r='0.8' fill-opacity='0.25'/%3E%3Ccircle cx='98.9' cy='212.7' r='1.2' fill-opacity='0.4'/%3E%3Ccircle cx='108.3' cy='48.5' r='0.6' fill-opacity='0.75'/%3E%3Ccircle cx='131.8' cy='156.0' r='1.5' fill-opacity='0.55'/%3E%3Ccircle cx='111.4' cy='155.7' r='0.8' fill-opacity='0.25'/%3E%3Ccircle cx='172.4' cy='195.1' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='59.2' cy='94.1' r='0.6' fill-opacity='0.55'/%3E%3Ccircle cx='128.7' cy='188.6' r='1' fill-opacity='0.55'/%3E%3Ccircle cx='216.8' cy='204.0' r='1' fill-opacity='1'/%3E%3Ccircle cx='21.5' cy='106.1' r='1.5' fill-opacity='0.75'/%3E%3Ccircle cx='183.3' cy='117.0' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='193.0' cy='17.1' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='127.8' cy='164.0' r='0.8' fill-opacity='0.75'/%3E%3Ccircle cx='37.1' cy='123.9' r='1.5' fill-opacity='0.75'/%3E%3Ccircle cx='225.2' cy='118.2' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='105.7' cy='133.9' r='1.5' fill-opacity='0.4'/%3E%3Ccircle cx='125.4' cy='201.1' r='1.5' fill-opacity='0.55'/%3E%3Ccircle cx='75.6' cy='92.0' r='1.5' fill-opacity='0.4'/%3E%3Ccircle cx='73.9' cy='35.3' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='66.4' cy='119.4' r='1.2' fill-opacity='1'/%3E%3Ccircle cx='29.0' cy='3.2' r='1.2' fill-opacity='0.25'/%3E%3Ccircle cx='129.0' cy='12.4' r='1.2' fill-opacity='1'/%3E%3Ccircle cx='191.1' cy='134.8' r='1.2' fill-opacity='0.25'/%3E%3Ccircle cx='165.1' cy='17.6' r='1.5' fill-opacity='0.75'/%3E%3Ccircle cx='99.7' cy='227.8' r='1.2' fill-opacity='0.55'/%3E%3Ccircle cx='60.1' cy='118.4' r='1' fill-opacity='0.75'/%3E%3Ccircle cx='214.6' cy='222.8' r='1.2' fill-opacity='1'/%3E%3Ccircle cx='76.9' cy='47.2' r='1.5' fill-opacity='0.25'/%3E%3Ccircle cx='220.4' cy='32.6' r='0.6' fill-opacity='0.25'/%3E%3Ccircle cx='47.8' cy='55.6' r='1' fill-opacity='0.55'/%3E%3Ccircle cx='172.8' cy='59.7' r='1.2' fill-opacity='0.25'/%3E%3Ccircle cx='119.9' cy='139.4' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='61.1' cy='48.7' r='1.5' fill-opacity='0.75'/%3E%3Ccircle cx='7.5' cy='151.4' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='39.7' cy='50.2' r='1.5' fill-opacity='0.4'/%3E%3Ccircle cx='127.0' cy='202.9' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='204.2' cy='56.9' r='1' fill-opacity='0.4'/%3E%3Ccircle cx='76.5' cy='76.3' r='0.8' fill-opacity='0.4'/%3E%3Ccircle cx='185.7' cy='47.9' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='211.8' cy='33.3' r='0.6' fill-opacity='0.55'/%3E%3Ccircle cx='93.5' cy='104.6' r='1.2' fill-opacity='1'/%3E%3Ccircle cx='188.4' cy='31.7' r='1.2' fill-opacity='0.25'/%3E%3Ccircle cx='24.7' cy='136.5' r='1' fill-opacity='0.55'/%3E%3Ccircle cx='29.2' cy='121.3' r='1' fill-opacity='1'/%3E%3Ccircle cx='237.7' cy='198.6' r='0.6' fill-opacity='0.75'/%3E%3Ccircle cx='27.1' cy='10.8' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='123.5' cy='136.2' r='0.8' fill-opacity='0.4'/%3E%3Ccircle cx='45.6' cy='50.1' r='0.8' fill-opacity='0.55'/%3E%3Ccircle cx='220.7' cy='24.5' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='226.6' cy='111.0' r='0.6' fill-opacity='0.55'/%3E%3Ccircle cx='94.2' cy='102.6' r='1' fill-opacity='0.75'/%3E%3Ccircle cx='51.6' cy='90.1' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='44.8' cy='109.1' r='1' fill-opacity='0.75'/%3E%3Ccircle cx='219.6' cy='144.7' r='0.6' fill-opacity='1'/%3E%3Ccircle cx='189.0' cy='78.4' r='0.6' fill-opacity='0.75'/%3E%3Ccircle cx='136.4' cy='47.1' r='1.5' fill-opacity='0.55'/%3E%3Ccircle cx='191.9' cy='63.0' r='0.6' fill-opacity='0.4'/%3E%3Ccircle cx='194.3' cy='97.7' r='1' fill-opacity='1'/%3E%3Ccircle cx='166.0' cy='183.1' r='0.8' fill-opacity='0.75'/%3E%3Ccircle cx='50.8' cy='45.6' r='1' fill-opacity='0.55'/%3E%3Ccircle cx='112.6' cy='4.5' r='1' fill-opacity='1'/%3E%3Ccircle cx='13.7' cy='66.4' r='1' fill-opacity='0.55'/%3E%3Ccircle cx='53.0' cy='97.8' r='0.8' fill-opacity='1'/%3E%3Ccircle cx='20.1' cy='123.5' r='1.2' fill-opacity='0.4'/%3E%3Ccircle cx='167.5' cy='181.8' r='1.5' fill-opacity='0.25'/%3E%3Ccircle cx='29.1' cy='27.5' r='0.8' fill-opacity='0.55'/%3E%3Ccircle cx='106.7' cy='121.1' r='0.8' fill-opacity='0.75'/%3E%3Ccircle cx='4.5' cy='63.0' r='1' fill-opacity='0.55'/%3E%3Ccircle cx='131.8' cy='121.8' r='1.5' fill-opacity='1'/%3E%3Ccircle cx='201.7' cy='25.5' r='1.2' fill-opacity='0.25'/%3E%3Ccircle cx='131.7' cy='159.7' r='0.6' fill-opacity='0.75'/%3E%3Cpath d='M214.6 40.7L215.6 44.2L219.1 45.2L215.6 46.2L214.6 49.7L213.6 46.2L210.1 45.2L213.6 44.2Z' fill-opacity='0.7'/%3E%3Cpath d='M198.2 123.7L199.5 128.0L203.7 129.2L199.5 130.4L198.2 134.7L197.0 130.4L192.7 129.2L197.0 128.0Z' fill-opacity='0.7'/%3E%3Cpath d='M104.5 114.3L105.5 117.8L109.0 118.8L105.5 119.8L104.5 123.3L103.5 119.8L100.0 118.8L103.5 117.8Z' fill-opacity='1'/%3E%3Cpath d='M97.7 73.2L98.9 77.5L103.2 78.7L98.9 79.9L97.7 84.2L96.5 79.9L92.2 78.7L96.5 77.5Z' fill-opacity='0.85'/%3E%3Cpath d='M116.3 64.8L117.3 68.4L120.8 69.3L117.3 70.3L116.3 73.8L115.3 70.3L111.8 69.3L115.3 68.4Z' fill-opacity='1'/%3E%3Cpath d='M167.7 71.6L168.4 74.4L171.2 75.1L168.4 75.9L167.7 78.6L166.9 75.9L164.2 75.1L166.9 74.4Z' fill-opacity='0.7'/%3E%3C/svg%3E"
GLIT_B = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='380' height='380'%3E%3Ccircle cx='222.3' cy='240.0' r='2' fill-opacity='1'/%3E%3Ccircle cx='148.6' cy='339.5' r='2.4' fill-opacity='0.85'/%3E%3Ccircle cx='20.9' cy='373.8' r='2' fill-opacity='0.6'/%3E%3Ccircle cx='301.9' cy='86.1' r='2.4' fill-opacity='0.85'/%3E%3Ccircle cx='96.3' cy='286.1' r='1.6' fill-opacity='1'/%3E%3Ccircle cx='39.0' cy='306.6' r='2' fill-opacity='0.6'/%3E%3Ccircle cx='370.0' cy='309.1' r='2.4' fill-opacity='1'/%3E%3Ccircle cx='45.3' cy='236.7' r='2' fill-opacity='0.6'/%3E%3Ccircle cx='78.6' cy='21.6' r='2.4' fill-opacity='0.6'/%3E%3Ccircle cx='48.7' cy='168.5' r='2.4' fill-opacity='0.85'/%3E%3Ccircle cx='173.3' cy='100.6' r='2.4' fill-opacity='1'/%3E%3Ccircle cx='159.7' cy='294.5' r='2.4' fill-opacity='0.6'/%3E%3Ccircle cx='360.2' cy='278.1' r='1.6' fill-opacity='0.85'/%3E%3Ccircle cx='44.8' cy='337.7' r='2.4' fill-opacity='1'/%3E%3Ccircle cx='320.3' cy='105.3' r='2.4' fill-opacity='1'/%3E%3Ccircle cx='274.6' cy='264.8' r='1.6' fill-opacity='1'/%3E%3Ccircle cx='106.8' cy='92.0' r='1.6' fill-opacity='1'/%3E%3Ccircle cx='370.4' cy='346.3' r='2.4' fill-opacity='0.6'/%3E%3Ccircle cx='238.3' cy='5.6' r='2' fill-opacity='0.85'/%3E%3Ccircle cx='12.1' cy='16.3' r='1.6' fill-opacity='1'/%3E%3Ccircle cx='106.6' cy='286.2' r='2.4' fill-opacity='0.6'/%3E%3Ccircle cx='209.0' cy='239.3' r='2' fill-opacity='0.85'/%3E%3Cpath d='M182.3 75.8L184.5 83.6L192.3 85.8L184.5 88.0L182.3 95.8L180.1 88.0L172.3 85.8L180.1 83.6Z' fill-opacity='0.85'/%3E%3Cpath d='M278.1 305.9L279.5 310.6L284.1 311.9L279.5 313.2L278.1 317.9L276.8 313.2L272.1 311.9L276.8 310.6Z' fill-opacity='0.7'/%3E%3Cpath d='M171.0 297.9L172.8 304.2L179.0 305.9L172.8 307.7L171.0 313.9L169.3 307.7L163.0 305.9L169.3 304.2Z' fill-opacity='0.85'/%3E%3Cpath d='M162.8 94.9L164.5 101.1L170.8 102.9L164.5 104.7L162.8 110.9L161.0 104.7L154.8 102.9L161.0 101.1Z' fill-opacity='0.85'/%3E%3Cpath d='M65.2 301.1L67.4 308.9L75.2 311.1L67.4 313.3L65.2 321.1L63.0 313.3L55.2 311.1L63.0 308.9Z' fill-opacity='0.85'/%3E%3Cpath d='M207.5 270.6L209.3 276.8L215.5 278.6L209.3 280.4L207.5 286.6L205.7 280.4L199.5 278.6L205.7 276.8Z' fill-opacity='0.85'/%3E%3Cpath d='M245.4 206.0L248.2 216.2L258.4 219.0L248.2 221.9L245.4 232.0L242.5 221.9L232.4 219.0L242.5 216.2Z' fill-opacity='0.85'/%3E%3Cpath d='M38.3 26.9L41.1 37.0L51.3 39.9L41.1 42.7L38.3 52.9L35.4 42.7L25.3 39.9L35.4 37.0Z' fill-opacity='1'/%3E%3Cpath d='M176.9 300.5L178.2 305.1L182.9 306.5L178.2 307.8L176.9 312.5L175.5 307.8L170.9 306.5L175.5 305.1Z' fill-opacity='0.7'/%3E%3Cpath d='M121.7 331.8L123.0 336.5L127.7 337.8L123.0 339.2L121.7 343.8L120.3 339.2L115.7 337.8L120.3 336.5Z' fill-opacity='1'/%3E%3Cpath d='M119.4 261.0L121.6 268.8L129.4 271.0L121.6 273.2L119.4 281.0L117.2 273.2L109.4 271.0L117.2 268.8Z' fill-opacity='0.85'/%3E%3C/svg%3E"

CSS = """
:root{--page:#050507;--bg:#0A0A0E;--panel:#111117;--card:#17171F;--card2:#21212B;--line:#2A2A36;--line2:#3C3C4C;
--ink:#F7F1F8;--muted:#BDB2C6;--dim:#857A90;--outline:#000;--teal:#FF4FB0;--teal2:#FF7DC6;--teal-d:#9E1F64;--on-teal:#1B0011;
--pink:#39C5BB;--gold:#FFE45C;--bad:#FF5468;--chrome:#C9C9CF;--chrome-d:#6F6F7A;--glit:#FF6FBF;--paper:#F2F1F5;--paper-dot:#C8C5D0;
--wt2:#9D4DFF;--f-ui:"Chakra Petch","IBM Plex Sans Thai",sans-serif;--f-px:"VT323","Chakra Petch",monospace;--side:204px;--rail:300px}
*{box-sizing:border-box}
[hidden]{display:none!important}
.sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:-1px}
/* ช่องซ่อนที่ลอยติดจอ: กดป้ายธีม/ภาษาแล้วหน้าไม่เด้งกลับบนสุด (Pie 4 ธ.ค.) */
.vh{position:fixed;top:0;left:0;width:1px;height:1px;opacity:0;pointer-events:none}
html{color-scheme:dark;scroll-padding-top:80px}
body{margin:0;min-height:100vh;color:var(--ink);font:15px/1.6 "IBM Plex Sans Thai","Chakra Petch",system-ui,sans-serif;
background:radial-gradient(1100px 650px at 8% -8%,color-mix(in srgb,var(--glit) 26%,transparent),transparent 62%) fixed,
radial-gradient(900px 620px at 104% 106%,color-mix(in srgb,var(--glit) 18%,transparent),transparent 62%) fixed,var(--page)}
button,input,select,textarea{font:inherit;color:inherit}
a{color:var(--teal2)}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.c0{background:#2BB8AE}.c1{background:#FF4FB0}.c2{background:#F5C431}.c3{background:#8B63FF}.c4{background:#FF8A3D}
.c5{background:#F0453F}.c6{background:#39B34A}
img.ck{display:inline-block;vertical-align:middle;flex-shrink:0;filter:drop-shadow(0 1px 0 rgba(0,0,0,.6))}
svg.px{flex-shrink:0;display:inline-block;vertical-align:middle}
.k{font:20px/1 var(--f-px);color:var(--teal);letter-spacing:.04em}
/* เลื่อม */
.glit{position:fixed;inset:0;z-index:0;pointer-events:none;--ga:url("__GLIT_A__");--gb:url("__GLIT_B__")}
.glit::before,.glit::after{content:"";position:absolute;inset:0;background:var(--glit);
-webkit-mask:var(--ga) 0 0/240px 240px repeat;mask:var(--ga) 0 0/240px 240px repeat;opacity:.9}
.glit::after{-webkit-mask:var(--gb) 90px 40px/380px 380px repeat;mask:var(--gb) 90px 40px/380px 380px repeat;
animation:tw 2.8s ease-in-out infinite alternate}
@keyframes tw{from{opacity:.3}to{opacity:1}}
.dbg{position:fixed;inset:0;z-index:0;background:center/cover no-repeat;pointer-events:none}
.dcorner{position:fixed;bottom:0;z-index:4;pointer-events:none;max-height:30vh;max-width:18vw;object-fit:contain}
.dcorner.l{left:0;object-position:left bottom}.dcorner.r{right:0;object-position:right bottom}
/* หน้าต่าง Win95 */
.win{position:relative;background:var(--panel);border:3px solid var(--chrome);box-shadow:inset 3px 3px 0 #000,0 0 0 1px #000,6px 6px 0 rgba(0,0,0,.55)}
.wt{display:flex;align-items:center;gap:8px;min-height:32px;padding:3px 5px 3px 9px;background:linear-gradient(90deg,var(--teal),var(--wt2));
color:#fff;font:21px/1 var(--f-px);letter-spacing:.02em;white-space:nowrap;overflow:hidden}
.wt .tt{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis}
.wb{display:flex;gap:3px;flex-shrink:0}
.wb i{width:21px;height:19px;display:grid;place-items:center;background:var(--chrome);color:#000;font:17px/1 var(--f-px);font-style:normal;
box-shadow:inset -2px -2px 0 var(--chrome-d),inset 2px 2px 0 #fff}
.wc{padding:16px}
.wb .wx{width:24px;height:22px;display:grid;place-items:center;border:0;padding:0;background:var(--chrome);color:#000;cursor:pointer;
font:20px/1 var(--f-px);box-shadow:inset -2px -2px 0 var(--chrome-d),inset 2px 2px 0 #fff}
.wb .wx:active{box-shadow:inset 2px 2px 0 var(--chrome-d),inset -2px -2px 0 #fff}
.paper{background:var(--paper) radial-gradient(var(--paper-dot) 1.2px,transparent 1.7px) 0 0/14px 14px;color:#111}
/* กรอบหลัก */
.frame{position:relative;z-index:2;max-width:1560px;margin:0 auto;display:grid;grid-template-columns:var(--side) minmax(0,1fr)}
/* แถบซ้าย */
.side{position:sticky;top:0;align-self:start;height:100vh;overflow:auto;display:flex;flex-direction:column;gap:14px;
padding:14px 10px;background:rgba(6,6,9,.82);border-right:2px solid var(--line);scrollbar-width:thin}
.slot{position:relative}
.logo{display:flex;align-items:center;justify-content:center;gap:10px;min-height:70px;text-decoration:none;color:var(--ink);
font:700 22px/1.1 var(--f-ui);text-align:center}
.logo img{width:100%;max-width:178px;height:auto;display:block;filter:drop-shadow(0 4px 0 rgba(0,0,0,.5))}
.logo img:hover{transform:rotate(-2deg)}
.qtiles{display:flex;flex-wrap:wrap;justify-content:center;gap:18px;margin:20px 0 4px}
.qtiles>.slot{width:calc((100% - 54px)/4)}
.qtile{position:relative;display:block;text-decoration:none;color:var(--ink);transition:transform .15s}
.qtile:hover{transform:rotate(-2deg) scale(1.03)}
.qtile img{display:block;width:100%;height:auto;filter:drop-shadow(4px 4px 0 rgba(0,0,0,.55))}
.qtile.plain{border:3px solid var(--chrome);box-shadow:inset 3px 3px 0 #000,4px 4px 0 rgba(0,0,0,.55)}
.qtile.plain .im{aspect-ratio:1/1;display:grid;place-items:center;color:#2b2233}
.qtile.plain b{display:block;text-align:center;font:24px/1 var(--f-px);font-weight:400;padding:4px 4px 6px;color:var(--teal);background:var(--paper)}
.slab{font:19px/1 var(--f-px);color:var(--teal);padding:0 8px;margin:4px 0 -6px;letter-spacing:.04em}
.snav{display:grid;gap:2px}
.snav a{display:flex;align-items:center;gap:8px;padding:6px 8px;color:var(--muted);text-decoration:none;font:600 14.5px var(--f-ui);
border:2px solid transparent;min-width:0}
.snav a span{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.snav a small{font:18px/1 var(--f-px);color:var(--dim)}
.snav a:hover{color:var(--ink);background:var(--card);border-color:var(--line2)}
.snav a.on{color:var(--on-teal);background:var(--teal);border-color:#000}
.snav a.on small{color:var(--on-teal)}
.sdiv{height:2px;background:var(--line);margin:2px 4px}
.sfoot{margin-top:auto;display:grid;gap:8px}
.help{display:flex;align-items:center;gap:8px;padding:8px 10px;background:var(--card);border:2px solid var(--line2);color:var(--ink);
text-decoration:none;font:600 14px var(--f-ui)}
.help:hover{border-color:var(--teal)}
.sfoot small{color:var(--dim);font:16px/1.2 var(--f-px);padding:0 4px}
.mob-only{display:none!important}
.sedit{position:absolute;top:6px;right:6px;z-index:6;width:34px;height:34px;display:none;place-items:center;border:2px solid #000;
background:var(--gold);color:#000;cursor:pointer;box-shadow:inset -2px -2px 0 #8a7a00,inset 2px 2px 0 #fff}
body.editing .sedit{display:grid}
/* แถบบน */
.wrap{min-width:0;display:flex;flex-direction:column}
.topbar{position:sticky;top:0;z-index:15;display:flex;align-items:center;gap:10px;padding:12px 22px;background:rgba(6,6,9,.86);
border-bottom:2px solid var(--line);backdrop-filter:blur(6px)}
.qbtn{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 18px 0 8px;border-radius:999px;color:#22061a;text-decoration:none;
font:700 15px var(--f-ui);white-space:nowrap;background:linear-gradient(180deg,#FFC2EC,#FF5BB8 60%,#F2409F);box-shadow:inset 0 2px 0 rgba(255,255,255,.55)}
.qbtn.yl{color:#1c1800;background:linear-gradient(180deg,#FFFFC0,#FAF22A 60%,#EEE600)}
.qbtn.on{outline:3px solid #fff;outline-offset:2px}
.qbtn:hover{filter:brightness(1.07)}
.tsp{flex:1}
.round{width:42px;height:42px;display:inline-grid;place-items:center;border:2px solid var(--line2);flex-shrink:0;background:var(--card);
color:var(--ink);cursor:pointer;text-decoration:none;position:relative}
.round:hover{border-color:var(--teal);color:var(--teal2)}
.round[aria-pressed=true]{background:var(--gold);border-color:#000;color:#000}
.round .nb{position:absolute;top:-8px;right:-8px;min-width:22px;height:22px;padding:0 5px;background:var(--teal);color:#fff;
border:2px solid #000;font:18px/18px var(--f-px);text-align:center}
.pill{display:inline-flex;align-items:center;gap:7px;height:42px;padding:0 14px 0 8px;background:#000;border:2px solid var(--teal);
font:26px/1 var(--f-px);white-space:nowrap;box-shadow:0 0 14px color-mix(in srgb,var(--teal) 40%,transparent)}
.who{display:flex;align-items:center;gap:10px;min-width:0}
.who span{display:flex;flex-direction:column;line-height:1.15;min-width:0}
.who b{font:700 14.5px var(--f-ui);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:150px}
.who small{color:var(--teal);font:16px/1 var(--f-px)}
.avatar{width:42px;height:42px;border:2px solid var(--chrome);background:var(--card2);object-fit:cover;flex-shrink:0;image-rendering:auto}
.login{display:inline-flex;align-items:center;gap:8px;height:42px;padding:0 20px;border-radius:999px;color:#0b0f2a;text-decoration:none;
font:700 15px var(--f-ui);white-space:nowrap;background:linear-gradient(180deg,#B3BDFF,#6474F7 60%,#5566EE);box-shadow:inset 0 2px 0 rgba(255,255,255,.5)}
.login:hover{filter:brightness(1.07)}
#sideBtn{display:none}
.notice{display:flex;align-items:center;gap:10px;margin:14px 22px 0;padding:10px 14px;background:var(--card);border:2px solid var(--line2);
border-left:8px solid var(--bad);font-size:14.5px}
.notice.ann{border-left-color:var(--teal);background:color-mix(in srgb,var(--teal) 12%,var(--card))}
.notice a{color:inherit;font-weight:600}
/* เนื้อหา + แถบขวา */
.content{display:grid;grid-template-columns:minmax(0,1fr) var(--rail);gap:24px;padding:20px 22px 30px;align-items:start}
.content.norail{grid-template-columns:minmax(0,1fr)}
.main{min-width:0}
.rail{display:grid;gap:18px;position:sticky;top:84px}
.card{background:var(--panel);border:2px solid var(--line2)}
footer{text-align:center;color:var(--dim);font:17px var(--f-px);padding:0 16px 22px;position:relative;z-index:2}
/* แบนเนอร์ */
.herowin{margin-bottom:6px}.herowin .hbox{padding:0}
.hero{position:relative;aspect-ratio:2/1;overflow:hidden;background:#000}
.slide{position:absolute;inset:0;display:flex;align-items:center;opacity:0;visibility:hidden;transition:opacity .45s,visibility .45s}
.slide.on{opacity:1;visibility:visible}
.slide .bgimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 45%}
.slide .pat{position:absolute;inset:0;opacity:.2;background-image:radial-gradient(#000 2px,transparent 2.4px);background-size:22px 22px}
.slide .cover-link{position:absolute;inset:0;z-index:2}
.slide .art{position:absolute;right:3%;bottom:0;height:92%;max-width:50%;display:flex;align-items:flex-end;justify-content:flex-end;z-index:1}
.slide .art img{max-height:100%;max-width:100%;object-fit:contain;display:block;filter:drop-shadow(6px 6px 0 rgba(0,0,0,.4))}
.slide .txt{position:relative;z-index:3;max-width:56%;padding:30px 0 30px 38px;color:#fff;pointer-events:none}
.slide .txt a{pointer-events:auto}
.slide h1,.slide h2{margin:0;font:italic 700 clamp(30px,3.6vw,56px)/1.02 var(--f-ui);text-transform:uppercase;
text-shadow:3px 3px 0 #000,-1px -1px 0 #000;overflow-wrap:anywhere}
.slide p{margin:12px 0 0;font-size:16.5px;max-width:44ch;text-shadow:0 2px 0 rgba(0,0,0,.6)}
.slide .go{margin-top:20px}
.dots{position:absolute;right:16px;bottom:14px;z-index:4;display:flex;gap:6px}
.dots button{width:14px;height:14px;border:2px solid #000;background:var(--chrome);padding:0;cursor:pointer;box-shadow:inset -2px -2px 0 var(--chrome-d)}
.dots button[aria-current=true]{width:34px;background:var(--teal)}
.herowin .sedit{top:44px;right:12px}
.ccards .sedit{top:36px;right:8px}
/* หัวข้อส่วน */
.sech{display:flex;align-items:flex-end;gap:12px;margin:30px 0 14px}
.sech h2{margin:0;font:700 26px/1.1 var(--f-ui);display:flex;flex-direction:column;gap:2px}
.sech h2 .k{font-size:20px}
.sech .sp{flex:1}
.arrow{width:38px;height:36px;display:grid;place-items:center;border:0;background:var(--chrome);color:#000;cursor:pointer;
box-shadow:inset -2px -2px 0 var(--chrome-d),inset 2px 2px 0 #fff}
.arrow:active{box-shadow:inset 2px 2px 0 var(--chrome-d),inset -2px -2px 0 #fff}
.chipbtn{display:inline-flex;align-items:center;height:36px;padding:0 16px;border-radius:999px;color:#111;font:700 14px var(--f-ui);
cursor:pointer;text-decoration:none;background:linear-gradient(180deg,#F7F7FA,#BFBFC9);box-shadow:inset 0 2px 0 rgba(255,255,255,.6)}
/* การ์ดหมวดใหญ่ */
.ccards{display:grid;grid-auto-flow:column;grid-auto-columns:calc((100% - 54px)/4);gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;
scrollbar-width:none;padding:2px 8px 10px 2px}
.ccards::-webkit-scrollbar{display:none}
.ccard{display:flex;flex-direction:column;text-decoration:none;color:var(--ink);cursor:pointer;scroll-snap-align:start;transition:transform .15s}
.ccard:hover{transform:translateY(-3px) rotate(-.6deg)}
.ccard .wt{font-size:19px;min-height:28px}
.ccard .paper{position:relative;aspect-ratio:1/1;display:grid;place-items:center;overflow:hidden}
.cv-img{width:100%;height:100%;object-fit:contain;padding:7%}
.cv-stk{max-width:88%;max-height:62%;object-fit:contain;transform:rotate(-4deg);filter:drop-shadow(3px 4px 0 rgba(0,0,0,.15))}
.stk{display:inline-flex;align-items:center;gap:6px;max-width:88%;padding:6px 14px 8px;font:italic 700 24px/1 var(--f-ui);color:#fff;
border:4px solid #fff;border-radius:8px;transform:rotate(-5deg) skewX(-6deg);box-shadow:4px 5px 0 rgba(0,0,0,.18);text-align:center;
text-transform:uppercase;overflow-wrap:anywhere;text-shadow:2px 2px 0 rgba(0,0,0,.25)}
.stk svg.px{color:#fff}
.ccard .cnt{position:absolute;top:8px;left:8px;padding:0 8px;background:#000;color:var(--gold);font:18px/22px var(--f-px)}
.ccard .lbl{display:flex;align-items:center;gap:8px;padding:8px 8px 8px 12px;background:var(--panel);border-top:3px solid #000}
.ccard .lbl b{flex:1;min-width:0;font:700 16px/1.2 var(--f-ui);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ccard .lbl i{width:34px;height:30px;border-radius:999px;display:grid;place-items:center;color:#22061a;
background:linear-gradient(180deg,#FFC2EC,#FF5BB8 60%,#F2409F)}
/* มาใหม่ */
.feat{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.fcard{display:flex;gap:12px;padding:10px;background:var(--card);border:2px solid var(--line2);cursor:pointer;min-width:0;text-align:left;
color:var(--ink);box-shadow:4px 4px 0 rgba(0,0,0,.5)}
.fcard:hover{border-color:var(--teal)}
.fcard .im{width:88px;height:88px;flex-shrink:0;display:grid;place-items:center;overflow:hidden;border:2px solid #000;color:#8E8499}
.fcard .im img{width:100%;height:100%;object-fit:contain;padding:6px}
.fcard .bd{min-width:0;display:flex;flex-direction:column;gap:2px}
.fcard .k{font-size:17px}
.fcard b{font:700 16px/1.25 var(--f-ui);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fcard small{color:var(--muted);font-size:13px;display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden}
.fcard .pr{margin-top:auto;display:flex;align-items:center;gap:6px;font:28px/1 var(--f-px)}
/* ค้นหา + ตัวกรอง */
.search{display:flex;align-items:center;gap:10px;padding:0 10px 0 14px;height:50px;background:#0D0D12;border:2px solid var(--line2)}
.search:focus-within{border-color:var(--teal);box-shadow:0 0 0 3px color-mix(in srgb,var(--teal) 30%,transparent)}
.search svg{color:var(--teal);flex-shrink:0}
.search input{flex:1;min-width:0;border:0;background:none;outline:0;font-size:16px;height:100%}
.search kbd{font:18px/1 var(--f-px);color:var(--dim);border:2px solid var(--line2);padding:2px 8px}
.tools{display:flex;gap:10px;align-items:center}
.tools .search{flex:1;min-width:0}
.tools .round{width:50px;height:50px}
.filters{margin-top:12px;padding:14px 16px;display:grid;gap:12px}
.frow{display:flex;flex-wrap:wrap;align-items:center;gap:10px 12px}
.flab{color:var(--teal);font:19px/1 var(--f-px);min-width:60px}
.range{display:flex;align-items:center;gap:8px}
.range input,.sel{width:110px;height:38px;padding:0 12px;border:2px solid var(--line2);background:#0D0D12}
.sel{width:auto;min-width:190px;cursor:pointer}
.range input:focus,.sel:focus,.fld input:focus,.fld textarea:focus,.ing:focus{outline:0;border-color:var(--teal)}
.tog{display:inline-flex;align-items:center;gap:7px;height:36px;padding:0 14px 0 10px;border:2px solid var(--line2);background:#0D0D12;
color:var(--muted);cursor:pointer;font:600 14px var(--f-ui)}
.tog:hover{color:var(--ink);border-color:var(--teal)}
.tog[aria-pressed=true]{background:var(--teal);border-color:#000;color:var(--on-teal)}
.seg{display:inline-flex;flex-wrap:wrap;border:2px solid var(--line2);background:#0D0D12}
.seg button{border:0;background:none;color:var(--muted);height:32px;padding:0 13px;cursor:pointer;font:600 14px var(--f-ui)}
.seg button[aria-pressed=true]{background:var(--teal);color:var(--on-teal)}
.linkbtn{border:0;background:none;color:var(--teal2);cursor:pointer;font-size:14px;padding:4px 2px;text-decoration:underline;
text-underline-offset:3px}
.resbar{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:14px 2px 12px;color:var(--muted);
font:19px/1.2 var(--f-px);flex-wrap:wrap}
.resbar b{color:var(--teal2);font-weight:400}
.active{display:flex;flex-wrap:wrap;gap:6px}
.active button{border:2px solid var(--line2);background:var(--card);color:var(--ink);font:13px var(--f-ui);padding:2px 10px;cursor:pointer}
.active button:after{content:" ×";color:var(--teal)}
/* การ์ดของ */
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fill,minmax(200px,1fr))}
.item{position:relative;display:flex;flex-direction:column;overflow:hidden;background:var(--card);border:2px solid var(--line2);cursor:pointer;
box-shadow:4px 4px 0 rgba(0,0,0,.5);transition:transform .12s}
.item:hover{border-color:var(--teal);transform:translateY(-2px)}
.item.in{border-color:var(--teal);box-shadow:0 0 0 2px var(--teal),4px 4px 0 rgba(0,0,0,.5)}
.item.off{opacity:.5}
.pic{position:relative;aspect-ratio:4/3;display:grid;place-items:center;border-bottom:3px solid #000;color:#8E8499;
background:var(--paper) radial-gradient(var(--paper-dot) 1.2px,transparent 1.7px) 0 0/14px 14px}
.pic img{width:100%;height:100%;object-fit:contain;padding:12px}
.badge{position:absolute;top:8px;left:8px;padding:0 8px;font:19px/24px var(--f-px);background:#000;color:#fff;border:2px solid #fff}
.badge.hot{background:var(--bad)}
.badge.soon{background:var(--gold);color:#000;border-color:#000}
.badge.hide{left:auto;right:52px;background:var(--chrome);color:#000;border-color:#000}
.ebtn{position:absolute;top:8px;right:8px;width:38px;height:38px;display:none;place-items:center;border:2px solid #000;background:var(--gold);
color:#000;cursor:pointer;z-index:2;box-shadow:inset -2px -2px 0 #8a7a00,inset 2px 2px 0 #fff}
body.editing .ebtn{display:grid}
.body{padding:10px 14px 8px;display:flex;flex-direction:column;gap:5px;flex:1}
.cat{align-self:flex-start;font:18px/1 var(--f-px);color:var(--teal);letter-spacing:.03em}
.item h2{margin:0;font:700 17px/1.3 var(--f-ui)}
.desc{margin:0;color:var(--muted);font-size:13.5px;white-space:pre-line;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;
overflow:hidden}
/* ป้ายบนการ์ด (Pie 4 ธ.ค.): เม็ดกลมนุ่ม ไม่มีขอบเหลี่ยม ตัวโตขึ้นให้อ่านง่าย */
.meta{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto;padding-top:8px}
.meta span{display:inline-flex;align-items:center;gap:5px;font:600 12.5px/1.5 var(--f-ui);
background:var(--card2);padding:3px 11px 3px 9px;color:var(--ink);border:0;border-radius:999px;
box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--line2) 70%,transparent)}
.meta span.gain{background:color-mix(in srgb,var(--teal) 16%,var(--card2));color:var(--ink)}
.meta span svg.px{color:var(--teal);flex:none}
.price{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:8px 12px 12px 14px;min-height:60px}
.price b,.money{display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.price b{font:34px/1 var(--f-px);font-weight:400;color:#fff;text-shadow:0 0 12px color-mix(in srgb,var(--teal) 55%,transparent)}
.buy{display:flex;justify-content:flex-end}
/* ปุ่มเม็ดยา (ตามชุด asset) */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:40px;padding:0 20px;border:0;border-radius:999px;
font:700 15px var(--f-ui);color:#08240c;cursor:pointer;text-decoration:none;white-space:nowrap;
background:linear-gradient(180deg,#C2FFBC,#45E856 58%,#24CF3A);box-shadow:inset 0 2px 0 rgba(255,255,255,.55),0 3px 0 rgba(0,0,0,.45)}
.btn:hover{filter:brightness(1.08)}
.btn:active{transform:translateY(1px);box-shadow:inset 0 2px 0 rgba(255,255,255,.4)}
.btn[disabled]{background:#34343E;color:#8F87A0;box-shadow:none;cursor:not-allowed;filter:none;transform:none}
.btn.alt{color:#111;background:linear-gradient(180deg,#FAFAFC,#BFBFC9)}
.btn.danger{color:#2a0505;background:linear-gradient(180deg,#FFA4A4,#F04343 60%,#E22B2B)}
.btn.yl{color:#1c1800;background:linear-gradient(180deg,#FFFFC0,#FAF22A 60%,#EEE600)}
.btn.bl{color:#0b0f2a;background:linear-gradient(180deg,#B3BDFF,#6474F7 60%,#5566EE)}
.btn.pk{color:#26001d;background:linear-gradient(180deg,#FFC4FF,#F658EF 60%,#EB3EE3)}
.btn.big{height:50px;padding:0 24px;font-size:18px}
.btn.sm{height:34px;padding:0 14px;font-size:14px}
/* ตัวนับจำนวน (Pie 4 ธ.ค.): สีตามธีมของเว็บ ไม่ใช่เขียวนีออน */
.step{display:inline-flex;align-items:center;border-radius:999px;overflow:hidden;
background:var(--card2);box-shadow:inset 0 0 0 2px var(--outline)}
.step button{width:36px;height:36px;border:0;background:none;color:var(--ink);font:26px/1 var(--f-px);cursor:pointer}
.step button:hover:not([disabled]){background:color-mix(in srgb,var(--teal) 24%,transparent)}
.step button[disabled]{opacity:.3;cursor:not-allowed}
.step output{min-width:34px;text-align:center;font:26px/36px var(--f-px);color:var(--ink);
background:var(--teal);color:var(--on-teal);height:36px;font-variant-numeric:tabular-nums}
.empty{grid-column:1/-1;text-align:center;color:var(--muted);padding:40px 10px}
.empty img{display:inline-block;margin-bottom:6px}
.grid.list{grid-template-columns:1fr}
.grid.list .item{flex-direction:row;align-items:stretch}
.grid.list .pic{width:150px;aspect-ratio:auto;flex-shrink:0;border-bottom:0;border-right:3px solid #000}
.grid.list .body{padding:12px 16px}
.grid.list .price{border-left:2px dashed var(--line2);flex-direction:column;justify-content:center;min-width:170px}
.qb{position:absolute;top:8px;right:8px;min-width:32px;height:30px;padding:0 6px;background:var(--teal);color:#fff;border:2px solid #000;
font:22px/26px var(--f-px);text-align:center}
body.editing .qb{right:52px}
/* หน้าหมวด */
.cathead{margin-bottom:22px}
.cathead .wc{display:grid;grid-template-columns:190px minmax(0,1fr);gap:20px}
.cathead .cover{aspect-ratio:1/1;display:grid;place-items:center;overflow:hidden;border:3px solid #000}
.cathead .cover .stk{font-size:30px}
.back{display:inline-flex;align-items:center;gap:6px;border:0;background:none;color:var(--teal2);cursor:pointer;padding:0 0 6px;
font:20px var(--f-px)}
.back:hover{color:#fff}
.cathead h1{margin:0;font:italic 700 40px/1.05 var(--f-ui);text-transform:uppercase}
.cathead .ct{color:var(--muted);font:19px var(--f-px);margin:2px 0 10px}
.cdesc{display:grid;gap:8px;font-size:14.5px}
.cdesc p{margin:0}
.cdesc .warn,.cdesc .info{padding:7px 11px;border:2px solid #000;font-weight:600}
.cdesc .warn{background:var(--bad);color:#fff}
.cdesc .info{background:var(--teal);color:var(--on-teal)}
.cdesc .soft{color:var(--muted)}
.typebox h3,.pick{margin:0 0 12px;font:700 22px var(--f-ui)}
.types{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin-bottom:20px}
.type{display:flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:6px 12px;background:var(--card);
border:2px solid var(--line2);color:var(--ink);cursor:pointer;font:600 14.5px var(--f-ui)}
.type svg.px{color:var(--teal)}
.type:hover{border-color:var(--teal)}
.type[aria-pressed=true]{background:var(--teal);border-color:#000;color:var(--on-teal)}
.type[aria-pressed=true] svg.px{color:var(--on-teal)}
body.catmode .homeonly,body:not(.catmode) .catonly{display:none!important}
body.catmode .grid{grid-template-columns:repeat(auto-fill,minmax(165px,1fr))}
body.catmode .item{text-align:center}
body.catmode .item .pic{aspect-ratio:1/1}
body.catmode .item .body{padding:8px 10px 0;align-items:center;gap:2px}
body.catmode .item .desc,body.catmode .item .meta,body.catmode .item .cat,body.catmode .item .buy{display:none}
body.catmode .item h2{font-size:15px}
body.catmode .item .price{justify-content:center;padding:4px 10px 12px;min-height:0;border:0;flex-direction:row;min-width:0}
body.catmode .grid.list .item{flex-direction:column}
body.catmode .grid.list .pic{width:auto;border-right:0;border-bottom:3px solid #000}
/* แถบขวา */
.bal{padding:2px 4px 6px}
.bal .lab{display:flex;justify-content:space-between;align-items:baseline;color:var(--muted);font-size:14px}
.bal .lab .k{font-size:20px}
.bal .lab b{font:17px var(--f-px);color:var(--dim);font-weight:400}
.bal .big{margin:6px 0 10px;font:64px/1 var(--f-px);display:flex;align-items:center;gap:12px;color:#fff;
text-shadow:0 0 18px color-mix(in srgb,var(--teal) 60%,transparent)}
/* บรรทัดสรุป (Pie 4 ธ.ค.): เป็นของรอง ตัวเล็กและจางกว่ายอดคุกกี้ เลขหลักเยอะก็ไม่ดันกรอบ */
.stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;
border-top:2px dashed var(--line2);padding-top:10px}
.stats div{display:flex;flex-direction:column;min-width:0}
.stats span{font-size:11.5px;color:var(--dim);letter-spacing:.02em}
.stats b{font:400 17px/1.25 var(--f-px);color:var(--muted);font-variant-numeric:tabular-nums;
overflow-wrap:anywhere}
.spin{display:flex;align-items:center;gap:10px;margin-top:12px;padding:8px 12px;background:#000;border:2px solid var(--line2);font-size:14px}
.spin svg.px{color:var(--gold)}
.spin span{flex:1}
.spin b{font:24px/1 var(--f-px);font-weight:400;color:var(--gold)}
.spin a{font-weight:700;text-decoration:none}
.promo{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:10px;min-height:156px;padding:16px;
border:4px solid #fff;border-radius:10px;overflow:hidden;color:#fff;text-decoration:none;transform:rotate(-1.4deg);
box-shadow:5px 6px 0 rgba(0,0,0,.6);transition:transform .15s}
.rail .slot:nth-of-type(even) .promo{transform:rotate(1.2deg)}
.promo:hover{transform:rotate(0) scale(1.02)!important}
.promo .bgimg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.promo .pat{position:absolute;inset:0;opacity:.16;background-image:radial-gradient(#000 2px,transparent 2.4px);background-size:20px 20px}
.promo .art{position:absolute;right:-16px;bottom:-4px;width:54%;max-height:92%;object-fit:contain;object-position:right bottom;transform:rotate(-9deg);filter:drop-shadow(4px 4px 0 rgba(0,0,0,.35))}
.promo .tx{position:relative;z-index:1;max-width:62%}
.promo h3{margin:0;font:italic 700 28px/1 var(--f-ui);text-transform:uppercase;text-shadow:3px 3px 0 rgba(0,0,0,.35)}
.promo p{margin:6px 0 0;font-size:13.5px;font-weight:600;text-shadow:0 1px 0 rgba(0,0,0,.4)}
.promo .go{position:relative;z-index:1;align-self:flex-start;height:34px;padding:0 16px;font-size:14px}
.hist .wc{padding:10px 14px 12px}
.hist ul{list-style:none;margin:0;padding:0;max-height:330px;overflow:auto}
.hist li{display:grid;grid-template-columns:14px 1fr;gap:0 10px;padding:8px 0;border-top:2px dashed var(--line2)}
.hist li:first-child{border-top:0}
.dot{grid-row:1/3;width:12px;height:12px;margin-top:6px;border:2px solid #000;background:var(--dim)}
.dot.ok{background:#45E856;padding:0}.dot.wait{background:var(--gold)}.dot.bad{background:var(--bad)}.dot.off{background:var(--line2)}
.hist li .t{font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hist li .s{font-size:12.5px;color:var(--muted)}
.hist .none{color:var(--dim);font-size:14px;margin:4px 0 0}
.guest .wc{text-align:center}
.guest img.mascot{width:130px;height:auto;margin:-4px auto 0;display:block;filter:drop-shadow(4px 4px 0 rgba(0,0,0,.5))}
.guest p{color:var(--muted);margin:8px 0 14px}
/* ตะกร้า (ลิ้นชักขวา · มือถือ = แผ่นเลื่อนขึ้น) */
.cart{position:fixed;top:0;right:0;bottom:0;z-index:31;width:min(420px,100vw);display:flex;flex-direction:column;background:var(--panel);
border:3px solid var(--chrome);border-right:0;box-shadow:inset 3px 3px 0 #000,-8px 0 0 rgba(0,0,0,.4);
transform:translateX(106%);transition:transform .22s,visibility .22s;visibility:hidden}
.cart.open{transform:none;visibility:visible}
.cart-head{display:flex;align-items:center;gap:10px;min-height:40px;padding:4px 6px 4px 12px;background:linear-gradient(90deg,var(--teal),var(--wt2));
color:#fff}
.cart-head h2{margin:0;font:24px/1 var(--f-px);font-weight:400;flex:1}
.cart-head .pill{height:26px;padding:0 8px;font-size:20px;background:#000;border-color:#fff;box-shadow:none}
.cart-head .x{background:var(--chrome);color:#000;width:28px;height:26px;box-shadow:inset -2px -2px 0 var(--chrome-d),inset 2px 2px 0 #fff;
font:22px/1 var(--f-px)}
.cart-scroll{overflow:auto;padding:4px 18px;flex:1;min-height:90px}
.line{display:grid;grid-template-columns:1fr auto;gap:2px 10px;padding:12px 0;border-bottom:2px dashed var(--line2)}
.line .n{font:700 15.5px var(--f-ui);display:flex;align-items:center;gap:4px;flex-wrap:wrap}
.line .p{color:var(--muted);font:18px/1.2 var(--f-px);display:flex;align-items:center;gap:4px;flex-wrap:wrap}
.line .ctl{grid-row:1/3;grid-column:2;display:flex;align-items:center;gap:4px}
.x{width:34px;height:34px;border:0;background:none;color:var(--muted);font:24px/1 var(--f-px);cursor:pointer}
.x:hover{background:var(--card2);color:var(--ink)}
.x[disabled]{opacity:.35;cursor:not-allowed}
.cart-empty{color:var(--dim);text-align:center;padding:24px 6px;font-size:14px}
.cart-empty img{display:block;margin:0 auto 8px;width:110px;height:auto}
label.ing-l{display:block;margin:14px 0 2px;font-weight:600;font-size:14px}
label.ing-l small{display:block;font-weight:400;color:var(--muted);font-size:12.5px}
.ing{width:100%;height:44px;padding:0 14px;border:2px solid var(--line2);background:#0D0D12;margin-top:6px}
.err{color:var(--bad);margin:10px 0 0;font-size:14px}
.sum{padding:12px 18px;border-top:2px solid var(--line2);display:grid;gap:4px}
.sum div{display:flex;justify-content:space-between;align-items:center}
.sum .t b{font:36px/1 var(--f-px);font-weight:400}
.sum .neg{color:var(--bad)}
.acts{display:flex;gap:10px;justify-content:flex-end;padding:6px 18px 18px;flex-wrap:wrap}
.acts .btn.big{flex:1}
.okbox{padding:12px 0}
.okbox h4{margin:0 0 4px;font:28px/1.1 var(--f-px);font-weight:400;color:#45E856}
.okbox p{margin:6px 0;display:flex;align-items:center;gap:5px;flex-wrap:wrap}
.okbox ul{list-style:none;padding:0;margin:8px 0}
.okbox li{display:grid;grid-template-columns:14px 1fr auto;gap:10px;align-items:start;padding:8px 0;border-bottom:2px dashed var(--line2);font-size:14px}
.okbox li .dot{grid-row:auto;margin-top:5px}
.okbox li span:last-child{color:var(--muted);text-align:right}
.bar{position:fixed;left:16px;right:16px;bottom:16px;z-index:20;max-width:640px;margin:0 auto;display:none;align-items:center;
justify-content:space-between;gap:12px;padding:8px 8px 8px 16px;background:#000;color:#fff;border:3px solid var(--teal);
box-shadow:0 0 18px color-mix(in srgb,var(--teal) 45%,transparent)}
.bar b{font:24px var(--f-px);font-weight:400;display:inline-flex;align-items:center;gap:4px}
.scrim{position:fixed;inset:0;z-index:29;background:rgba(0,0,0,.72)}
.toast{position:fixed;left:50%;bottom:26px;z-index:50;transform:translateX(-50%);padding:9px 16px;background:#000;color:#fff;
border:2px solid var(--teal);font:20px/1.2 var(--f-px);max-width:calc(100vw - 32px);box-shadow:4px 4px 0 rgba(0,0,0,.6)}
/* โหมดแก้ไข (แถบงานแบบ Win95) */
body:not(.editing) .adm-only{display:none!important}
body.editing .pub-only{display:none!important}
.etools{position:fixed;left:0;right:0;bottom:0;z-index:28;display:none;align-items:center;gap:6px;padding:6px 10px;background:var(--chrome);
box-shadow:inset 0 2px 0 #fff;overflow-x:auto}
body.editing .etools{display:flex}
.etools b{display:inline-flex;align-items:center;gap:6px;height:34px;padding:0 12px;font:21px/1 var(--f-px);font-weight:400;color:#fff;
white-space:nowrap;background:linear-gradient(90deg,var(--teal),var(--wt2));border:2px solid #000}
.etools button,.etools .ebtn-link{display:inline-flex;align-items:center;gap:6px;height:34px;padding:0 12px;border:0;background:var(--chrome);color:#000;
cursor:pointer;font:700 13.5px var(--f-ui);white-space:nowrap;box-shadow:inset -2px -2px 0 var(--chrome-d),inset 2px 2px 0 #fff}
.etools .ebtn-link{text-decoration:none}
.etools button:active,.etools .ebtn-link:active{box-shadow:inset 2px 2px 0 var(--chrome-d),inset -2px -2px 0 #fff}
body.editing{padding-bottom:56px}
body.editing .bar{bottom:66px}
dialog{width:min(660px,calc(100vw - 24px));max-height:calc(100vh - 32px);padding:0;border:3px solid var(--chrome);border-radius:0;
background:var(--panel);color:var(--ink);box-shadow:inset 3px 3px 0 #000,8px 8px 0 rgba(0,0,0,.6)}
dialog::backdrop{background:rgba(0,0,0,.75)}
.dlg{display:flex;flex-direction:column;max-height:calc(100vh - 38px)}
.dlg h3{margin:0;padding:6px 44px 6px 12px;font:24px/1.1 var(--f-px);font-weight:400;color:#fff;background:linear-gradient(90deg,var(--teal),var(--wt2))}
.dlg .scroll{overflow:auto;padding:14px 20px;display:grid;gap:12px;grid-template-columns:1fr 1fr}
.fld{display:flex;flex-direction:column;gap:5px;font-size:14px;color:var(--muted)}
.fld.w,.w{grid-column:1/-1}
.fld input,.fld textarea,.fld select{color:var(--ink);background:#0D0D12;border:2px solid var(--line2);padding:9px 12px;font-size:15px}
.fld textarea{min-height:76px;resize:vertical}
.fld small{color:var(--dim)}
.chk{flex-direction:row;align-items:center;gap:8px;color:var(--ink)}
.chk input{width:18px;height:18px;accent-color:var(--teal)}
.imgrow{display:flex;gap:12px;align-items:center}
.imgrow img{width:84px;height:84px;object-fit:contain;border:2px solid #000;background:var(--paper)}
.imgrow input[type=file]{flex:1;min-width:0;padding:7px;font-size:13.5px;color:var(--muted)}
.imgrow input[type=file]::file-selector-button{margin-right:10px;border:0;border-radius:999px;padding:7px 16px;font-weight:700;cursor:pointer;
color:#26001d;background:linear-gradient(180deg,#FFC4FF,#F658EF 60%,#EB3EE3)}
.swatches{display:flex;flex-wrap:wrap;gap:8px}
.swatches label{position:relative;cursor:pointer}
.swatches input{position:absolute;opacity:0;inset:0}
.swatches span{display:block;width:34px;height:34px;border:2px solid #000}
.swatches input:checked+span{box-shadow:0 0 0 3px #fff}
.swatches input:focus-visible+span{outline:3px solid var(--gold);outline-offset:2px}
.presets{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:8px}
.presets label{position:relative;display:flex;align-items:center;gap:10px;padding:8px 10px;border:2px solid var(--line2);cursor:pointer;color:var(--ink)}
.presets input{position:absolute;opacity:0}
.presets label:has(input:checked){border-color:var(--teal)}
.presets i{display:flex;width:48px;height:28px;overflow:hidden;border:2px solid #000}
.presets i b{flex:1}
.hexrow{display:flex;gap:8px;align-items:center}
.hexrow input[type=color]{width:46px;height:42px;padding:2px;border:2px solid var(--line2);background:#0D0D12}
.hexrow input[type=text]{flex:1}
.dlg .acts{border-top:2px solid var(--line2);padding-top:14px}
.dlg .acts .btn.danger{margin-right:auto}
/* รายละเอียดของ */
.idlg{position:relative}
.idtop{display:grid;grid-template-columns:160px 1fr;gap:16px;padding:18px 20px 8px}
.idpic{aspect-ratio:1/1;display:grid;place-items:center;overflow:hidden;border:3px solid #000;color:#8E8499;
background:var(--paper) radial-gradient(var(--paper-dot) 1.2px,transparent 1.7px) 0 0/14px 14px}
.idpic img{width:100%;height:100%;object-fit:contain;padding:8px}
.idpic .cv-img{padding:0;object-fit:cover}
.dlg .idinfo h3{margin:2px 0 8px;padding:0;font:700 26px/1.15 var(--f-ui);color:var(--ink);background:none}
.idprice{display:inline-flex;align-items:center;gap:8px;margin-top:10px;font:44px/1 var(--f-px);font-weight:400}
.idprice img.ck{width:34px;height:34px}
.idbody{padding:0 20px}
.idbody p{margin:0 0 10px;white-space:pre-line;color:var(--muted)}
.qty{display:flex;align-items:center;gap:10px;margin-right:auto}
.qty span{color:var(--muted);font-size:14px}
/* จอเล็กลง */
@media (max-width:1240px){.content{grid-template-columns:minmax(0,1fr)}.rail{position:static;grid-template-columns:repeat(2,minmax(0,1fr))}
.ccards{grid-auto-columns:calc((100% - 36px)/3)}}
@media (max-width:900px){.frame{grid-template-columns:1fr}
.side{position:fixed;left:0;top:0;bottom:0;z-index:41;width:236px;height:auto;background:#07070A;transform:translateX(-106%);
transition:transform .22s,visibility .22s;visibility:hidden;border-right:3px solid var(--chrome)}
.side.open{transform:none;visibility:visible}
#sideScrim{z-index:40}
#sideBtn{display:inline-grid}.topbar{padding:8px 10px;gap:8px}.qbtn span{display:none}.qbtn{padding:0 9px}
.who span{display:none}.content{padding:14px 12px 22px}.notice{margin:12px 12px 0}
.slide .txt{max-width:100%;padding:18px 18px 40px}.slide h1,.slide h2{font-size:28px}.slide p{font-size:14px;max-width:30ch}
.ccards{grid-auto-columns:calc((100% - 18px)/2.15)}.feat{grid-template-columns:1fr}
.cathead .wc{grid-template-columns:96px 1fr;gap:4px 14px}.cathead .cdesc{grid-column:1/-1}.cathead h1{font-size:28px}
.rail{grid-template-columns:1fr}.dcorner{display:none}
.qtiles{gap:14px}.qtiles>.slot{width:calc((100% - 14px)/2);max-width:220px}}
@media (max-width:620px){.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.price{flex-direction:column;align-items:stretch}.price b{font-size:28px}.buy .btn,.buy .step{width:100%}.step{justify-content:space-between}
.dlg .scroll{grid-template-columns:1fr}.grid.list .pic{width:96px}.grid.list .price{min-width:0}.pill{padding:0 10px 0 6px;font-size:22px}
.range input{width:92px}.sel{min-width:0;width:100%}.item h2{font-size:15.5px}.bal .big{font-size:52px}
body.catmode .grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.types{grid-template-columns:1fr 1fr}.idtop{grid-template-columns:100px 1fr}.dlg .idinfo h3{font-size:21px}
.cart{top:auto;left:0;width:auto;max-height:86vh;border-right:3px solid var(--chrome);transform:translateY(106%)}
.search kbd{display:none}.wt{font-size:19px}.who,.topbar .tlogout{display:none}
.topbar{gap:6px;padding:8px}.topbar .round{width:38px;height:38px}.qbtn{height:38px;padding:0 5px}.pill{height:38px;font-size:21px;gap:4px;padding:0 8px 0 4px}.pill img.ck{width:24px;height:24px}.mob-only{display:flex!important}
.toast{bottom:auto;top:72px}}
@media (max-width:900px){body.has-cart .bar{display:flex}body.has-cart{padding-bottom:84px}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""
CSS = CSS.replace("__GLIT_A__", GLIT_A).replace("__GLIT_B__", GLIT_B)

# ธีมแบรนด์ใหม่ 4 ธ.ค. 2026 — ต่อท้ายไว้เพื่อทับโครงเดิมโดยไม่ต้องรื้อ CSS เก่า
BRAND = """/* ===== ธีมแบรนด์ Cookie Cheetah (Pie เคาะ 4 ธ.ค. 2026) =====
   ทับโครงหน้าต่าง Win95 + พื้นดำเลื่อมเดิม ให้เป็นสติกเกอร์ไดคัทบนกระดาษครีม
   สีมาจาก preset ใน web_site.PRESETS · โหมดมืดสลับด้วย #th-dark (ชนะด้วย specificity) */
:root{--f-ui:"Mitr","Anuphan",system-ui,sans-serif;--f-body:"Anuphan","IBM Plex Sans Thai",system-ui,sans-serif;
--cut:6px;--r-card:20px;--r-pill:999px;--sh:5px 6px 0 var(--outline);--sh-sm:3px 4px 0 var(--outline)}
html{color-scheme:light}
body{font-family:var(--f-body);background:var(--page)!important}
.glit,.dbg{display:none!important}
a{color:var(--teal2)}
:focus-visible{outline:3px solid var(--teal2);outline-offset:3px}
h1,h2,h3,h4,.sech b,.k{font-family:var(--f-ui);font-weight:600}
/* หน้าต่าง -> การ์ดสติกเกอร์ */
.win{border:var(--cut) solid var(--chrome);border-radius:var(--r-card);box-shadow:var(--sh);background:var(--card)}
.wt{min-height:34px;padding:6px 10px 6px 14px;background:var(--card2);color:var(--muted);
font:700 13px/1.4 var(--f-body);letter-spacing:0;border-radius:0}
.wb i,.wb .wx{width:18px;height:16px;background:var(--line);color:var(--muted);font:12px/1 var(--f-body);
box-shadow:none;border-radius:4px}
.wc{padding:18px}
.paper{background:var(--paper);color:var(--ink)}
/* แถบซ้าย */
.side{background:var(--panel);border-right:2px dashed var(--line)}
.logo{font-family:var(--f-ui);color:var(--ink)}
.slab{font:700 12px/1 var(--f-body);color:var(--muted);letter-spacing:0;text-transform:none}
.snav a{border-radius:var(--r-pill);color:var(--ink);font-family:var(--f-body);font-weight:600}
.snav a.on,.snav a[aria-current]{background:var(--teal);color:var(--on-teal);box-shadow:inset 0 0 0 2px var(--outline)}
.snav a:hover{background:var(--card2)}
.sdiv{border-top:2px dashed var(--line)}
.sfoot a{color:var(--muted)}
/* แถบบน */
.topbar{background:var(--panel);border-bottom:2px dashed var(--line);backdrop-filter:none}
.qbtn,.round,.login,.tlogout{border-radius:var(--r-pill);background:var(--card);color:var(--ink);
box-shadow:inset 0 0 0 2px var(--outline);border:0;font-family:var(--f-body);font-weight:700}
.qbtn.on,.qbtn.yl{background:var(--teal);color:var(--on-teal)}
.pill{border-radius:var(--r-pill);background:var(--pink);color:var(--outline);box-shadow:inset 0 0 0 2px var(--outline);
font-family:var(--f-ui);font-weight:600}
.who b{font-family:var(--f-body)}
.avatar{border-radius:50%;box-shadow:0 0 0 2px var(--outline)}
.nb{background:var(--teal);color:var(--on-teal);box-shadow:0 0 0 2px var(--outline)}
/* ปุ่ม */
.btn{border-radius:var(--r-pill);font-family:var(--f-body);font-weight:700;background:var(--card);color:var(--ink);
box-shadow:inset 0 0 0 2px var(--outline);border:0;text-shadow:none;filter:none}
.btn.go,.btn.big,.btn:not(.alt):not(.bl):not(.gh){background:var(--teal);color:var(--on-teal);
box-shadow:0 0 0 4px var(--chrome),var(--sh-sm),inset 0 0 0 2px var(--outline)}
.btn.alt,.btn.gh{background:var(--card);color:var(--ink);box-shadow:inset 0 0 0 2px var(--outline)}
.btn:hover{translate:0 -2px}.btn:active{translate:2px 3px}
.btn[disabled]{opacity:.5;translate:none}
/* การ์ดของ + หมวด + โปรโมต */
.card,.cat,.promo,.slide,.qtile{border-radius:var(--r-card)}
.card{background:var(--card);border:var(--cut) solid var(--chrome);box-shadow:var(--sh)}
.card .im,.cat .im,.good .im{background:var(--card2)}
.card:nth-child(3n+2){rotate:-1.2deg}
.card:hover{translate:0 -2px;rotate:0deg}
.promo{border:var(--cut) solid var(--chrome);box-shadow:var(--sh);background:var(--pink);color:var(--outline)}
.promo .btn{background:var(--teal);color:var(--on-teal)}
.price,.cost{font-family:var(--f-ui);color:var(--teal2)}
.chip,.tog,.type{border-radius:var(--r-pill);font-family:var(--f-body);font-weight:600;background:var(--card);
color:var(--ink);box-shadow:inset 0 0 0 2px var(--line);border:0}
.chip.on,.tog[aria-pressed=true],.type[aria-pressed=true]{background:var(--outline);color:var(--paper);box-shadow:none}
/* หัวข้อส่วน: เลิกใช้ตัวพิมพ์ใหญ่เว้นช่วง */
.sech .kick,.sech i,.kick{font-family:var(--f-body);font-weight:700;font-size:12px;letter-spacing:0;
text-transform:none;color:var(--muted)}
/* ค้นหา + ตัวกรอง */
.filters,.sbox,.search{border-radius:var(--r-pill);background:var(--card);box-shadow:inset 0 0 0 2px var(--outline);border:0}
.filters input,.sbox input{background:transparent;color:var(--ink);font-family:var(--f-body)}
/* แถบขวา */
.rail .win{box-shadow:var(--sh)}
.bal b,.bal .k{font-family:var(--f-ui);color:var(--teal2)}
/* ตะกร้า + โหมดแก้ไข */
.cart,.drawer,.etools{background:var(--panel);color:var(--ink);border-color:var(--line)}
.etools{border-radius:var(--r-pill);box-shadow:var(--sh-sm)}
footer{color:var(--muted);font-family:var(--f-body)}
/* ===== โหมดมืด (ผู้เล่นกดเองบนแถบบน) ชนะ preset ด้วย specificity ===== */
/* ถ่างชั้นให้ห่างขึ้น (พื้นหลังเข้มลง แผงสว่างขึ้น) + เส้นขอบชัดขึ้น ตาจะแยกชั้นออก */
:root:has(#th-dark:checked){--page:#17100C;--bg:#17100C;--panel:#2B2019;--card:#33261D;--card2:#41301F;
--line:#5E4731;--line2:#7E6042;--outline:#0B0705;--ink:#F9F0E4;--muted:#C2AB92;--dim:#AC947B;
--teal:#FF7A3D;--teal2:#FFB380;--teal-d:#C2531F;--on-teal:#1A1209;--pink:#7FB3C4;--gold:#FFC46B;--bad:#E07F70;
--chrome:#3E2E22;--chrome-d:#1D140F;--paper:#33261D;--paper-dot:#41301F;--wt2:#FF7A3D;--glit:transparent}
/* แสงสองโทนบนพื้นหลัง + ผิวเม็ดบางๆ ให้หน้าไม่เป็นปื้นน้ำตาลแผ่นเดียว */
:root:has(#th-dark:checked) body::before{content:"";position:fixed;inset:0;z-index:-2;pointer-events:none;
background:radial-gradient(70vw 55vh at 8% -6%,rgba(255,122,61,.14),transparent 62%),
radial-gradient(60vw 50vh at 102% 104%,rgba(127,179,196,.12),transparent 60%),
linear-gradient(176deg,#1C1410 0%,#17100C 58%,#120C09 100%)}
:root:has(#th-dark:checked) body::after{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;
opacity:.5;background-image:radial-gradient(circle at 1px 1px,rgba(255,228,196,.055) 1px,transparent 0);
background-size:3px 3px}
/* ขอบบนของแผงมีแสงจับนิดนึง เหมือนไฟส่องจากข้างบน */
:root:has(#th-dark:checked) .win,:root:has(#th-dark:checked) .card,
:root:has(#th-dark:checked) .cat,:root:has(#th-dark:checked) .qtile{
box-shadow:inset 0 1px 0 rgba(255,222,190,.09),var(--sh)}
/* ของรองใช้ฟ้าหม่นแทนส้ม จะได้ไม่ส้มทั้งหน้า */
:root:has(#th-dark:checked) .meta span svg.px{color:var(--pink)}
:root:has(#th-dark:checked) .stats b{color:var(--pink)}
:root:has(#th-dark:checked) html,html:has(#th-dark:checked){color-scheme:dark}
/* ===== สลับไทย / อังกฤษ (CSS ล้วน ปิด JS แล้วยังอ่านไทยได้) ===== */
.en{display:none}
:root:has(#lg-en:checked) .th{display:none}
:root:has(#lg-en:checked) .en{display:inline}
/* ===== แถบสลับธีม/ภาษา บนแถบบน ===== */
/* ไม่มีกรอบสี่เหลี่ยมรอบปุ่ม (Pie 4 ธ.ค.) — ตัวที่เลือกอยู่คือตัวที่สว่าง ตัวที่ไม่ได้เลือกจาง */
.seg{display:inline-flex;gap:2px;flex-shrink:0;align-items:center;background:none;border:0}
.seg input{position:absolute;opacity:0;pointer-events:none}
.seg label{cursor:pointer;padding:5px 9px;border-radius:var(--r-pill);font:700 12px/1.4 var(--f-body);
color:var(--muted);opacity:.5;transition:opacity .14s,color .14s,background .14s}
.seg label:hover{opacity:.85}
:root:has(#th-light:checked) .seg label[for=th-light],
:root:has(#th-dark:checked) .seg label[for=th-dark],
:root:has(#lg-th:checked) .seg label[for=lg-th],
:root:has(#lg-en:checked) .seg label[for=lg-en]{opacity:1;color:var(--teal);background:color-mix(in srgb,var(--teal) 15%,transparent)}
#th-light:focus-visible~.frame .seg label[for=th-light],
#th-dark:focus-visible~.frame .seg label[for=th-dark],
#lg-th:focus-visible~.frame .seg label[for=lg-th],
#lg-en:focus-visible~.frame .seg label[for=lg-en]{outline:3px solid var(--teal2);outline-offset:2px}
/* ปุ่มธีม: พระอาทิตย์/พระจันทร์ แทนคำว่า สว่าง/มืด */
.seg--icon label{padding:5px 7px;display:grid;place-items:center}
.seg--icon svg.px{width:20px;height:20px}
:root:has(#th-light:checked) .seg--icon label[for=th-light]{color:var(--gold)}
:root:has(#th-dark:checked) .seg--icon label[for=th-dark]{color:#FFD79A}
/* ===== ของตกแต่งพิกเซล ===== */
.px-art{display:block;width:100%;height:auto;image-rendering:pixelated}
.strip{display:block;width:100%;height:auto;image-rendering:pixelated;margin:0}
.pxi{width:1.5em;height:1.5em;image-rendering:pixelated;vertical-align:-.35em}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important}}

/* ---- รอบแก้ที่ 2: ตัวเลขกับป้ายสีที่ยังเป็นของธีมดำ ---- */
.price b,.money b,.bal .big,.bal .lab b{color:var(--teal2);text-shadow:none;font-family:var(--f-ui);font-weight:600}
.bal .big{font-size:48px}
.k{font:600 13px/1.3 var(--f-body);letter-spacing:0;color:var(--muted)}
.sech h2 .k,.bal .lab .k{font-size:13px}
.sech h2{font-family:var(--f-ui)}
.btn[disabled],.btn:disabled{background:var(--card);color:var(--muted);box-shadow:inset 0 0 0 2px var(--line)}
/* ชุดสีที่คนแก้ร้านเลือกได้: ไล่เป็นสีอ่อนของแบรนด์ ตัวหนังสือเป็นสีหมึกเสมอ */
.c0{background:#B6DDE7}.c1{background:#FBE3D2}.c2{background:#F6E3B0}.c3{background:#CFE4E9}
.c4{background:#FFD9C2}.c5{background:#F0CFC9}.c6{background:#D9E6CC}
:root:has(#th-dark:checked) .c0{background:#2E4A52}
:root:has(#th-dark:checked) .c1{background:#4A2614}
:root:has(#th-dark:checked) .c2{background:#4A3E1C}
:root:has(#th-dark:checked) .c3{background:#24383E}
:root:has(#th-dark:checked) .c4{background:#4C2E1A}
:root:has(#th-dark:checked) .c5{background:#45241F}
:root:has(#th-dark:checked) .c6{background:#2C3A22}
.slide,.promo,.qtile,.cat{color:var(--outline)}
.slide h1,.slide h2,.slide p,.promo h3,.promo p{color:var(--outline);text-shadow:none}
.slide .btn,.promo .btn{background:var(--teal);color:var(--on-teal)}
.stk{color:var(--outline)}

/* ---- สีของภาพพิกเซล (ชุดเดียวใช้ทั้งเว็บ เปลี่ยนตามโหมดมืดเอง) ---- */
:root{--px-line:#2E1D12;--px-cloth:#F3E7D6;--px-cloth-2:#FFFCF6;--px-orange:#D26000;--px-orange-deep:#8E3C00;
--px-sky-l:#CDE8F0;--px-sky:#7FA9B5;--px-sky-deep:#2B4A63;--px-wood:#A9743F;--px-wood-dark:#7A4F27;
--px-leaf:#6E8F62;--px-glow:#FBE9C8;--px-wall:#C9B49C;--px-wall-2:#D7C4AE;--px-floor:#8E7257;
--px-pot:#C4663B;--px-metal:#8E8E8E}
:root:has(#th-dark:checked){--px-cloth:#D8C8B2;--px-cloth-2:#EDE0CC;--px-orange:#FF7A3D;
--px-sky-l:#4C7482;--px-sky:#35606E;--px-wall:#3A2A1E;--px-wall-2:#4A3728;--px-floor:#271B13}
.strip{margin:0 0 4px}

/* ---- แถบชั้นวางของ + สติกเกอร์ท้ายเมนู (ประกอบจากไอคอนพิกเซล ไม่ใช่ภาพเดียว) ---- */
.px-shelf{margin:0 0 20px;padding:16px 0 0;background:var(--card2);border-radius:var(--r-card);overflow:hidden}
.px-shelf-row{display:flex;align-items:flex-end;justify-content:space-around;gap:12px;padding:0 16px 8px}
.px-shelf-i{width:clamp(30px,4.4vw,52px);height:auto;display:block;image-rendering:pixelated}
.px-shelf::after{content:"";display:block;height:10px;background:var(--px-wood);
box-shadow:inset 0 -4px 0 var(--px-wood-dark)}
.px-side{display:flex;justify-content:space-around;gap:8px;padding:12px 4px 4px;opacity:.9}
.px-side-i{width:28px;height:auto;display:block;image-rendering:pixelated}
@media (max-width:720px){.px-shelf-row{justify-content:center;flex-wrap:wrap}}

/* ---- ช่องกรอกยังเป็นสีดำของธีมเดิม (#0D0D12) — ให้เป็นกระดาษตามแบรนด์ (T-243 4 ธ.ค.) ---- */
.fld input,.fld textarea,.fld select,.hexrow input[type=color],.ing,
.sel,.range input{background:var(--card2);
border:2px solid var(--line2);border-radius:12px;color:var(--ink)}
.fld input::placeholder,.fld textarea::placeholder,.range input::placeholder{color:var(--dim)}
.fld input:focus,.fld textarea:focus,.fld select:focus{border-color:var(--teal)}

/* ---- ตัวสลับไทย/อังกฤษต้องชนะกฎ display ของกล่องที่ครอบอยู่ (T-249 4 ธ.ค.) ----
   `.meta span{display:inline-flex}` (0,2,0) ชนะ `.en{display:none}` (0,1,0)
   ป้ายในการ์ดของเลยขึ้นทั้งไทยและอังกฤษพร้อมกัน · เติม :root ให้เสมอกันแล้วมาทีหลัง = ชนะ */
:root .en{display:none}
:root:has(#lg-en:checked) .th{display:none}
:root:has(#lg-en:checked) .en{display:inline}
/* ป้ายในการ์ดของเป็นกล่องเรียงไอคอน+ข้อความ ตอนสลับเป็นอังกฤษต้องเรียงแบบเดิม ไม่ใช่ตกบรรทัด */
:root:has(#lg-en:checked) .meta .en{display:inline-flex}
"""
CSS = CSS + BRAND

# ======================================================================================
# ธีม "ส้มเป็นหลัก + โหมดมืด" (Pie เคาะ 3 ธ.ค. 2026 รอบแก้ที่ 2)
# สเปก: cookie-ops/kb/ref/web-theme-3dec.md · ตัวอย่างที่เคาะ: kb/ref/T-211-donate/mock-E-orange.html
# ใช้กับหน้า Donate ก่อน (T-211) · หน้าที่เหลือย้ายมาทางนี้ที่ T-203 / T-215
#
# ค่าสีของทั้งสองโหมดประกาศไว้ใน :root ที่เดียว ข้างล่างแค่สลับว่าชุดไหนทำงาน
# (ยกเลิกชุดเขียวมะนาวของ mock-D แล้ว — Pie เปลี่ยนเป็นส้มเพราะแมวของเขาเป็นแมวส้ม)
# ======================================================================================

DAY_FONTS = ("<link rel='preconnect' href='https://fonts.googleapis.com'>"
             "<link rel='preconnect' href='https://fonts.gstatic.com' crossorigin>"
             "<link href='https://fonts.googleapis.com/css2?family=Anuphan:wght@400;500;600;700"
             "&amp;family=Mitr:wght@400;500;600&amp;display=swap' rel='stylesheet'>")

DAY_CSS = """
:root{
/* โหมดสว่าง */
--l-paper:#FBF7F1;--l-paper-2:#FFFCF6;--l-paper-3:#F1E9DD;--l-line:#E2D6C5;
--l-ink:#1A1613;--l-ink-2:#4A4038;--l-muted:#756858;
--l-brand:#D26000;--l-brand-ink:#1A1613;--l-brand-deep:#B85100;--l-brand-soft:#FBE3D2;
--l-wall-a:#FDF8F1;--l-wall-b:#EFE3D2;
--l-sh:0 1px 2px rgba(26,22,19,.05),0 10px 28px -14px rgba(26,22,19,.22);
--l-sh-lift:0 2px 4px rgba(26,22,19,.06),0 22px 46px -18px rgba(26,22,19,.32);
/* โหมดมืด */
--d-paper:#17100C;--d-paper-2:#2B2019;--d-paper-3:#3C2C20;--d-line:#5E4731;
--d-ink:#F7F1E8;--d-ink-2:#DBCBB8;--d-muted:#A8927C;
--d-brand:#FF7A3D;--d-brand-ink:#241A13;--d-brand-deep:#FFA66F;--d-brand-soft:#4A2614;
--d-wall-a:#2E211A;--d-wall-b:#15100C;
--d-sh:0 1px 2px rgba(0,0,0,.4),0 10px 28px -14px rgba(0,0,0,.7);
--d-sh-lift:0 2px 4px rgba(0,0,0,.45),0 22px 46px -18px rgba(0,0,0,.8);
/* ชุดที่ทำงานอยู่ (ค่าเริ่มต้น = สว่าง) */
--paper:var(--l-paper);--paper-2:var(--l-paper-2);--paper-3:var(--l-paper-3);--line:var(--l-line);
--ink:var(--l-ink);--ink-2:var(--l-ink-2);--muted:var(--l-muted);
--brand:var(--l-brand);--brand-ink:var(--l-brand-ink);--brand-deep:var(--l-brand-deep);--brand-soft:var(--l-brand-soft);
--wall-a:var(--l-wall-a);--wall-b:var(--l-wall-b);
--sh:var(--l-sh);--sh-lift:var(--l-sh-lift);
color-scheme:light;
/* ฟ้านอกหน้าต่างของฉาก: ชุดสีต่อช่วงความคืบหน้า (คลาสอยู่ที่ <html> มาจาก stage_of()) */
--sky12-a:#0C1130;--sky12-b:#1B1C3C;
--sky38-a:#141A3A;--sky38-b:#2A2450;
--sky66-a:#241F46;--sky66-b:#46325C;
--sky100-a:#E79A42;--sky100-b:#FFD39B;
--sky-a:var(--sky12-a);--sky-b:var(--sky12-b);
--mask-on:#000;--star:#FFFFFF66;
--f-d:"Mitr","Bai Jamjuree",sans-serif;--f-b:"Anuphan",ui-sans-serif,sans-serif;
--r-sm:10px;--r-md:16px;--r-lg:26px;
--s-xs:8px;--s-sm:12px;--s-md:16px;--s-lg:24px;--s-xl:40px;--s-2xl:64px;
--t-xs:0.8125rem;--t-sm:0.875rem;--t-lg:1.25rem;
--t-display:clamp(2rem,3.6vw + 0.6rem,3.3rem);--t-section:clamp(1.4rem,1.6vw + 0.8rem,1.95rem);
--t-title:clamp(1.05rem,0.5vw + 0.9rem,1.28rem);--t-lead:clamp(1.05rem,0.3vw + 0.95rem,1.18rem);
--ease:cubic-bezier(0.16,1,0.3,1);--dur:180ms;--dur-l:420ms;
--container:1120px;--gutter:clamp(20px,4vw,44px)}
/* โหมดมืด: คนกดเลือกเอง */
:root:has(#m-dark:checked){
--paper:var(--d-paper);--paper-2:var(--d-paper-2);--paper-3:var(--d-paper-3);--line:var(--d-line);
--ink:var(--d-ink);--ink-2:var(--d-ink-2);--muted:var(--d-muted);
--brand:var(--d-brand);--brand-ink:var(--d-brand-ink);--brand-deep:var(--d-brand-deep);--brand-soft:var(--d-brand-soft);
--wall-a:var(--d-wall-a);--wall-b:var(--d-wall-b);
--sh:var(--d-sh);--sh-lift:var(--d-sh-lift);
color-scheme:dark}
/* โหมดมืด: ตามที่เครื่องตั้งไว้ */
@media (prefers-color-scheme:dark){
:root:has(#m-auto:checked){
--paper:var(--d-paper);--paper-2:var(--d-paper-2);--paper-3:var(--d-paper-3);--line:var(--d-line);
--ink:var(--d-ink);--ink-2:var(--d-ink-2);--muted:var(--d-muted);
--brand:var(--d-brand);--brand-ink:var(--d-brand-ink);--brand-deep:var(--d-brand-deep);--brand-soft:var(--d-brand-soft);
--wall-a:var(--d-wall-a);--wall-b:var(--d-wall-b);
--sh:var(--d-sh);--sh-lift:var(--d-sh-lift);
color-scheme:dark}}
:root.p12{--sky-a:var(--sky12-a);--sky-b:var(--sky12-b)}
:root.p38{--sky-a:var(--sky38-a);--sky-b:var(--sky38-b)}
:root.p66{--sky-a:var(--sky66-a);--sky-b:var(--sky66-b)}
:root.p100{--sky-a:var(--sky100-a);--sky-b:var(--sky100-b)}
*,*::before,*::after{box-sizing:border-box}
[hidden]{display:none!important}
html,body{overflow-x:clip}
html{scroll-padding-top:76px}
body{margin:0;background:var(--paper);color:var(--ink);font:400 1rem/1.62 var(--f-b);-webkit-font-smoothing:antialiased;
caret-color:var(--brand);scrollbar-color:var(--line) var(--paper);
background-image:radial-gradient(120% 80% at 50% 0%,var(--wall-a) 0%,var(--wall-b) 72%,var(--paper) 100%);
background-attachment:fixed;
transition:background-color var(--dur) var(--ease),color var(--dur) var(--ease)}
::selection{background:var(--brand);color:var(--brand-ink)}
h1,h2,h3{margin:0;text-wrap:balance;font-family:var(--f-d);font-weight:700;letter-spacing:-0.01em}
p{margin:0;text-wrap:pretty}
svg{display:block}
a{color:var(--brand-deep)}
:focus-visible{outline:3px solid var(--brand-deep);outline-offset:2px;transition:none}
.sr{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:-1px}
/* ช่องซ่อนที่ลอยติดจอ: กดป้ายธีม/ภาษาแล้วหน้าไม่เด้งกลับบนสุด (Pie 4 ธ.ค.) */
.vh{position:fixed;top:0;left:0;width:1px;height:1px;opacity:0;pointer-events:none}
.wrap{width:100%;max-width:var(--container);margin-inline:auto;padding-inline:var(--gutter)}
.num{font-family:var(--f-d);font-weight:700;font-variant-numeric:tabular-nums}
.lbl{font-size:var(--t-sm);font-weight:600;color:var(--muted)}
/* ---------- แถบติดขอบจอ ---------- */
.top{position:sticky;top:0;z-index:30;background:color-mix(in srgb,var(--paper) 88%,transparent);
backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top__in{display:flex;align-items:center;gap:var(--s-md);min-height:58px;flex-wrap:wrap}
.mark{font-family:var(--f-d);font-weight:700;font-size:1.05rem;color:var(--ink);text-decoration:none;white-space:nowrap}
.mark b{color:var(--brand-deep)}
.top nav{display:flex;gap:var(--s-md);align-items:center;margin-inline-start:auto;font-size:var(--t-sm);font-weight:600;flex-wrap:wrap}
.top nav a:not(.btn){color:var(--ink-2);text-decoration:none}
.top nav a:not(.btn):hover{color:var(--ink);text-decoration:underline;text-underline-offset:.25em}
.top .who{display:flex;align-items:center;gap:var(--s-xs);color:var(--ink-2)}
.top .who img{width:26px;height:26px;border-radius:999px;border:1px solid var(--line)}
/* ความคืบหน้าย่อบนแถบ (เห็นตลอดแม้เลื่อนลงไปอ่านบิล) */
.live{display:flex;align-items:center;gap:var(--s-xs);font-size:var(--t-sm)}
.live__pct{font-family:var(--f-d);font-weight:700;color:var(--brand-deep)}
.live__mini{width:clamp(56px,11vw,130px);height:8px;border-radius:999px;background:var(--paper-3);overflow:hidden}
.live__mini i{display:block;height:100%;background:var(--brand)}
.live__note{color:var(--muted);white-space:nowrap}
/* สลับโหมดสี 3 ทาง (radio + CSS ไม่ใช้ JS) */
.modes{display:flex;gap:2px;padding:4px;border:1px solid var(--line);border-radius:999px;background:var(--paper-3)}
.modes label{padding:var(--s-xs) var(--s-sm);border-radius:999px;font:600 var(--t-xs)/1 var(--f-b);color:var(--muted);
cursor:pointer;transition:background-color var(--dur) var(--ease),color var(--dur) var(--ease)}
.modes label:hover{color:var(--ink)}
:root:has(#m-auto:checked) .modes label[for="m-auto"],
:root:has(#m-light:checked) .modes label[for="m-light"],
:root:has(#m-dark:checked) .modes label[for="m-dark"]{background:var(--ink);color:var(--paper)}
#m-auto:focus-visible ~ .top .modes label[for="m-auto"],
#m-light:focus-visible ~ .top .modes label[for="m-light"],
#m-dark:focus-visible ~ .top .modes label[for="m-dark"]{outline:3px solid var(--brand-deep);outline-offset:2px}
/* ---------- ปุ่ม ---------- */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:var(--s-xs);min-height:54px;padding:0 var(--s-lg);
white-space:nowrap;background:var(--brand);color:var(--brand-ink);border:1px solid var(--brand);border-radius:999px;
font:700 1.02rem/1 var(--f-b);text-decoration:none;cursor:pointer;box-shadow:var(--sh);
transition:translate var(--dur) var(--ease),box-shadow var(--dur) var(--ease),background-color var(--dur) var(--ease)}
.btn:hover{translate:0 -2px;box-shadow:var(--sh-lift)}
.btn:active{translate:0 1px;box-shadow:var(--sh)}
.btn--ghost{background:transparent;color:var(--ink);border-color:var(--line);box-shadow:none}
.btn--ghost:hover{border-color:var(--ink)}
.btn--sm{min-height:40px;padding:0 var(--s-md);font-size:var(--t-sm)}
.btn:disabled{background:var(--paper-3);color:var(--muted);border-color:var(--line);box-shadow:none;cursor:not-allowed;translate:0}
/* ---------- ฉากวาดเส้น (SVG ในหน้า ไม่มีไฟล์รูป) ---------- */
.draw{width:100%;max-width:1320px;margin-inline:auto}
.draw svg{width:100%;height:auto}
.ln{fill:none;stroke:var(--ink);stroke-width:3.2;stroke-linecap:round;stroke-linejoin:round}
.ln-2{fill:none;stroke:var(--ink);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.ln-3{fill:none;stroke:var(--ink-2);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.fill-p{fill:var(--paper-2)}
.fill-cat{fill:var(--brand)}
.glass{fill:url(#skyg)}
.steam{animation:steam 3.4s var(--ease) infinite}
.steam-b{animation:steam 3.4s var(--ease) 1.6s infinite}
.tail{animation:tail 3s ease-in-out infinite;transform-origin:916px 336px}
.ear{animation:ear 5s ease-in-out infinite;transform-origin:906px 232px}
.breathe{animation:breathe 4.5s ease-in-out infinite;transform-origin:432px 340px}
.blink{animation:blink 7s steps(1) infinite}
.screen{animation:screen 6s ease-in-out infinite}
.stars{animation:drift 30s linear infinite}
:root.p100 .stars{display:none}   /* ฟ้าสว่างแล้วไม่มีดาว */
@keyframes steam{0%{opacity:0;transform:translateY(6px)}35%{opacity:.9}100%{opacity:0;transform:translateY(-22px)}}
@keyframes tail{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(10deg)}}
@keyframes ear{0%,92%,100%{transform:rotate(0)}95%{transform:rotate(-9deg)}}
@keyframes breathe{0%,100%{transform:scaleY(1)}50%{transform:scaleY(1.012)}}
@keyframes blink{0%,95%{opacity:1}96%,98%{opacity:0}99%,100%{opacity:1}}
@keyframes screen{0%,100%{opacity:.22}50%{opacity:.4}}
@keyframes drift{0%{transform:translateX(0)}100%{transform:translateX(18px)}}
@keyframes fillup{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes pulse{0%,100%{opacity:.08}50%{opacity:.22}}
@keyframes fadein{from{opacity:0}to{opacity:1}}
/* ---------- ฉาก ---------- */
.scene{padding-block:var(--s-2xl)}
.scene + .scene{border-top:1px solid var(--line)}
.step{display:inline-flex;align-items:center;gap:var(--s-xs);font-size:var(--t-sm);font-weight:600;color:var(--muted)}
.step i{display:grid;place-items:center;width:22px;height:22px;border-radius:999px;background:var(--brand-soft);
color:var(--brand-deep);font-family:var(--f-d);font-size:var(--t-xs);font-style:normal}
.scene h2{margin-top:var(--s-sm);font-size:var(--t-section);line-height:1.15}
.scene__lede{margin-top:var(--s-xs);max-width:56ch;color:var(--ink-2)}
.hero{position:relative;padding-top:var(--s-sm);padding-bottom:var(--s-xl)}
.hero__over{position:relative;z-index:2;margin-top:clamp(-110px,-6vw,-20px)}
.hero__grid{display:grid;gap:var(--s-lg);grid-template-columns:minmax(0,1fr);align-items:end}
@media (min-width:880px){.hero__grid{grid-template-columns:minmax(0,7fr) minmax(0,5fr)}}
.hero h1{font-size:var(--t-display);line-height:1.1}
.hero h1 em{font-style:normal;color:var(--brand-deep)}
.hero__lede{margin-top:var(--s-sm);max-width:40ch;color:var(--ink-2)}
.hero__row{display:flex;flex-wrap:wrap;gap:var(--s-sm);margin-top:var(--s-md)}
/* ---------- หลอดเดียวของทั้งหน้า ---------- */
.gauge{margin-top:var(--s-sm);position:relative;padding-top:36px}
.track{position:relative;height:36px;border-radius:999px;background:var(--paper-3);
border:1px solid var(--line);overflow:hidden;box-shadow:inset 0 2px 5px rgb(0 0 0/.16)}
/* ขีด 25 / 50 / 75% จางๆ ให้อ่านว่าหลอดไปถึงไหนแล้วด้วยตา */
.track::after{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;
background:linear-gradient(90deg,transparent 24.8%,rgb(128 128 128/.28) 24.8% 25.2%,transparent 25.2% 49.8%,
rgb(128 128 128/.28) 49.8% 50.2%,transparent 50.2% 74.8%,rgb(128 128 128/.28) 74.8% 75.2%,transparent 75.2%)}
.track__have{position:absolute;inset-block:0;inset-inline-start:0;min-width:36px;z-index:1;
background:linear-gradient(180deg,rgb(255 255 255/.3) 0,rgb(255 255 255/0) 52%),var(--brand);
box-shadow:inset 0 -3px 0 rgb(0 0 0/.14);border-radius:999px;transform-origin:left center;animation:fillup 1.5s var(--ease) both}
/* ส่วนของคุณ = แถบลายเฉียงโปร่ง เลื่อนช้าๆ อ่านออกทันทีว่าเป็น "ถ้าช่วยแล้วจะไปถึงตรงนี้" ไม่ใช่ยอดที่ได้มาแล้ว */
.track__you{position:absolute;inset-block:0;z-index:1;transform-origin:left center;transform:scaleX(0);
background:repeating-linear-gradient(135deg,color-mix(in srgb,var(--brand) 60%,transparent) 0 10px,
color-mix(in srgb,var(--brand) 28%,transparent) 10px 20px);background-size:28.28px 28.28px;
box-shadow:inset 2px 0 0 var(--brand);animation:youslide 1.2s linear infinite;
transition:transform var(--dur-l) var(--ease);border-start-end-radius:999px;border-end-end-radius:999px}
@keyframes youslide{to{background-position:28.28px 0}}
/* หมุดบอก % ลอยเหนือปลายส่วนที่ได้มาแล้ว */
.gauge__pin{position:absolute;top:0;translate:-50% 0;padding:3px 12px;border-radius:999px;
background:var(--ink);color:var(--paper);font-family:var(--f-d);font-weight:700;font-size:1.05rem;line-height:1.3;
box-shadow:0 2px 0 rgb(0 0 0/.25);white-space:nowrap;animation:fadein .5s var(--ease) 1.1s both}
.gauge__pin::after{content:"";position:absolute;inset-inline-start:50%;top:100%;translate:-50% 0;
border:6px solid transparent;border-top-color:var(--ink);border-bottom-width:0}
.track__goal{position:absolute;inset-block:0;inset-inline-end:var(--s-sm);display:flex;align-items:center;
font-size:var(--t-xs);font-weight:600;color:var(--muted)}
.gauge__under{display:flex;flex-wrap:wrap;justify-content:space-between;gap:var(--s-xs);margin-top:var(--s-xs);
font-size:var(--t-sm);color:var(--muted)}
.gauge__under b{color:var(--ink);font-family:var(--f-d)}
/* ---------- ฉาก "เลือกยอดที่ไหว" ---------- */
.give{display:grid;gap:var(--s-lg);margin-top:var(--s-lg);grid-template-columns:minmax(0,1fr)}
@media (min-width:880px){.give{grid-template-columns:minmax(0,7fr) minmax(0,5fr);align-items:start}}
.picks{display:flex;flex-wrap:wrap;gap:var(--s-xs);align-items:center}
.picks label{min-height:52px;display:inline-flex;align-items:center;padding:0 var(--s-lg);background:var(--paper-2);
border:1px solid var(--line);border-radius:999px;font:700 1.05rem/1 var(--f-b);cursor:pointer;
transition:background-color var(--dur) var(--ease),border-color var(--dur) var(--ease),color var(--dur) var(--ease)}
.picks label:hover{border-color:var(--ink)}
:root:has(#a1:checked) .picks label[for="a1"],:root:has(#a2:checked) .picks label[for="a2"],
:root:has(#a3:checked) .picks label[for="a3"],:root:has(#a4:checked) .picks label[for="a4"]
{background:var(--brand);border-color:var(--brand);color:var(--brand-ink)}
#a1:focus-visible ~ main .picks label[for="a1"],#a2:focus-visible ~ main .picks label[for="a2"],
#a3:focus-visible ~ main .picks label[for="a3"],#a4:focus-visible ~ main .picks label[for="a4"]
{outline:3px solid var(--brand-deep);outline-offset:2px}
/* ช่องกรอกยอดเอง (Pie 4 ธ.ค.): ต้องเห็นชัดที่สุดในหน้า — กว้างเต็ม สูง ตัวเลขใหญ่ มีกรอบเรือง */
.own{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:var(--s-sm);
margin-top:var(--s-md);padding:var(--s-sm) var(--s-md);border-radius:var(--r-lg);
background:linear-gradient(135deg,color-mix(in srgb,var(--brand) 16%,var(--paper-2)),var(--paper-2));
box-shadow:0 0 0 2px var(--brand),var(--sh)}
.own .lbl{color:var(--brand-deep);font-weight:700;font-size:var(--t-sm)}
.own::before{content:"฿";font:700 clamp(1.6rem,2vw,2.1rem)/1 var(--f-d);color:var(--brand-deep);
grid-column:1;grid-row:2;justify-self:end}
.own .lbl{grid-column:1/-1;grid-row:1}
.own input{grid-column:2;grid-row:2;min-height:64px;width:100%;padding:0 var(--s-md);
font:700 clamp(1.7rem,2.4vw,2.3rem)/1 var(--f-d);font-variant-numeric:tabular-nums;
background:var(--paper);color:var(--ink);
border:1px solid var(--line);border-radius:999px;font:700 1.05rem/1 var(--f-b);font-variant-numeric:tabular-nums}
.own>span{grid-column:3;grid-row:2;font-size:var(--t-lg);font-weight:700;color:var(--muted)}
.own input:focus-visible{outline:3px solid var(--brand-deep);outline-offset:2px}
.own input::placeholder{color:var(--muted);opacity:.55}
/* ซ่อนลูกศรขึ้นลงของช่องตัวเลข ให้ดูเป็นช่องกรอกยอดล้วน */
.own input::-webkit-outer-spin-button,.own input::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
.own input[type=number]{-moz-appearance:textfield}
.recv{background:var(--paper-2);border:1px solid var(--line);border-radius:var(--r-md);box-shadow:var(--sh);
padding:var(--s-md) var(--s-lg)}
.recv dl{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:var(--s-xs) var(--s-md);margin:0;font-size:var(--t-sm)}
.recv dt{color:var(--muted)}
.recv dd{margin:0;font-weight:700;text-align:end;font-variant-numeric:tabular-nums}
.recv dd em{font-style:normal;color:var(--brand-deep)}
.recv__line{margin-top:var(--s-sm);padding-top:var(--s-sm);border-top:1px solid var(--line);font-size:var(--t-sm);color:var(--ink-2)}
.recv__line b{color:var(--brand-deep);font-family:var(--f-d)}
/* ค่าที่สลับตามยอดที่เลือก (CSS ล้วน) · ถ้ากรอกยอดเองแล้ว JS จะสลับไปใช้ .vLive แทน */
.swap > span{display:none}
:root:has(#a1:checked) .swap .v1,:root:has(#a2:checked) .swap .v2,
:root:has(#a3:checked) .swap .v3,:root:has(#a4:checked) .swap .v4{display:inline}
body.own-on .swap > span{display:none!important}
body.own-on .swap > .vLive{display:inline!important}
/* ---------- บิลแยกใบ (ใบเสร็จขอบฉีก) ---------- */
.slips{display:grid;gap:var(--s-lg) var(--s-md);margin-top:var(--s-lg);
grid-template-columns:repeat(auto-fit,minmax(min(100%,182px),1fr))}
.slip{position:relative;padding:var(--s-md) var(--s-md) var(--s-lg);background:var(--paper-2);color:var(--ink);
box-shadow:inset 0 0 0 1px var(--line),var(--sh);
-webkit-mask-image:radial-gradient(5px 5px at 5px 0,transparent 4.5px,var(--mask-on) 5px),radial-gradient(5px 5px at 5px 100%,transparent 4.5px,var(--mask-on) 5px);
mask-image:radial-gradient(5px 5px at 5px 0,transparent 4.5px,var(--mask-on) 5px),radial-gradient(5px 5px at 5px 100%,transparent 4.5px,var(--mask-on) 5px);
-webkit-mask-size:10px 100%,10px 100%;mask-size:10px 100%,10px 100%;
-webkit-mask-repeat:repeat-x,repeat-x;mask-repeat:repeat-x,repeat-x;
-webkit-mask-position:0 0,0 100%;mask-position:0 0,0 100%;
-webkit-mask-composite:source-in,source-over;mask-composite:intersect,add;
transition:translate var(--dur) var(--ease),rotate var(--dur) var(--ease),box-shadow var(--dur) var(--ease)}
.slip:nth-child(odd){rotate:-1.4deg}
.slip:nth-child(even){rotate:1.1deg}
.slip:hover{rotate:0deg;translate:0 -5px;box-shadow:inset 0 0 0 1px var(--ink),var(--sh-lift);z-index:2}
.slip__k{font-size:var(--t-sm);font-weight:600;color:var(--muted);overflow-wrap:anywhere}
.slip__v{display:block;margin-top:var(--s-xs);font-family:var(--f-d);font-weight:700;font-size:1.6rem;font-variant-numeric:tabular-nums}
.slip__when{margin-top:var(--s-xs);font-size:var(--t-xs);color:var(--muted);font-weight:600}
.slip__stamp{position:absolute;inset-inline-end:var(--s-sm);bottom:var(--s-xs);rotate:-8deg;
padding:2px var(--s-xs);border:2px solid var(--brand);border-radius:4px;color:var(--brand-deep);font-size:.74rem;font-weight:700}
.slip--total{background:var(--brand);color:var(--brand-ink);box-shadow:inset 0 0 0 1px var(--brand-deep),var(--sh-lift)}
.slip--total .slip__k,.slip--total .slip__when{color:color-mix(in srgb,var(--brand-ink) 88%,transparent)}
.slip--total .slip__stamp{border-color:var(--brand-ink);color:var(--brand-ink)}
.chip{display:inline-block;padding:var(--s-xs) var(--s-sm);border-radius:999px;background:var(--brand-soft);
color:var(--brand-deep);font-size:var(--t-xs);font-weight:700}
/* ---------- Cookie Tier Donator ---------- */
.tiers{display:grid;gap:var(--s-sm);margin-top:var(--s-lg);grid-template-columns:repeat(auto-fit,minmax(min(100%,208px),1fr))}
/* ขั้นสมาชิก (Pie 4 ธ.ค.): ชานม / กาแฟ / มัทฉะ / เหล้า มีสีของตัวเอง และมีลูกเล่นของเครื่องดื่มตอนเมาส์ชี้ */
.tier--1{--tc:#C9A77C;--tc2:#F3E3CE}
.tier--2{--tc:#8A5A33;--tc2:#E8D3BC}
.tier--3{--tc:#6E9A4E;--tc2:#DCEBCB}
.tier--4{--tc:#C98A2E;--tc2:#F6E2BC}
:root:has(#m-dark:checked) .tier--1{--tc:#E0BE92;--tc2:#4A3A2A}
:root:has(#m-dark:checked) .tier--2{--tc:#C98B58;--tc2:#412C1D}
:root:has(#m-dark:checked) .tier--3{--tc:#9CC878;--tc2:#2E3B23}
:root:has(#m-dark:checked) .tier--4{--tc:#EBB65C;--tc2:#46341A}
@media (prefers-color-scheme:dark){
:root:has(#m-auto:checked) .tier--1{--tc:#E0BE92;--tc2:#4A3A2A}
:root:has(#m-auto:checked) .tier--2{--tc:#C98B58;--tc2:#412C1D}
:root:has(#m-auto:checked) .tier--3{--tc:#9CC878;--tc2:#2E3B23}
:root:has(#m-auto:checked) .tier--4{--tc:#EBB65C;--tc2:#46341A}}
.tier{position:relative;overflow:hidden;isolation:isolate;
transition:transform var(--dur) var(--ease),box-shadow var(--dur) var(--ease);
display:flex;flex-direction:column;
background:linear-gradient(180deg,color-mix(in srgb,var(--tc2) 62%,var(--paper-2)) 0%,var(--paper-2) 58%);
border:1px solid var(--line);border-top:4px solid var(--tc);border-radius:var(--r-md);
padding:var(--s-md);transition:border-color var(--dur) var(--ease),background-color var(--dur) var(--ease)}
.tier:hover{border-color:var(--brand);background:var(--brand-soft)}
.tier--on{border-color:var(--brand)}
.tier__art{width:86px;height:86px}
.tier h3{margin-top:var(--s-xs);font-size:var(--t-title)}
.tier .num{display:block;margin-top:2px;color:var(--tc)}
.tier:hover{transform:translateY(-4px);box-shadow:var(--sh-lift)}
.tier li::marker{color:var(--tc)}
/* ลูกเล่นของเครื่องดื่ม: ฟองไข่มุกลอย (ชานม) · ไอร้อน (กาแฟ/มัทฉะ) · ฟองซ่า (เหล้า) */
.tier__fx{position:absolute;inset:0;pointer-events:none;z-index:-1;opacity:0;
transition:opacity var(--dur) var(--ease)}
.tier:hover .tier__fx,.tier:focus-within .tier__fx{opacity:1}
.tier__fx i{position:absolute;bottom:-14px;border-radius:50%;background:var(--tc);opacity:.55}
.tier__fx i:nth-child(1){left:18%;width:10px;height:10px}
.tier__fx i:nth-child(2){left:48%;width:7px;height:7px}
.tier__fx i:nth-child(3){left:76%;width:12px;height:12px}
.tier:hover .tier__fx i{animation:tfx 2.6s linear infinite}
.tier:hover .tier__fx i:nth-child(2){animation-duration:3.3s;animation-delay:.5s}
.tier:hover .tier__fx i:nth-child(3){animation-duration:2.1s;animation-delay:.9s}
@keyframes tfx{0%{transform:translateY(0) scale(.7);opacity:0}
18%{opacity:.6}82%{opacity:.35}100%{transform:translateY(-230px) scale(1.15);opacity:0}}
/* กาแฟกับมัทฉะเป็นไอร้อน: ยาวรี เบลอ ส่ายซ้ายขวา */
.tier--2 .tier__fx i,.tier--3 .tier__fx i{border-radius:60% 60% 50% 50%;filter:blur(2px);opacity:.4;
width:14px!important;height:26px!important}
.tier--2:hover .tier__fx i,.tier--3:hover .tier__fx i{animation-name:tfx-steam}
@keyframes tfx-steam{0%{transform:translateY(0) scaleY(.6);opacity:0}
20%{opacity:.45}60%{transform:translateY(-130px) translateX(10px) scaleY(1.1)}
100%{transform:translateY(-240px) translateX(-6px) scaleY(1.3);opacity:0}}
.tier__gift{margin-top:var(--s-xs);padding-top:var(--s-xs);border-top:1px dashed var(--line);font-size:var(--t-sm);color:var(--ink-2)}
.tier ul{margin:var(--s-xs) 0 0;padding:0;list-style:none;font-size:var(--t-sm);color:var(--muted)}
.tier li{padding-block:2px}
.tier li::before{content:"\\2013\\00a0";color:var(--brand)}
.tier .here{margin-top:var(--s-xs)}
.fine{margin-top:var(--s-md);font-size:var(--t-sm);color:var(--muted);max-width:62ch}
/* ---------- ของที่เลือกได้ + ออเดอร์ + ข้อความ ---------- */
.items{display:grid;gap:var(--s-sm);margin-top:var(--s-md);grid-template-columns:repeat(auto-fit,minmax(min(100%,216px),1fr))}
.it{display:flex;flex-direction:column;gap:4px;background:var(--paper-2);border:1px solid var(--line);
border-radius:var(--r-md);padding:var(--s-md)}
.it h3{font-size:1rem}
.it p{color:var(--muted);font-size:var(--t-sm)}
.it .pr{font-family:var(--f-d);font-weight:700;font-size:var(--t-lg);color:var(--brand-deep)}
.it .btn{margin-top:auto}
.ing{display:grid;gap:4px;margin-top:var(--s-md);font-size:var(--t-sm);color:var(--muted)}
.ing input{min-height:48px;padding:0 var(--s-md);background:var(--paper-2);color:var(--ink);border:1px solid var(--line);
border-radius:999px;font:600 1rem/1 var(--f-b)}
.ords{margin:var(--s-md) 0 0;padding:0;list-style:none;display:grid;gap:var(--s-sm)}
.ord{background:var(--paper-2);border:1px solid var(--line);border-radius:var(--r-md);padding:var(--s-md)}
.ord .oh{display:flex;flex-wrap:wrap;gap:var(--s-xs);align-items:center}
.ord .oh b{font-family:var(--f-d)}
.ord .oh .amt{margin-inline-start:auto;font-family:var(--f-d);font-weight:700}
.ord .ol{margin-top:4px;color:var(--muted);font-size:var(--t-sm)}
.ord .oa{display:flex;flex-wrap:wrap;gap:var(--s-xs);margin-top:var(--s-sm)}
.msg{margin-top:var(--s-md);padding:var(--s-sm) var(--s-md);border:1px solid var(--line);border-radius:var(--r-md);
background:var(--paper-2);font-size:var(--t-sm)}
.msg--bad{border-color:var(--brand);color:var(--brand-deep)}
.foot{padding-block:var(--s-lg) var(--s-2xl);border-top:1px solid var(--line);color:var(--muted);font-size:var(--t-sm)}
.foot nav{display:flex;flex-wrap:wrap;gap:var(--s-md);margin-bottom:var(--s-xs)}
@media (max-width:860px){.live__note{display:none}}
@media (max-width:640px){.top nav a:not(.btn){display:none}.top__in{gap:var(--s-xs)}.live__mini{display:none}}
/* เครื่องที่ตั้งลดการเคลื่อนไหว: ฉากค้างท่าตั้งต้น ฟ้ายังบอกช่วงได้ หลอดยังเต็มตามจริง */
@media (prefers-reduced-motion:reduce){
*,*::before,*::after{animation:none!important;transition-duration:1ms!important}
.top{backdrop-filter:none}
.track__have{transform:scaleX(1)}
.track__pct{opacity:1}
.steam,.steam-b{opacity:.7}}

/* ===== ฉากพิกเซลของหน้าโดเนท (Pie เคาะ 4 ธ.ค.) =====
   สีทุกชิ้นเป็น var(--px-*) · ฟ้านอกหน้าต่างผูกกับ --sky-a/--sky-b ที่เปลี่ยนตามคลาส p12/p38/p66/p100 */
:root{--px-line:#2E1D12;--px-hair:#4A3326;--px-cloth:#F3E7D6;--px-cloth-2:#FFFCF6;
--px-orange:#D26000;--px-orange-deep:#8E3C00;--px-wood:#A9743F;--px-wood-dark:#7A4F27;
--px-leaf:#6E8F62;--px-glow:#FBE9C8;--px-wall:#C9B49C;--px-wall-2:#D7C4AE;--px-floor:#8E7257;
--px-metal:#8E8E8E;--px-pot:#C4663B}
:root:has(#m-dark:checked){--px-cloth:#D8C8B2;--px-wall:#3A2A1E;--px-wall-2:#4A3728;--px-floor:#271B13;
--px-orange:#FF7A3D;--px-wood:#8A5D33;--px-wood-dark:#5E3C1E}
@media (prefers-color-scheme:dark){:root:has(#m-auto:checked){--px-cloth:#D8C8B2;--px-wall:#3A2A1E;
--px-wall-2:#4A3728;--px-floor:#271B13;--px-orange:#FF7A3D;--px-wood:#8A5D33;--px-wood-dark:#5E3C1E}}
.pxscene{display:block;width:100%;height:auto;image-rendering:pixelated;--px-sky:var(--sky-a);--px-sky-deep:var(--sky-b)}
.p100 .px-star{display:none}
@keyframes px-tail{0%,100%{rotate:0deg}50%{rotate:-14deg}}
@keyframes px-steam{0%{translate:0 2px;opacity:0}40%{opacity:1}100%{translate:0 -6px;opacity:0}}
@keyframes px-breathe{0%,100%{translate:0 0}50%{translate:0 -.6px}}
@keyframes px-blink{0%,92%,100%{opacity:1}95%{opacity:.35}}
.px-tail{transform-origin:135px 54px;animation:px-tail 3.6s cubic-bezier(.2,.7,.3,1) infinite}
.px-steam{animation:px-steam 3.2s linear infinite}
.px-body{animation:px-breathe 4.4s cubic-bezier(.2,.7,.3,1) infinite}
.px-star{animation:px-blink 4s steps(1,end) infinite}
.px-star.s1{animation-delay:-1s}.px-star.s2{animation-delay:-2s}.px-star.s3{animation-delay:-3s}
@media (prefers-reduced-motion:reduce){.px-tail,.px-steam,.px-body,.px-star{animation:none!important}}
/* ฉากพิกเซลมีพื้นห้องเต็มขอบล่าง ตัวหนังสือจึงไม่ดึงขึ้นไปทับเหมือนฉากลายเส้นเดิม */
.hero__over{margin-top:var(--s-md)}
.draw{max-width:none;margin-inline:0}
.p100 .px-moon{display:none}
/* ===== สลับไทย / อังกฤษ (CSS ล้วน ปิด JS แล้วยังอ่านไทยได้) ===== */
.en{display:none}
:root:has(#lg-en:checked) .th{display:none}
:root:has(#lg-en:checked) .en{display:inline}
.seg{display:inline-flex;gap:0;flex-shrink:0;margin-left:var(--s-xs)}
.seg input{position:absolute;opacity:0;pointer-events:none}
.seg label{cursor:pointer;padding:6px 12px;font-weight:700;font-size:var(--t-sm);background:var(--paper-2);
color:var(--muted);box-shadow:inset 0 0 0 2px var(--line)}
.seg label:first-of-type{border-radius:999px 0 0 999px}
.seg label:last-of-type{border-radius:0 999px 999px 0}
/* ช่อง radio อยู่หัว body แล้ว ไม่ได้ติดกับป้าย -> เช็คจาก :root แทน (T-252) */
:root:has(#lg-th:checked) .seg label[for=lg-th],
:root:has(#lg-en:checked) .seg label[for=lg-en]{background:var(--brand);color:var(--brand-ink)}
#lg-th:focus-visible~.top .seg label[for=lg-th],
#lg-en:focus-visible~.top .seg label[for=lg-en]{outline:3px solid var(--brand-deep);outline-offset:2px}
"""

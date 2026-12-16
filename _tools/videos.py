# -*- coding: utf-8 -*-
"""Video YouTube (kênh @biobasevn và @TRAMDRAWELL – Ms Ngọc Trâm). Khối hiển thị dưới mục Tin tức trang chủ
(chia 2 nhóm BIOBASE / Drawell); nhóm Drawell hiện thêm trên trang /drawell/;
video gắn với sản phẩm thì build.py ghi thêm vào bb/manual.json (khóa "yt") để trang sản phẩm nhúng video."""
import html
e = lambda s: html.escape(str(s or ""), quote=True)
CHANNEL = "https://www.youtube.com/@biobasevn"
# (id, {vi,en,zh}, khóa sản phẩm hoặc None) – mới nhất trước
V = [
 ("c9SHVomrARE", {"vi": "Tủ an toàn sinh học BIOBASE Class II A2 BSC-4FA2-HA", "en": "BIOBASE Class II A2 biosafety cabinet BSC-4FA2-HA", "zh": "BIOBASE II级A2型生物安全柜 BSC-4FA2-HA"}, "bbg:402"),
 ("4Xn6Z3o576c", {"vi": "Máy huyết học thú y BIOBASE BH-HA610VET", "en": "BIOBASE BH-HA610VET veterinary hematology analyzer", "zh": "BIOBASE BH-HA610VET 兽用血液分析仪"}, "bbg:1367"),
 ("35YiayQ0KL4", {"vi": "Bàn làm lạnh mô BIOBASE BK-CPII", "en": "BIOBASE BK-CPII tissue cooling plate", "zh": "BIOBASE BK-CPII 组织冷台"}, "bbg:1338"),
 ("wlm903SafSw", {"vi": "Bếp điện gia nhiệt BIOBASE HP3040", "en": "BIOBASE HP3040 electric hot plate", "zh": "BIOBASE HP3040 电热板"}, "bbg:1084"),
 ("2e5H06zaW0Q", {"vi": "Máy rót paraffin BIOBASE BK-RLY", "en": "BIOBASE BK-RLY paraffin dispenser", "zh": "BIOBASE BK-RLY 石蜡分配器"}, "bbg:625"),
 ("xqM_USPTMio", {"vi": "Quang kế ngọn lửa BIOBASE BK-FPB", "en": "BIOBASE BK-FPB flame photometer", "zh": "BIOBASE BK-FPB 火焰光度计"}, None),
 ("ixEGCGWKT9Y", {"vi": "Máy đọc ELISA BIOBASE BK-EL10E", "en": "BIOBASE BK-EL10E ELISA microplate reader", "zh": "BIOBASE BK-EL10E 酶标仪"}, "bbg:1096"),
 ("wjj1n4HNTMA", {"vi": "Tủ lạnh phòng thí nghiệm BIOBASE BPR-5V118 (118 lít)", "en": "BIOBASE BPR-5V118 laboratory refrigerator (118 L)", "zh": "BIOBASE BPR-5V118 实验室冷藏箱（118 升）"}, "bbg:56"),
 ("ECK03irdSkg", {"vi": "Nồi hấp tiệt trùng đứng BIOBASE BKQ-B50J", "en": "BIOBASE BKQ-B50J vertical autoclave", "zh": "BIOBASE BKQ-B50J 立式高压灭菌器"}, "bbg:1370"),
 ("z2wpAA-iDfM", {"vi": "Tủ âm sâu −86 °C BIOBASE BDF-86V418T (418 lít)", "en": "BIOBASE BDF-86V418T −86 °C ultra-low freezer (418 L)", "zh": "BIOBASE BDF-86V418T −86 °C 超低温冰箱（418 升）"}, "bbg:774"),
 ("9oOkRO_Oggg", {"vi": "Tủ an toàn sinh học BIOBASE Class II A2 EA2-5F", "en": "BIOBASE Class II A2 biosafety cabinet EA2-5F", "zh": "BIOBASE II级A2型生物安全柜 EA2-5F"}, None),
 ("F1QbEwtMRA8", {"vi": "BIOBASE – Nhà máy sản xuất thiết bị xét nghiệm lâm sàng", "en": "BIOBASE – clinical laboratory equipment factory", "zh": "BIOBASE——临床检验设备生产工厂"}, None),
 ("O057h9fN4g0", {"vi": "BIOBASE – Nhà máy sản xuất thiết bị bảo vệ không khí", "en": "BIOBASE – air protection equipment factory", "zh": "BIOBASE——空气防护设备生产工厂"}, None),
 ("RpLgNE9jphA", {"vi": "BESTLAB – Thiết bị phòng thí nghiệm chính hãng BIOBASE", "en": "BESTLAB – genuine BIOBASE laboratory equipment", "zh": "BESTLAB——BIOBASE 原厂实验室设备"}, None),
]
# Kênh TRAM DRAWELL (thêm 16/12/2026) – mới nhất trước
CHANNEL_DW = "https://www.youtube.com/@TRAMDRAWELL"
VD = [
 ("q_c7yn-zdJE", {"vi": "Máy PCR thời gian thực DRAWELL Accurate96", "en": "DRAWELL Accurate96 real-time PCR system", "zh": "DRAWELL Accurate96 实时荧光定量 PCR 仪"}, "dw:7"),
 ("7V1phO83bs8", {"vi": "Máy đo khúc xạ tự động DRAWELL JH200–JH600", "en": "DRAWELL JH200–JH600 automatic refractometer", "zh": "DRAWELL JH200–JH600 全自动折光仪"}, "dw:538"),
 ("Z9X7Xp2l500", {"vi": "Máy đo pH để bàn DRAWELL PH400F", "en": "DRAWELL PH400F benchtop pH meter", "zh": "DRAWELL PH400F 台式 pH 计"}, "dw:181"),
 ("rGmU5QmX1PM", {"vi": "Cân phân tích 0,1 mg DRAWELL FA-E", "en": "DRAWELL FA-E 0.1 mg analytical balance", "zh": "DRAWELL FA-E 0.1 mg 分析天平"}, "dw:119"),
 ("vvEeThzMKzc", {"vi": "Máy quang phổ UV-Vis hai chùm tia DRAWELL DU-8800", "en": "DRAWELL DU-8800 double-beam UV-Vis spectrophotometer", "zh": "DRAWELL DU-8800 双光束紫外可见分光光度计"}, None),
 ("CSQHwCVejUw", {"vi": "Giới thiệu hãng DRAWELL – Thiết bị phân tích phòng thí nghiệm", "en": "About DRAWELL – laboratory analytical instruments", "zh": "DRAWELL 品牌介绍——实验室分析仪器"}, None),
 ("4hSBDIoIrfo", {"vi": "Nhà máy sắc ký DRAWELL", "en": "DRAWELL chromatography factory", "zh": "DRAWELL 色谱仪工厂"}, None),
 ("iLcpUKVtyyQ", {"vi": "Giới thiệu tập đoàn DRAWELL", "en": "About the DRAWELL group", "zh": "DRAWELL 集团介绍"}, None),
]
UI = {"vi": ("Video", "Video giới thiệu thiết bị BIOBASE và Drawell do Vân Phong thực hiện. Bấm vào video để xem.", "Xem kênh YouTube"),
      "en": ("Videos", "BIOBASE and Drawell equipment videos produced by Van Phong. Click a video to play.", "Visit our YouTube channel"),
      "zh": ("视频", "Van Phong 制作的 BIOBASE 和 Drawell 设备介绍视频。点击即可播放。", "访问 YouTube 频道")}
DW_LEAD = {"vi": "Video thiết bị Drawell do Vân Phong thực hiện. Bấm vào video để xem.",
           "en": "Drawell equipment videos produced by Van Phong. Click a video to play.",
           "zh": "Van Phong 制作的 Drawell 设备介绍视频。点击即可播放。"}
CSS = """.vgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;max-width:1180px;margin:0 auto}
.vcard{background:#fff;border:1px solid #DCE1E6;border-radius:10px;overflow:hidden;cursor:pointer;padding:0;font:inherit;text-align:left;color:inherit;display:flex;flex-direction:column}
.vcard:hover{box-shadow:0 10px 24px rgba(14,47,90,.12)}.vcard .vm{position:relative;aspect-ratio:16/9;background:#000}
.vcard .vm img{width:100%;height:100%;object-fit:cover;display:block}.vcard .vm iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vcard .play{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:52px;height:52px;border-radius:50%;background:rgba(14,47,90,.78);color:#fff;display:grid;place-items:center;font-size:20px;padding-left:4px}
.vcard b{display:block;padding:10px 12px 12px;font-size:14px;line-height:1.45;color:#0E2F5A;font-weight:600}
.vlead{text-align:center;color:#5F6B77;margin:-6px auto 20px;max-width:760px}
.vgh{max-width:1180px;margin:26px auto 12px;font-size:18px;color:#0E2F5A;display:flex;align-items:center;gap:12px;flex-wrap:wrap}.vgh a{font-size:14px;font-weight:600;color:#1E6FD9;text-decoration:none}
@media (max-width:900px){.vgrid{grid-template-columns:1fr 1fr}}@media (max-width:520px){.vgrid{grid-template-columns:1fr}}"""
JS = """<script>document.querySelectorAll('.vcard').forEach(function(c){c.addEventListener('click',function(){var m=c.querySelector('.vm');if(m.querySelector('iframe'))return;m.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+c.dataset.yt+'?autoplay=1" title="'+c.dataset.t+'" allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen" allowfullscreen></iframe>';});});</script>"""

def _cards(lst, lang):
    return "".join(f'<button type="button" class="vcard" data-yt="{i}" data-t="{e(n[lang])}"><span class="vm"><img src="https://i.ytimg.com/vi/{i}/hqdefault.jpg" alt="{e(n[lang])}" loading="lazy"><span class="play">▶</span></span><b>{e(n[lang])}</b></button>' for i, n, _ in lst)

def _group(name, lst, ch, lang):
    return (f'<h3 class="vgh">{name} <a href="{ch}" target="_blank" rel="noopener">▶ {UI[lang][2]}</a></h3>'
            f'<div class="vgrid">{_cards(lst, lang)}</div>')

def block(lang):
    t = UI[lang]
    return (f'<section id="video" style="background:#F0F2F4"><div class="wrap"><style>{CSS}</style><div class="title"><h2>{t[0]}</h2></div>'
            f'<p class="vlead">{t[1]}</p>{_group("Drawell", VD, CHANNEL_DW, lang)}{_group("BIOBASE", V, CHANNEL, lang)}</div></section>{JS}')

def drawell_block(lang):
    """Khối video Drawell cho trang hãng /drawell/."""
    t = UI[lang]
    return (f'<style>{CSS}</style><h2 class="h">{t[0]}</h2><p class="note" style="margin:0 0 12px">{DW_LEAD[lang]}</p>'
            f'<div class="vgrid" style="margin:0 0 14px">{_cards(VD, lang)}</div>'
            f'<p style="margin:0 0 22px"><a class="btn" href="{CHANNEL_DW}" target="_blank" rel="noopener">▶ {t[2]}</a></p>{JS}')

def manual_yt(manual):
    """Ghi video vào manual.json cho sản phẩm tương ứng (không đè video đã có)."""
    ch = False
    for i, n, k in V + VD:
        if k and not manual.get(k, {}).get("yt"):
            manual.setdefault(k, {})["yt"] = {"id": i, "cap": {l: "Video: " + n[l] for l in n}}; ch = True
    return ch

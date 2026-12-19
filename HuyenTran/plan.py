"""Ke hoach dung: Se ra sao neu ban la thi nu cua cong chua Huyen Tran (khuon ngoi thu hai)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "HuyenTran"
FPS = 30
HOOK = ("SẼ RA SAO NẾU BẠN LÀ THỊ NỮ CỦA HUYỀN TRÂN", "VÀ NÀNG SẮP LÊN GIÀN THIÊU?")
KEYS = ["Huyền Trân", "công chúa", "Chiêm Thành", "Champa", "Chế Mân", "Trần Nhân Tông", "Thượng hoàng", "Trần Anh Tông",
        "Trần Đạo Tái", "Trần Khắc Chung", "châu Ô", "châu Lý", "Ô, Lý", "Thuận Châu", "Hóa Châu", "Quảng Trị",
        "Thừa Thiên Huế", "sính lễ", "dải lụa trắng", "dải lụa", "Tư Dung", "Tư Hiền", "Paramecvari", "vương hậu",
        "Đại Việt", "giàn hỏa thiêu", "giàn thiêu", "giàn gỗ", "cọc gỗ", "chiêu hồn", "thuyền nhẹ", "hiệu lệnh",
        "đi ngay", "tư thông", "Đại Việt sử ký", "dã sử", "thần tích", "Trâu Sơn", "Hương Tràng", "Hổ Sơn",
        "Thần Mẫu", "tội chết", "bẫy chết người", "quân cờ", "nước cờ", "anh hùng", "nạn nhân", "Sử chép",
        "Truyền thuyết kể", "Hồ Sơ Lịch Sử", "Nô tỳ đi cùng người"]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, BLUE, GREEN, GREY = (255, 210, 58), (200, 50, 43), (40, 110, 190), (40, 140, 80), (120, 120, 120)
CREAM = (246, 231, 176)


def g_doi_dat(W, H, load):
    im = dark_bg(load, "HT_04", 0.28); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 230, 150, W / 2 + 230, 220], 12, fill=BLUE)
    ct(d, W / 2, 185, "SỬ THẬT · THÁNG 6/1306", F(34, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 300, "SÍNH LỄ ĐỔI MỘT CÔNG CHÚA", F(66), GOLD, 6)
    for x, t1, t2 in ((560, "CHÂU Ô", "→ THUẬN CHÂU"), (1360, "CHÂU LÝ", "→ HÓA CHÂU")):
        d.rounded_rectangle([x - 320, 400, x + 320, 640], 28, fill=(150, 60, 40, 235), outline=(0, 0, 0), width=6)
        ct(d, x, 480, t1, F(84), (255, 255, 255), 5)
        ct(d, x, 580, t2, F(48, "Bold"), GOLD, 4)
    ct(d, W / 2, 520, "+", F(90), GOLD, 6)
    ct(d, W / 2, 740, "Từ bắc Quảng Trị xuống Thừa Thiên Huế ngày nay", F(46, "Bold"), (255, 255, 255), 4)
    ct(d, W / 2, 830, "Công chúa Huyền Trân · khoảng 19 tuổi", F(40, "Bold"), CREAM, 4)
    return im


def g_tranh_cai(W, H, load):
    im = dark_bg(load, "HT_09", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "LỊCH SỬ TRANH CÃI", F(76), GOLD, 6)
    ct(d, W / 2, 240, "Nàng có thật phải lên giàn hỏa thiêu?", F(46, "Bold"), CREAM, 4)
    for x, t1, l1, l2, col in ((540, "SỬ VIỆT CHÉP", "Vua mất, vương hậu", "phải chết theo chồng", RED),
                               (1380, "NGHIÊN CỨU CHAMPA", "Nàng chưa chắc là", "vương hậu đứng đầu", BLUE)):
        d.rounded_rectangle([x - 360, 330, x + 360, 720], 26, fill=(20, 14, 10, 220), outline=col, width=8)
        d.rectangle([x - 352, 338, x + 352, 430], fill=col)
        ct(d, x, 384, t1, F(46), (255, 255, 255), 0)
        ct(d, x, 540, l1, F(48, "Bold"), (255, 255, 255), 4)
        ct(d, x, 620, l2, F(48, "Bold"), (255, 255, 255), 4)
    ct(d, W / 2, 820, "Cứu người, hay rút quân cờ về?", F(54), GOLD, 5)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "HT_14", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 190, W / 2 + 150, 260], 12, fill=RED)
    ct(d, W / 2, 225, "BÌNH LUẬN", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 370, "HUYỀN TRÂN LÀ…", F(88), (255, 255, 255), 6)
    for x, t, s, c in ((540, "ANH HÙNG", "hy sinh vì bờ cõi", GREEN), (1380, "NẠN NHÂN", "không ai hỏi ý nàng", RED)):
        d.rounded_rectangle([x - 330, 500, x + 330, 720], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 580, t, F(76), (255, 255, 255), 0)
        ct(d, x, 670, s, F(36, "Bold"), (255, 240, 220), 0)
    ct(d, W / 2, 610, "hay", F(50, "Bold"), GOLD, 4)
    ct(d, W / 2, 830, "Bạn chọn phe nào? Hãy để lại bình luận", F(44, "Bold"), CREAM, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "HT_14", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Đại Việt sử ký toàn thư (kỷ nhà Trần)",
                           "Các nghiên cứu Champa về vương hậu Paramecvari",
                           "Dã sử, thần tích về công chúa Huyền Trân (chùa Hổ Sơn)",
                           "Vai \"bạn\" – người thị nữ – là nhân vật hư cấu"]):
        d.text((110, 220 + i * 56), "• " + s, font=F(32, "Bold"), fill=CREAM)
    d.rounded_rectangle([1160, 540, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1480, 600, "HỒ SƠ TIẾP THEO", F(30, "Bold"), (212, 169, 58), 0)
    ct(d, 1480, 700, "KHÔNG ĐƯỢC CHỌN", F(54), (255, 255, 255), 0)
    ct(d, 1480, 790, "số phận của mình…", F(44, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(52), fill=CREAM)
    return im


GFX = dict(doi_dat=g_doi_dat, tranh_cai=g_tranh_cai, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST, TT = "HC", "ST", "TT"
TS = "Đại Việt sử ký toàn thư"

PLAN = [
    (0, [S("HT_01"), S("HT_01", 0.22, 0.42, 1.7)]),
    (1, [S("HT_06", lab=HC), S("HT_06", 0.16, 0.45, 1.8)]),
    (2, [S("HT_02", 0.82, 0.45, 1.8, lab=HC), S("HT_02", 0.4, 0.65, 1.6)]),
    (3, [S("HT_02", 0.15, 0.32, 1.8, lab=ST, src=TS, cap="Em gái vua Trần Anh Tông")]),
    (4, [S("HT_03", lab=ST, cap="Năm 1301 · Thượng hoàng thăm Chiêm Thành"), S("HT_03", 0.2, 0.42, 1.8)]),
    (5, [S("HT_03", 0.55, 0.5, 1.8, lab=ST, cap="Vua Chiêm Chế Mân")]),
    (6, [S("HT_02", 0.38, 0.6, 1.5, lab=ST, cap="Chỉ Trần Đạo Tái, Trần Khắc Chung tán thành")]),
    (7, [S("HT_02", 0.4, 0.78, 1.9)]),
    (8, [S("HT_02", 0.85, 0.42, 2.1, lab=HC)]),
    (9, [S("HT_04", lab=ST)]),
    (10, [G("doi_dat")]),
    (11, [S("HT_04", 0.45, 0.6, 1.8, lab=ST), S("HT_04", 0.72, 0.5, 1.7)]),
    (12, [S("HT_05", 0.35, 0.42, 1.9, mode="in")]),
    (13, [S("HT_05", lab=HC), S("HT_05", 0.48, 0.5, 2.0, cap="Dải lụa trắng")]),
    (14, [S("HT_05", 0.35, 0.4, 2.0), S("HT_05", 0.62, 0.45, 1.9)]),
    (15, [S("HT_05", 0.65, 0.6, 1.6)]),
    (16, [S("HT_05", 0.55, 0.5, 1.4), S("HT_01", 0.22, 0.52, 2.0)]),
    (17, [S("HT_05", 0.48, 0.48, 1.7)]),
    (18, [S("HT_06", 0.5, 0.42, 1.7, mode="out")]),
    (19, [S("HT_06", 0.8, 0.6, 1.6, lab=TT, cap="Cửa biển Tư Dung – Tư Hiền?")]),
    (20, [S("HT_07", lab=ST, cap="Vương hậu Paramecvari"), S("HT_07", 0.3, 0.5, 1.8)]),
    (21, [S("HT_07", 0.42, 0.3, 2.0, lab=HC)]),
    (22, [S("HT_07", 0.75, 0.58, 1.7)]),
    (23, [S("HT_07", 0.88, 0.6, 1.9), S("HT_07", 0.12, 0.35, 1.8)]),
    (24, [S("HT_11", 0.25, 0.45, 1.8, mode="in")]),
    (25, [S("HT_11", 0.3, 0.45, 2.0), S("HT_11", 0.48, 0.65, 1.9, lab=HC)]),
    (26, [S("HT_08", mode="in")]),
    (27, [S("HT_08", 0.42, 0.78, 1.7, lab=ST, cap="Tháng 5/1307 · Chế Mân qua đời")]),
    (28, [S("HT_08", 0.3, 0.75, 1.9), S("HT_07", 0.75, 0.55, 1.6)]),
    (29, [S("HT_08", 0.6, 0.45, 1.5, lab=ST, src=TS), S("HT_01", 0.75, 0.55, 1.7, lab=ST)]),
    (30, [S("HT_10", 0.72, 0.62, 1.8)]),
    (31, [S("HT_08", 0.12, 0.42, 2.0, lab=HC)]),
    (32, [S("HT_08", 0.6, 0.3, 1.8, mode="in")]),
    (33, [S("HT_08", 0.62, 0.72, 1.8, mode="out")]),
    (34, [S("HT_08", 0.1, 0.45, 1.6)]),
    (35, [S("HT_01", 0.2, 0.38, 2.0)]),
    (36, [S("HT_11", 0.75, 0.6, 1.8)]),
    (37, [S("HT_09", mode="in")]),
    (38, [G("tranh_cai")]),
    (39, [S("HT_09", 0.32, 0.3, 1.8, cap="Tranh cãi lịch sử")]),
    (40, [S("HT_09", 0.45, 0.6, 1.6)]),
    (41, [S("HT_02", 0.38, 0.72, 1.7)]),
    (42, [S("HT_09", 0.2, 0.75, 1.8)]),
    (43, [S("HT_10", lab=ST, cap="Trần Khắc Chung sang viếng tang")]),
    (44, [S("HT_10", 0.32, 0.72, 1.8), S("HT_10", 0.22, 0.3, 1.8)]),
    (45, [S("HT_10", 0.86, 0.58, 2.0, lab=HC)]),
    (46, [S("HT_10", 0.35, 0.72, 2.0)]),
    (47, [S("HT_11"), S("HT_11", 0.78, 0.65, 1.9)]),
    (48, [S("HT_12", lab=ST, src=TS, cap="Ra bãi biển chiêu hồn vua"), S("HT_12", 0.12, 0.55, 1.8, lab=ST)]),
    (49, [S("HT_12", 0.85, 0.55, 1.8, mode="in")]),
    (50, [S("HT_12", 0.55, 0.6, 1.6)]),
    (51, [S("HT_12", 0.88, 0.55, 2.0)]),
    (52, [S("HT_12", 0.6, 0.65, 1.9)]),
    (53, [S("HT_12", 0.55, 0.75, 1.5)]),
    (54, [S("HT_12", 0.2, 0.3, 1.8, lab=HC, cap="Hiệu lệnh: dải lụa trắng")]),
    (55, [S("HT_12", 0.25, 0.35, 2.1, mode="in")]),
    (56, [S("HT_12", 0.35, 0.65, 2.0, mode="out")]),
    (57, [S("HT_12", 0.58, 0.6, 2.0)]),
    (58, [S("HT_12", 0.35, 0.72, 1.8), S("HT_12", 0.5, 0.6, 1.3)]),
    (59, [S("HT_13", 0.47, 0.6, 1.8, lab=HC)]),
    (60, [S("HT_12", 0.85, 0.55, 1.6)]),
    (61, [S("HT_13", mode="out")]),
    (62, [S("HT_13", 0.6, 0.5, 1.4, lab=ST)]),
    (63, [S("HT_13", 0.3, 0.38, 1.9)]),
    (64, [S("HT_13", 0.32, 0.45, 1.6, lab=ST, src=TS)]),
    (65, [S("HT_13", 0.28, 0.35, 2.0, lab=ST, cap="Lời đồn chưa kiểm chứng")]),
    (66, [S("HT_09", 0.4, 0.55, 1.6)]),
    (67, [S("HT_13", 0.66, 0.4, 1.9, lab=HC)]),
    (68, [S("HT_13", 0.7, 0.35, 2.2)]),
    (69, [S("HT_14", cap="Đại Việt sử ký gần như không ghi thêm")]),
    (70, [S("HT_14", 0.18, 0.42, 1.8, cap="Dã sử · thần tích")]),
    (71, [S("HT_14", 0.16, 0.48, 1.6, cap="Trâu Sơn · pháp danh Hương Tràng"),
          S("HT_14", 0.25, 0.3, 1.8, cap="1311 · am Hổ Sơn"), S("HT_14", 0.5, 0.5, 1.2, cap="Dã sử: mất năm 1340, tôn là Thần Mẫu")]),
    (72, [S("HT_14", 0.2, 0.5, 2.0, cap="Dã sử · chưa được chính sử xác nhận đầy đủ")]),
    (73, [S("HT_14", 0.88, 0.4, 2.0, cap="Châu Ô, châu Lý")]),
    (74, [S("HT_14", 0.6, 0.48, 1.7), S("HT_14", 0.82, 0.78, 2.0)]),
    (75, [S("HT_05", 0.35, 0.45, 1.6), S("HT_04", 0.45, 0.6, 1.5)]),
    (76, [S("HT_02", 0.85, 0.45, 1.8), G("binh_luan")]),
    (79, [G("end", end=True)]),
]

CLIPS = {
    1: dict(a=132.1, b=172.2, head="CÔNG CHÚA HUYỀN TRÂN\nSẮP LÊN GIÀN THIÊU?"),
    9: dict(a=0.0, b=319.9, head="SẼ RA SAO NẾU BẠN LÀ\nTHỊ NỮ CỦA HUYỀN TRÂN?", cta=False, vb="auto", suffix="TikTok_Doc"),
}
FOCUS = {"HT_01": (0.18, 0.4), "HT_02": (0.15, 0.85), "HT_03": (0.2, 0.45), "HT_04": (0.2, 0.72),
         "HT_05": (0.35, 0.62), "HT_06": (0.15, 0.8), "HT_07": (0.28, 0.8), "HT_08": (0.12, 0.6),
         "HT_09": (0.35, 0.5), "HT_10": (0.3, 0.85), "HT_11": (0.25, 0.75), "HT_12": (0.2, 0.85),
         "HT_13": (0.3, 0.7), "HT_14": (0.18, 0.62)}

# Shot ngan duoi 2 giay: khong lia (pan), chi zoom cham.
try:
    _sj = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))["sents"]
    for _k, (_si, _lst) in enumerate(PLAN):
        _t1 = _sj[PLAN[_k + 1][0]]["start"] if _k + 1 < len(PLAN) else _sj[-1]["start"] + 9
        _t0 = 0.0 if _k == 0 else _sj[_si]["start"]
        if (_t1 - _t0) / len(_lst) < 2.0:
            for _j, _s in enumerate(_lst): _s.setdefault("mode", "in" if (_k + _j) % 2 == 0 else "out")
except Exception:
    pass

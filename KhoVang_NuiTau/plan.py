"""Ke hoach dung: Se ra sao neu ban dao kho vang 4.000 tan o nui Tau? (khuon ngoi thu hai)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "KhoVang_NuiTau"
FPS = 30
HOOK = ("SẼ RA SAO NẾU BẠN ĐÀO KHO VÀNG 4.000 TẤN", "VÀ CÓ NGƯỜI ĐÃ ĐÀO TRƯỚC?")
KEYS = ["Yamashita Tomoyuki", "Yamashita", "kho vàng", "bốn nghìn tấn vàng", "bốn nghìn tấn", "tám mươi tư tàu chiến",
        "Thế chiến thứ hai", "quân Nhật", "vịnh Cà Ná", "Cà Ná", "Bình Thuận", "Ninh Thuận", "núi Tàu", "Phước Thể",
        "Tuy Phong", "Philippines", "Marcos", "thợ khóa", "tượng Phật vàng", "hai mươi bốn thỏi vàng", "không có bằng chứng",
        "chưa kho Yamashita nào được xác thực", "lời kể", "Trần Văn Tiệp", "cụ Tiệp", "Lê Văn Bường", "ông Bường",
        "Bình Tuy", "Ngô Đình Diệm", "biến mất", "bí mật", "thế chấp", "bảy trăm triệu đồng", "nhà ngoại cảm",
        "thợ đào thuê", "cửa hầm", "thanh kiếm Nhật", "cưỡng chế", "cày nát", "hố sâu nhất", "Vệt đất còn ẩm",
        "vệt đất ẩm", "Dấu xẻng còn mới", "công ty nước ngoài", "xe cơ giới", "máy đo từ trường", "dải dị thường",
        "chín mươi sáu tuổi", "không gia hạn", "một lạng vàng", "giếng vuông", "lời đồn", "Hàm Nghi",
        "Bạn chọn phe nào?", "Hồ Sơ Lịch Sử"]

NEN = "gio"
NEN_DB = -27
PAUSE_PARA = 0.9
SFX = [(22, -0.2, "whoosh", -18), (31, 0.0, "impact", -16), (43, -0.2, "whoosh", -18), (48, -0.2, "chuong", -19)]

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


def g_truyen_thuyet(W, H, load):
    im = dark_bg(load, "KV_02", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "LỜI KỂ  hay  HỒ SƠ?", F(76), GOLD, 6)
    for x, t1, lines, col in ((540, "TRUYỀN THUYẾT", ["Tướng Yamashita", "84 tàu chiến", "4.000 tấn vàng", "giấu trong núi Tàu"], GREY),
                              (1380, "HỒ SƠ", ["Quân sự Nhật: không có", "Đồng minh: không có", "Chưa ai kiểm chứng", "dù chỉ một lần"], BLUE)):
        d.rounded_rectangle([x - 370, 270, x + 370, 790], 26, fill=(20, 14, 10, 225), outline=col, width=8)
        d.rectangle([x - 362, 278, x + 362, 370], fill=col)
        ct(d, x, 324, t1, F(50), (255, 255, 255), 0)
        for i, ln in enumerate(lines):
            ct(d, x, 450 + i * 95, ln, F(48, "Bold"), GOLD if i == 2 else (255, 255, 255), 4)
    return im


def g_dong_thoi_gian(W, H, load):
    im = dark_bg(load, "KV_14", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "HƠN 20 NĂM ĐÀO NÚI TÀU", F(72), GOLD, 6)
    y = 500; d.line([(200, y), (1720, y)], fill=CREAM, width=8)
    pts = [("1993", "Cấp phép", "thăm dò"), ("2003", "Cưỡng chế", "dừng đào"), ("2010", "Dải dị thường", "5m × 100m"),
           ("2015", "Không gia hạn", "0 lạng vàng")]
    for i, (a, b, c) in enumerate(pts):
        x = 300 + i * 440
        d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=GOLD if i < 3 else RED, outline=(0, 0, 0), width=4)
        ct(d, x, y - 95, a, F(64), (255, 255, 255), 5)
        ct(d, x, y + 95, b, F(46), GOLD if i < 3 else (255, 120, 110), 5)
        ct(d, x, y + 165, c, F(38, "Bold"), (255, 255, 255), 4)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "KV_16", 0.34); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 190, W / 2 + 150, 260], 12, fill=RED)
    ct(d, W / 2, 225, "BÌNH LUẬN", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 370, "KHO VÀNG NÚI TÀU…", F(84), (255, 255, 255), 6)
    for x, t, s, c in ((540, "BỊ LẤY MẤT", "có thật, đã bị đào đi", (180, 120, 20)), (1380, "CHƯA TỪNG CÓ", "chỉ là lời đồn", BLUE)):
        d.rounded_rectangle([x - 330, 500, x + 330, 720], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 580, t, F(68), (255, 255, 255), 0)
        ct(d, x, 670, s, F(36, "Bold"), (255, 240, 220), 0)
    ct(d, W / 2, 610, "hay", F(50, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "KV_16", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Báo chí Việt Nam về cuộc thăm dò núi Tàu (1993–2015)",
                           "Tư liệu về truyền thuyết vàng Yamashita và vụ kiện năm 1971",
                           "Chưa có hồ sơ quân sự nào xác nhận kho vàng ở núi Tàu",
                           "Vai \"bạn\" – người thợ đào thuê – là nhân vật hư cấu"]):
        d.text((110, 220 + i * 56), "• " + s, font=F(32, "Bold"), fill=CREAM)
    d.rounded_rectangle([1160, 540, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1480, 600, "HỒ SƠ TIẾP THEO", F(30, "Bold"), (212, 169, 58), 0)
    ct(d, 1480, 700, "KHO BÁU HÀM NGHI", F(52), (255, 255, 255), 0)
    ct(d, 1480, 790, "năm 1885 · có thật", F(44, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(52), fill=CREAM)
    return im


GFX = dict(truyen_thuyet=g_truyen_thuyet, dong_thoi_gian=g_dong_thoi_gian, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST, TT = "HC", "ST", "TT"

PLAN = [
    (0, [S("KV_01"), S("KV_01", 0.27, 0.32, 1.9)]),
    (1, [S("KV_08", 0.22, 0.5, 1.8, lab=HC)]),
    (2, [S("KV_02", lab=TT, cap="Lời kể · cuối Thế chiến thứ hai")]),
    (3, [S("KV_02", 0.22, 0.4, 1.8, lab=TT, cap="84 tàu chiến · vịnh Cà Ná"), S("KV_02", 0.82, 0.3, 1.8)]),
    (4, [S("KV_02", 0.6, 0.75, 1.9, lab=TT, cap="Núi Tàu · Phước Thể · Tuy Phong"), S("KV_02", 0.2, 0.62, 1.7)]),
    (5, [S("KV_03")]),
    (6, [S("KV_03", 0.4, 0.68, 1.8)]),
    (7, [G("truyen_thuyet")]),
    (8, [S("KV_03", 0.62, 0.55, 1.9)]),
    (9, [S("KV_04", lab=TT, cap="Gốc lời đồn: Philippines")]),
    (10, [S("KV_04", 0.3, 0.42, 1.8, lab=TT), S("KV_04", 0.8, 0.42, 1.8)]),
    (11, [S("KV_04", 0.4, 0.55, 1.5, lab=ST)]),
    (12, [S("KV_04", 0.6, 0.66, 2.0, lab=ST, cap="Năm 1971 · tượng Phật vàng"), S("KV_05", 0.2, 0.53, 2.5)]),
    (13, [S("KV_05", 0.42, 0.62, 2.2, lab=ST, cap="Vụ kiện kéo dài hàng chục năm"), S("KV_05", 0.75, 0.6, 2.0)]),
    (14, [S("KV_03", 0.35, 0.6, 1.5, lab=ST, cap="Chưa kho Yamashita nào được xác thực")]),
    (15, [S("KV_02", 0.55, 0.5, 1.3, cap="Không bằng chứng nối Yamashita với núi Tàu")]),
    (16, [S("KV_15", 0.45, 0.22, 2.0)]),
    (17, [S("CHAR_ONG_CU", 0.86, 0.42, 1.8, lab=ST, cap="Cụ Trần Văn Tiệp")]),
    (18, [S("KV_06", cap="Lời cụ Tiệp kể"), S("KV_06", 0.75, 0.42, 1.9)]),
    (19, [S("KV_06", 0.55, 0.68, 1.8, cap="Ông Lê Văn Bường · tỉnh trưởng Bình Tuy")]),
    (20, [S("KV_07", lab=ST, cap="Tháng 11/1963"), S("KV_07", 0.25, 0.6, 1.9)]),
    (21, [S("KV_07", 0.75, 0.45, 1.8)]),
    (22, [S("KV_08", lab=ST, cap="Năm 1993 · cấp phép thăm dò")]),
    (23, [S("KV_08", 0.25, 0.3, 1.8, lab=ST, cap="Thế chấp nhà · vay 700 triệu đồng"), S("KV_08", 0.85, 0.55, 1.9)]),
    (24, [S("KV_08", 0.45, 0.7, 2.0, lab=HC)]),
    (25, [S("KV_09"), S("KV_09", 0.6, 0.35, 1.8)]),
    (26, [S("KV_09", 0.3, 0.62, 1.9, lab=HC)]),
    (27, [S("KV_08", 0.22, 0.55, 1.9)]),
    (28, [S("KV_10", 0.3, 0.5, 1.6, lab=ST)]),
    (29, [S("KV_10", 0.15, 0.4, 1.9, cap="Thanh kiếm Nhật gỉ sét"), S("KV_10", 0.38, 0.45, 1.9)]),
    (30, [S("KV_10", 0.3, 0.6, 1.5)]),
    (31, [S("KV_10", 0.65, 0.3, 1.8)]),
    (32, [S("KV_03", 0.65, 0.45, 1.9)]),
    (33, [S("KV_10", 0.8, 0.6, 1.8, lab=ST, cap="Năm 2003 · cưỡng chế")]),
    (34, [S("KV_10", 0.75, 0.45, 1.3)]),
    (35, [S("KV_11", lab=HC)]),
    (36, [S("KV_11", 0.22, 0.45, 1.9, lab=HC)]),
    (37, [S("KV_11", 0.3, 0.82, 2.0)]),
    (38, [S("KV_11", 0.45, 0.78, 2.0)]),
    (39, [S("KV_11", 0.55, 0.45, 1.8)]),
    (40, [S("KV_01", 0.27, 0.3, 1.8, lab=HC)]),
    (41, [S("KV_12")]),
    (42, [S("KV_12", 0.65, 0.78, 1.9, lab=ST, cap="Theo cụ Tiệp báo lên"), S("KV_12", 0.22, 0.42, 1.9)]),
    (43, [S("KV_13", lab=ST)]),
    (44, [S("KV_13", 0.6, 0.62, 1.9, lab=ST, cap="Năm 2010 · dải dị thường 5m × 100m")]),
    (45, [S("KV_13", 0.32, 0.6, 1.8, cap="96 tuổi · lại khoan, lại đào"), S("KV_14", 0.75, 0.45, 1.5)]),
    (46, [S("KV_14", lab=ST, cap="Tháng 3/2015 · không gia hạn")]),
    (47, [G("dong_thoi_gian")]),
    (48, [S("KV_14", 0.2, 0.55, 1.9)]),
    (49, [S("KV_14", 0.5, 0.5, 1.3, mode="out"), S("CHAR_ONG_CU", 0.86, 0.42, 1.6)]),
    (50, [S("KV_15")]),
    (51, [S("KV_15", 0.25, 0.62, 1.8, lab=ST, cap="Giếng vuông giữa đồi cát"), S("KV_15", 0.6, 0.5, 1.8)]),
    (52, [S("KV_15", 0.5, 0.22, 1.6)]),
    (53, [S("KV_16", lab=HC)]),
    (54, [S("KV_16", 0.25, 0.45, 1.9), S("KV_16", 0.68, 0.8, 1.9)]),
    (55, [S("KV_16", 0.75, 0.4, 1.6)]),
    (56, [S("KV_02", 0.55, 0.5, 1.3), S("KV_16", 0.5, 0.5, 1.2, mode="out")]),
    (57, [G("binh_luan")]),
    (59, [G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    a = max(0.0, s[0]["start"] - 0.15)
    b = min(s[8]["end"] + 0.45, s[9]["start"] - 0.1)
    if b - a > 45.0:
        b = min(s[7]["end"] + 0.45, s[8]["start"] - 0.1)
    return {
        1: dict(a=round(a, 2), b=round(b, 2), head="4.000 TẤN VÀNG NHẬT\nGIẤU TRONG NÚI TÀU?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="SẼ RA SAO NẾU BẠN\nĐÀO KHO VÀNG 4.000 TẤN?", cta=False, vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {"KV_01": (0.26, 0.45), "KV_02": (0.3, 0.7), "KV_03": (0.2, 0.6), "KV_04": (0.3, 0.62), "KV_05": (0.66, 0.8),
         "KV_06": (0.4, 0.75), "KV_07": (0.25, 0.75), "KV_08": (0.2, 0.8), "KV_09": (0.3, 0.6), "KV_10": (0.2, 0.85),
         "KV_11": (0.2, 0.55), "KV_12": (0.2, 0.7), "KV_13": (0.3, 0.6), "KV_14": (0.2, 0.75), "KV_15": (0.2, 0.6),
         "KV_16": (0.25, 0.7), "CHAR_ONG_CU": (0.84, 0.86), "CHAR_BAN": (0.2, 0.5)}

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

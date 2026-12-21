"""Ke hoach dung: Yet Kieu - nguoi duc thuyen khong co trong su (kieu tai lieu, tach SU THAT / TRUYEN THUYET)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "YetKieu"
FPS = 30
HOOK = ("ĐỤC CHÌM 30 THUYỀN GIẶC TRONG MỘT ĐÊM", "SỬ KHÔNG GHI MỘT CHỮ?")
KEYS = ["Yết Kiêu", "Dã Tượng", "Hưng Đạo Vương", "Trần Quốc Tuấn", "Đại Việt sử ký toàn thư", "Đức Thánh Trần", "Đại Vương",
        "quân Nguyên", "hạm đội Nguyên", "Bãi Tân", "Hạ Bì", "Gia Lộc", "Hải Dương", "Hải Phòng", "Phạm Hữu Thế",
        "sông Quát", "Đền Quát", "nhà Trần", "30 thuyền giặc", "ba mươi thuyền", "không hề được sử sách ghi", "người thật trong sử",
        "truyền thuyết", "chính sử", "chim hồng hộc", "sáu trụ cánh", "hai trụ cánh", "nhất định không dời thuyền", "mối thù nhà",
        "hai con trâu trắng", "lông trâu thần", "rái cá", "đục thuyền", "dùi sắt", "đục thủng", "nhét giẻ", "giật dây",
        "thuyền chìm", "giăng lưới", "rất nhiều", "hạng kém", "lặn mất", "khả thi", "gần như không thể", "hoàn toàn có thể",
        "đội lính thủy", "gia nô", "phong thánh", "thủy thần", "sử ghi công", "dân trả ơn", "thần thánh hóa",
        "Người thật", "Chọn một phe"]

NEN = "song"
NEN_DB = -27
PAUSE_PARA = 0.9
SFX = [(2, -0.2, "whoosh", -18), (14, -0.2, "chuong", -19), (35, -0.2, "whoosh", -18), (43, 0.0, "impact", -17), (50, -0.2, "whoosh", -18)]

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
WHITE = (255, 255, 255)


def two_cards(d, cards, y0=250, y1=790):
    for x, t1, lines, col, hi in cards:
        d.rounded_rectangle([x - 390, y0, x + 390, y1], 26, fill=(20, 14, 10, 225), outline=col, width=8)
        d.rectangle([x - 382, y0 + 8, x + 382, y0 + 100], fill=col)
        ct(d, x, y0 + 54, t1, F(50), WHITE, 0)
        for i, ln in enumerate(lines):
            ct(d, x, y0 + 175 + i * 95, ln, F(46, "Bold"), GOLD if i == hi else WHITE, 4)


def g_canh(W, H, load):
    im = Image.fromarray(load("YK_06")).filter(ImageFilter.GaussianBlur(3))
    im = ImageEnhance.Brightness(im).enhance(0.42).convert("RGBA"); d = ImageDraw.Draw(im)
    ct(d, W / 2, 190, "HƯNG ĐẠO VƯƠNG NÓI", F(44, "Bold"), CREAM, 4)
    ct(d, W / 2, 350, "“Chim hồng hộc muốn bay cao", F(72), WHITE, 6)
    ct(d, W / 2, 460, "phải nhờ SÁU TRỤ CÁNH”", F(84), GOLD, 7)
    d.line([(W / 2 - 220, 560), (W / 2 + 220, 560)], fill=GOLD, width=5)
    ct(d, W / 2, 640, "Bãi Tân · năm 1285", F(46, "Bold"), WHITE, 4)
    return im


def g_kha_thi(W, H, load):
    im = dark_bg(load, "YK_13", 0.38); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "ĐỤC 30 THUYỀN MỘT ĐÊM?", F(76), GOLD, 6)
    two_cards(d, [(510, "MỘT NGƯỜI", ["30 thuyền", "mỗi thuyền 20 lỗ", "= 600 lỗ một đêm", "GẦN NHƯ KHÔNG THỂ"], RED, 3),
                  (1410, "MỘT ĐỘI LÍNH LẶN", ["mỗi người vài thuyền", "đục ít lỗ hơn", "thuyền lương sát bờ", "HOÀN TOÀN CÓ THỂ"], GREEN, 3)])
    return im


def g_doi_chieu(W, H, load):
    im = dark_bg(load, "YK_02", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "NGƯỜI THẬT, VIỆC THẬT TỚI ĐÂU?", F(72), GOLD, 6)
    two_cards(d, [(510, "SỬ THẬT", ["Người hầu thân tín", "Giữ thuyền ở Bãi Tân", "năm 1285", "Được Vương khen"], BLUE, 1),
                  (1410, "TRUYỀN THUYẾT", ["Đục thuyền giặc", "Lông trâu thần", "Lặn nhiều ngày", "không thở"], GREY, 0)])
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "YK_14", 0.36); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 190, W / 2 + 150, 260], 12, fill=RED)
    ct(d, W / 2, 225, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 370, "THEO BẠN, YẾT KIÊU LÀ…", F(84), WHITE, 6)
    for x, t, s, c in ((490, "KỲ TÀI CÓ THẬT", "bị thổi thành thủy thần", BLUE), (1430, "DÂN PHONG THÁNH", "vì triều đình không phong quan", (180, 100, 20))):
        d.rounded_rectangle([x - 400, 500, x + 400, 720], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 580, t, F(66), WHITE, 0)
        ct(d, x, 670, s, F(38, "Bold"), (255, 240, 220), 0)
    ct(d, W / 2, 610, "hay", F(50, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "YK_14", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Đại Việt sử ký toàn thư: Yết Kiêu giữ thuyền ở Bãi Tân, năm 1285",
                           "Truyền thuyết dân gian ở Hạ Bì và đền Quát",
                           "Việc đục thuyền, lông trâu thần: truyền thuyết, không có trong chính sử"]):
        d.text((110, 220 + i * 60), "• " + s, font=F(34, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 520, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 590, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 690, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 790, "Bạn chọn phe nào?", F(44, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(canh=g_canh, kha_thi=g_kha_thi, doi_chieu=g_doi_chieu, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
ST, TT = "ST", "TT"
TOAN = "Đại Việt sử ký toàn thư"

# Khung toan canh (z=1): cx chi co tac dung o ban doc (dat dung chu the).
PLAN = [
    (0, [S("YK_01", 0.53), S("YK_01", 0.6, 0.5, 1.8)]),
    (1, [S("CHAR_YET_KIEU", 0.715, 0.2, 2.1)]),
    (2, [S("YK_02", 0.35)]),
    (3, [S("YK_02", 0.35, 0.75, 1.8, cap="Người thật trong sử"), S("YK_02", 0.82, 0.68, 1.9, cap="Kỳ tài trong truyền thuyết")]),
    (4, [S("YK_02", 0.7, 0.35, 1.5)]),
    (5, [S("YK_02", 0.3, 0.8, 1.5, lab=ST)]),
    (6, [S("YK_03", 0.6, 0.6, 1.7, lab=ST, src=TOAN)]),
    (7, [S("YK_03", 0.36, lab=ST, cap="Người hầu thân tín của Hưng Đạo Vương"), S("YK_03", 0.66, 0.66, 2.0)]),
    (8, [S("YK_04", 0.3, 0.3, 1.5, lab=ST, cap="Năm 1285 · quân Nguyên sang lần hai"), S("YK_05", 0.27, 0.45, 1.9, lab=ST, cap="Yết Kiêu giữ thuyền ở Bãi Tân"),
         S("YK_04", 0.76, 0.6, 1.9, lab=ST, cap="Dã Tượng hộ vệ chủ tướng")]),
    (9, [S("YK_04", 0.68, lab=ST), S("YK_04", 0.35, 0.68, 1.9)]),
    (10, [S("CHAR_DA_TUONG", 0.72, 0.24, 1.9, lab=ST, cap="Dã Tượng")]),
    (11, [S("YK_05", 0.27, 0.42, 2.1, lab=ST, src=TOAN)]),
    (12, [S("YK_05", 0.27, lab=ST, cap="Bãi Tân · một con thuyền đứng đợi"), S("YK_05", 0.83, 0.42, 1.8)]),
    (13, [S("YK_06", 0.3, 0.45, 1.6, lab=ST)]),
    (14, [G("canh"), S("YK_06", 0.72, 0.25, 1.4)]),
    (15, [S("YK_05", 0.27, 0.5, 1.5, lab=ST, cap="Yết Kiêu trong chính sử")]),
    (16, [S("YK_10", 0.45, 0.5, 1.4), S("YK_05", 0.27, 0.45, 1.8)]),
    (17, [S("YK_07", 0.3, lab=ST, cap="Khuyên bỏ mối thù nhà để cứu nước"), S("YK_07", 0.7, 0.4, 1.8), S("YK_07", 0.34, 0.45, 1.9, cap="Dã Tượng · dân gian kể giỏi thuần voi")]),
    (18, [S("YK_03", 0.55, 0.62, 2.1), S("CHAR_DA_TUONG", 0.72, 0.3, 1.5), S("YK_07", 0.25, 0.55, 1.6, cap="Thân phận thấp nhất bên cạnh vương hầu")]),
    (19, [S("YK_06", 0.3)]),
    (20, [S("YK_02", 0.12, 0.45, 1.8)]),
    (21, [S("YK_08", 0.35, 0.4, 1.3, lab=TT, cap="Truyền thuyết Hạ Bì"), S("YK_08", 0.14, 0.5, 1.7, lab=TT, cap="Tên Phạm Hữu Thế · nhà chài lưới"),
          S("YK_08", 0.35, 0.52, 2.0)]),
    (22, [S("YK_08", 0.65, lab=TT), S("YK_08", 0.65, 0.6, 1.9)]),
    (23, [S("YK_09", 0.17, 0.27, 2.1, lab=TT, cap="Mấy sợi lông trâu thần")]),
    (24, [S("YK_11", 0.42, 0.75, 1.9, lab=TT), S("YK_10", 0.4, 0.42, 1.7)]),
    (25, [S("YK_09", 0.85, 0.22, 2.1, cap="Đền Quát · Hạ Bì"), S("YK_09", 0.85, 0.37, 2.8)]),
    (26, [S("YK_01", 0.35, 0.35, 1.5)]),
    (28, [S("YK_10", 0.4, lab=TT, cap="Dân gian kể"), S("YK_10", 0.48, 0.45, 2.0, lab=TT, cap="Dùi sắt · nút giẻ · dây buộc"), S("YK_10", 0.78, 0.28, 1.8)]),
    (29, [S("YK_01", 0.7, 0.28, 1.6, lab=TT, cap="Hơn 20 lỗ một thuyền · 30 thuyền một đêm")]),
    (30, [S("YK_11", 0.6, 0.78, 1.9, lab=TT), S("YK_11", 0.75)]),
    (31, [S("YK_12", 0.42, 0.4, 1.4, lab=TT), S("YK_12", 0.2, 0.5, 1.8)]),
    (32, [S("YK_12", 0.22, 0.6, 2.1)]),
    (33, [S("YK_12", 0.24, 0.55, 1.6, lab=TT, cap="“Tôi chỉ là hạng kém nên mới bị bắt”"), S("YK_13", 0.36, 0.75, 1.8)]),
    (34, [S("YK_12", 0.72, 0.62, 1.8, lab=TT), S("YK_01", 0.5, 0.62, 1.6)]),
    (35, [S("YK_11", 0.75, 0.3, 1.7)]),
    (36, [S("YK_10", 0.42, 0.4, 1.4)]),
    (37, [S("YK_10", 0.52, 0.35, 2.1, cap="Đục đáy thuyền gỗ: làm được")]),
    (38, [S("YK_13", 0.72, 0.42, 1.8, cap="Khoan, trám, sửa bằng dùi và giẻ tẩm dầu"), S("CHAR_YET_KIEU", 0.86, 0.22, 2.3)]),
    (39, [S("YK_01", 0.5, 0.5, 1.3, cap="Trong đêm · nước lạnh · không tiếng động"), S("YK_01", 0.72, 0.2, 2.0), S("YK_04", 0.3, 0.3, 1.8)]),
    (40, [G("kha_thi")]),
    (41, [S("YK_13", 0.36, cap="Một đội lính thủy giỏi lặn"), S("YK_13", 0.72, 0.45, 1.7, cap="Thuyền lương neo sát bờ")]),
    (42, [S("YK_13", 0.3, 0.8, 1.9)]),
    (43, [S("CHAR_YET_KIEU", 0.715, 0.2, 2.0)]),
    (44, [S("YK_14", 0.24)]),
    (45, [S("YK_07", 0.25, 0.5, 1.8), S("YK_03", 0.62, 0.55, 1.5)]),
    (46, [S("YK_14", 0.15, 0.65, 1.8), S("YK_11", 0.42, 0.75, 1.6), S("YK_12", 0.36, 0.35, 1.5)]),
    (47, [S("YK_07", 0.7, 0.38, 1.7), S("YK_14", 0.27, 0.27, 1.9)]),
    (48, [S("YK_14", 0.3, 0.55, 1.5)]),
    (50, [G("doi_chieu")]),
    (52, [S("YK_05", 0.27, 0.4, 1.4, lab=ST, cap="Giữ thuyền ở Bãi Tân · năm 1285"), S("YK_06", 0.3, 0.48, 1.7, lab=ST)]),
    (53, [S("YK_10", 0.42, 0.42, 1.6, lab=TT, cap="Đục thuyền: không có trong chính sử"), S("YK_09", 0.85, 0.37, 2.8), S("YK_13", 0.36, 0.72, 1.5)]),
    (55, [S("YK_08", 0.65, 0.55, 1.5, lab=TT, cap="Phần thần thánh hóa")]),
    (56, [S("YK_14", 0.85, 0.6, 1.5), G("binh_luan"), G("binh_luan", mode="out")]),
    (57, [G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    a = s[28]["start"] - 0.12
    b = min(s[36]["end"] + 0.45, s[37]["start"] - 0.05)
    return {
        1: dict(a=round(a, 2), b=round(b, 2), head="MỘT NGƯỜI ĐỤC CHÌM\n30 THUYỀN MỘT ĐÊM?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="YẾT KIÊU ĐỤC 30 THUYỀN\nSỬ KHÔNG GHI MỘT CHỮ?", cta=False, vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {"YK_01": (0.35, 0.68), "YK_02": (0.2, 0.8), "YK_03": (0.36, 0.66), "YK_04": (0.3, 0.72), "YK_05": (0.27, 0.8),
         "YK_06": (0.3, 0.72), "YK_07": (0.25, 0.7), "YK_08": (0.2, 0.65), "YK_09": (0.2, 0.83), "YK_10": (0.4, 0.72),
         "YK_11": (0.42, 0.72), "YK_12": (0.23, 0.72), "YK_13": (0.3, 0.72), "YK_14": (0.2, 0.83)}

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

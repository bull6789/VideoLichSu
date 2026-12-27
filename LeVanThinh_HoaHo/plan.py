"""Ke hoach dung: Se ra sao neu ban quang luoi bat ho, keo len lai la Thai su Le Van Thinh? (khuon ngoi thu hai)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "LeVanThinh_HoaHo"
FPS = 30
HOOK = ("SẼ RA SAO NẾU BẠN QUĂNG LƯỚI BẮT HỔ", "KÉO LÊN LẠI LÀ THÁI SƯ?")
KEYS = ["Lê Văn Thịnh", "Mục Thận", "Lý Nhân Tông", "Hồ Tây", "Dâm Đàm", "Thái sư", "triều Lý", "nhà Lý", "nhà Tống",
        "Đại Lý", "Thao Giang", "Đại Việt sử lược", "Việt điện u linh", "Đại Việt sử ký toàn thư", "Trích Sài",
        "Đông Cứu", "Gia Bình", "Bắc Ninh", "khoa thi Nho học đầu tiên", "đỗ đầu", "thầy dạy vua", "sáu huyện, ba động",
        "con hổ", "một con hổ", "hổ", "hóa thành hổ", "hóa hổ", "tấm lưới", "lưới", "sương mù", "mưu phản", "giết vua",
        "phép thuật", "phạm thượng", "mất đầu", "túi bạc", "gật đầu", "bí mật", "hư cấu", "Sử chép", "Có ý kiến cho rằng",
        "thờ làm thần", "đền thờ", "sự thật", "quyền thần", "dựng chuyện", "1075", "1084", "1096", "chết lặng",
        "cứu vua", "đày", "ruộng đất", "bốn trăm năm", "quan chế", "biến mất", "Nho học"]

NEN = "song"
NEN_DB = -27
PAUSE_PARA = 0.9
PAUSE = {}
SFX = [(4, -0.2, "whoosh", -18), (11, 0.0, "impact", -17), (13, 0.3, "impact", -16), (25, -0.2, "whoosh", -18),
       (46, 0.0, "impact", -18), (56, 0.0, "whoosh", -19)]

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


def g_moc(W, H, load):
    im = dark_bg(load, "LVT_07", 0.25); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "LÊ VĂN THỊNH: TỪ ĐỈNH CAO ĐẾN TẤM LƯỚI", F(56), GOLD, 6)
    y = 500; d.line([(220, y), (1700, y)], fill=CREAM, width=8)
    pts = [("1075", "Đỗ đầu", "khoa thi Nho học đầu tiên"), ("1084", "Sáu huyện, ba động", "buộc nhà Tống trả lại"),
           ("1096", "Hồ Tây", "bị bắt trong lưới")]
    for i, (a, b, c) in enumerate(pts):
        x = 380 + i * 580
        col = RED if i == 2 else GOLD
        d.ellipse([x - 30, y - 30, x + 30, y + 30], fill=col, outline=(0, 0, 0), width=4)
        ct(d, x, y - 100, a, F(76), WHITE, 6)
        ct(d, x, y + 100, b, F(50 if len(b) < 12 else 42), col, 5)
        ct(d, x, y + 170, c, F(34, "Bold"), WHITE, 4)
    ct(d, W / 2, 870, "Thầy dạy vua · Thái sư · quyền chỉ dưới một người", F(46, "Bold"), CREAM, 4)
    return im


def g_sach(W, H, load):
    im = dark_bg(load, "LVT_12", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "CON HỔ XUẤT HIỆN TỪ ĐÂU?", F(68), GOLD, 6)
    rows = [("Đại Việt sử lược", "bộ sử còn lại sớm nhất", "KHÔNG CÓ HỔ", GREEN),
            ("Việt điện u linh", "đời Trần · chuyện thần linh", "CÓ HỔ", (190, 110, 30)),
            ("Đại Việt sử ký toàn thư", "gần 400 năm sau vụ án", "CÓ HỔ", RED)]
    for i, (a, b, c, col) in enumerate(rows):
        x = 360 + i * 600
        d.rounded_rectangle([x - 270, 260, x + 270, 700], 28, fill=(20, 14, 10, 225), outline=col, width=8)
        ct(d, x, 340, a, F(44 if len(a) < 18 else 36), WHITE, 4)
        ct(d, x, 420, b, F(30, "Bold"), CREAM, 0)
        d.rounded_rectangle([x - 220, 520, x + 220, 640], 24, fill=col)
        ct(d, x, 580, c, F(52 if len(c) < 8 else 44), WHITE, 0)
        if i < 2: ct(d, x + 300, 480, "→", F(70), GOLD, 4)
    ct(d, W / 2, 830, "Càng cách xa năm 1096, câu chuyện càng có thêm phép thuật", F(44, "Bold"), GOLD, 5)
    return im


def g_than(W, H, load):
    im = dark_bg(load, "LVT_14", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "KẺ BẮT VÀ NGƯỜI BỊ BẮT", F(72), WHITE, 6)
    ct(d, W / 2, 230, "CẢ HAI CÙNG THÀNH THẦN", F(72), GOLD, 6)
    for x, t1, t2, col in ((520, "LÊ VĂN THỊNH", "Đông Cứu · Gia Bình · Bắc Ninh", RED),
                           (1400, "MỤC THẬN", "làng ven Hồ Tây", BLUE)):
        d.rounded_rectangle([x - 360, 380, x + 360, 620], 28, fill=col + (235,), outline=(0, 0, 0), width=6)
        ct(d, x, 460, t1, F(60), WHITE, 4)
        ct(d, x, 560, t2, F(34, "Bold"), CREAM, 0)
    ct(d, W / 2, 500, "&", F(70), GOLD, 5)
    ct(d, W / 2, 800, "Chỉ có sự thật là không ai thờ.", F(56), WHITE, 6)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "LVT_16", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 110, W / 2 + 150, 180], 12, fill=RED)
    ct(d, W / 2, 145, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 265, "LÊ VĂN THỊNH…", F(62), WHITE, 6)
    for x, t, c in ((520, "MƯU PHẢN THẬT", RED), (1400, "BỊ DỰNG CHUYỆN", BLUE)):
        d.rounded_rectangle([x - 360, 350, x + 360, 490], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 420, t, F(54), WHITE, 0)
    ct(d, W / 2, 420, "hay", F(48, "Bold"), GOLD, 4)
    ct(d, W / 2, 630, "NẾU LÀ BẠN TỐI HÔM ẤY?", F(62), WHITE, 6)
    for x, t, c in ((560, "NHẬN TÚI BẠC", (170, 110, 40)), (1360, "NÓI SỰ THẬT", GREEN)):
        d.rounded_rectangle([x - 320, 710, x + 320, 850], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 780, t, F(54), WHITE, 0)
    ct(d, W / 2, 780, "hay", F(44, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "LVT_15", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Đại Việt sử lược", "Việt điện u linh (đời Trần)", "Đại Việt sử ký toàn thư",
                           "Vai \"bạn\", túi bạc và viên quan đến nhà là chi tiết hư cấu"]):
        d.text((110, 220 + i * 60), "• " + s, font=F(34, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 520, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 590, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 690, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 790, "Bạn có nói đã thấy hổ?", F(40, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(moc=g_moc, sach=g_sach, than=g_than, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST, TT = "HC", "ST", "TT"
CT_ = "CHAR_LE_VAN_THINH"
TT_SRC = "Đại Việt sử ký toàn thư"

PLAN = [
    (0, [S("LVT_01"), S("LVT_01", 0.75, 0.35, 1.8)]),
    (1, [S("LVT_02", lab=HC, cap="Năm 1096 · hồ Dâm Đàm, nay là Hồ Tây"), S("LVT_02", 0.65, 0.6, 1.9, lab=HC)]),
    (2, [S("LVT_02", 0.27, 0.6, 1.8, cap="Vua Lý Nhân Tông")]),
    (3, [S("LVT_01", 0.3, 0.5, 1.8, lab=HC)]),
    (4, [S("LVT_03")]),
    (5, [S("LVT_03", 0.3, 0.4, 1.9, lab=HC)]),
    (6, [S("LVT_03", 0.7, 0.55, 2.0)]),
    (7, [S("LVT_04", 0.38, 0.6, 1.7)]),
    (8, [S("LVT_04", 0.5, 0.5, 1.1)]),
    (9, [S("LVT_04", 0.73, 0.32, 1.9, lab=ST, src=TT_SRC)]),
    (10, [S("LVT_05", 0.25, 0.35, 1.9, lab=HC)]),
    (11, [S("LVT_05")]),
    (12, [S("LVT_05", 0.5, 0.62, 1.8)]),
    (13, [S("LVT_05", 0.47, 0.65, 2.2, cap="Thái sư Lê Văn Thịnh")]),
    (14, [S("LVT_06", 0.22, 0.6, 1.8, lab=HC)]),
    (15, [S("LVT_06")]),
    (16, [S("LVT_06", 0.7, 0.4, 1.8, lab=HC, cap="Mưu phản: bạn là người cứu vua")]),
    (17, [S("LVT_06", 0.2, 0.55, 2.2, lab=HC, cap="Hiểu lầm: bạn phạm thượng")]),
    (18, [S("LVT_08", 0.27, 0.35, 2.3)]),
    (19, [S("LVT_07", 0.25, 0.6, 1.8, lab=ST, cap="Năm 1075 · khoa thi Nho học đầu tiên"), G("moc")]),
    (20, [S("LVT_07", 0.7, 0.55, 1.8, lab=ST, cap="Thầy dạy vua Lý Nhân Tông")]),
    (21, [S("LVT_08", lab=ST, cap="Năm 1084 · bàn việc cương giới"), S("LVT_08", 0.78, 0.4, 1.8, lab=ST),
          S("LVT_08", 0.6, 0.6, 1.8, cap="Nhà Tống trả lại sáu huyện, ba động")]),
    (22, [S("LVT_13", 0.62, 0.45, 2.0, lab=ST, cap="Thái sư · quyền chỉ dưới một người")]),
    (23, [S("LVT_09"), S("LVT_09", 0.5, 0.75, 1.9)]),
    (24, [S("LVT_09", 0.45, 0.72, 1.4)]),
    (25, [S("LVT_10")]),
    (26, [S("LVT_10", 0.25, 0.55, 1.8, lab=ST, src=TT_SRC, cap="Gia nô gốc nước Đại Lý"),
          S("LVT_04", 0.73, 0.32, 1.7, lab=ST, src=TT_SRC)]),
    (27, [S("LVT_10", 0.12, 0.45, 2.0)]),
    (28, [S("LVT_10", 0.48, 0.42, 1.9, lab=ST, cap="Đày lên Thao Giang")]),
    (29, [S("LVT_10", 0.8, 0.5, 1.9, cap="Mục Thận được ban ruộng đất")]),
    (30, [S("LVT_02", 0.5, 0.5, 1.1)]),
    (31, [S("LVT_11", lab=HC)]),
    (32, [S("LVT_11", 0.3, 0.6, 1.8, lab=HC, cap="Phần hư cấu quanh vai bạn")]),
    (33, [S("LVT_03", 0.7, 0.5, 1.5, lab=HC)]),
    (34, [S("LVT_09", 0.5, 0.72, 2.0, lab=HC)]),
    (35, [S("LVT_05", 0.5, 0.62, 2.4, lab=HC)]),
    (36, [S("LVT_11", 0.65, 0.55, 1.9, lab=HC)]),
    (37, [S("LVT_11", 0.6, 0.45, 2.3, lab=HC, cap="“Cứ nói đã thấy hổ”")]),
    (38, [S("LVT_11", 0.45, 0.72, 2.0, lab=HC)]),
    (39, [S("LVT_11", 0.3, 0.55, 2.2, lab=HC)]),
    (40, [S("LVT_12")]),
    (41, [S("LVT_12", 0.28, 0.8, 2.0, lab=ST, cap="Đại Việt sử lược")]),
    (42, [S("LVT_12", 0.28, 0.75, 2.3, lab=ST)]),
    (43, [S("LVT_09", 0.5, 0.5, 1.15)]),
    (44, [S("LVT_12", 0.5, 0.75, 2.0, lab=ST, cap="Việt điện u linh · đời Trần"), S("LVT_14", 0.9, 0.4, 2.0, cap="Làng Trích Sài thờ Mục Thận")]),
    (45, [S("LVT_12", 0.45, 0.78, 1.5, lab=ST, cap="Đại Việt sử ký toàn thư · gần 400 năm sau")]),
    (46, [G("sach")]),
    (47, [S("LVT_13")]),
    (48, [S("LVT_13", 0.62, 0.45, 1.9, cap="Lớp quan Nho học mới nổi"), S("LVT_13", 0.85, 0.6, 1.9, cap="Nhà Phật và các thế lực cũ")]),
    (49, [S("LVT_13", 0.2, 0.5, 1.8, cap="Có ý kiến cho rằng")]),
    (50, [S("LVT_13", 0.5, 0.5, 1.15)]),
    (51, [S("LVT_03", 0.6, 0.5, 1.3), S("LVT_01", 0.5, 0.5, 1.1)]),
    (52, [S("LVT_14")]),
    (53, [S("LVT_14", 0.15, 0.45, 2.0, cap="Đền thờ Lê Văn Thịnh · Đông Cứu, Gia Bình, Bắc Ninh"), S("LVT_14", 0.3, 0.6, 1.9)]),
    (54, [S("LVT_14", 0.12, 0.38, 2.4)]),
    (55, [S("LVT_14", 0.88, 0.45, 2.0, cap="Mục Thận được thờ ở làng ven Hồ Tây")]),
    (56, [G("than")]),
    (58, [S("LVT_15", lab=HC)]),
    (59, [S("LVT_15", 0.15, 0.55, 1.9, lab=HC)]),
    (60, [S("LVT_15", 0.6, 0.6, 1.7)]),
    (61, [S("LVT_16"), S("LVT_16", 0.68, 0.55, 1.8)]),
    (62, [G("binh_luan")]),
    (63, [G("binh_luan", mode="out"), G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    a = max(0.0, s[0]["start"] - 0.15)
    b = min(s[9]["end"] + 0.6, s[10]["start"] - 0.1)
    return {
        1: dict(a=round(a, 2), b=round(b, 2), head="QUĂNG LƯỚI BẮT HỔ\nKÉO LÊN THÁI SƯ?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="SẼ RA SAO NẾU BẠN\nBẮT HỔ, KÉO LÊN THÁI SƯ?", cta=False,
                vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {"LVT_01": (0.28, 0.72), "LVT_02": (0.25, 0.65), "LVT_03": (0.28, 0.7), "LVT_04": (0.35, 0.72),
         "LVT_05": (0.25, 0.55), "LVT_06": (0.2, 0.7), "LVT_07": (0.25, 0.7), "LVT_08": (0.25, 0.55),
         "LVT_09": (0.45, 0.55), "LVT_10": (0.2, 0.8), "LVT_11": (0.3, 0.62), "LVT_12": (0.3, 0.75),
         "LVT_13": (0.25, 0.85), "LVT_14": (0.15, 0.85), "LVT_15": (0.12, 0.55), "LVT_16": (0.12, 0.75),
         CT_: (0.05, 0.12)}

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

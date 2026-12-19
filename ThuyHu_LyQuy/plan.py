"""Ke hoach dung: Ly Quy - Hac Toan Phong co thuc su la anh hung? (khuon ngoi thu hai, vai "ban" = Ly Quy, nhan TH)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "ThuyHu_LyQuy"
FPS = 30
HOOK = ("NGƯỜI ĐỜI GỌI BẠN LÀ HẮC TOÀN PHONG", "NHƯNG BẠN CÓ PHẢI ANH HÙNG?")
KEYS = ["Hắc Toàn Phong", "Lý Quỳ", "Tống Giang", "ca ca", "Thủy Hử", "Lương Sơn", "Giang Châu", "Bách Trượng",
        "Nghi Thủy", "Nghi Lĩnh", "Tầm Dương", "Chu Đồng", "Bắc Tống", "Hà Bắc", "Sơn Đông", "ba mươi sáu người",
        "mười lạng bạc", "hai cây búa", "búa", "pháp trường", "chém đầu", "lưỡi đao", "tiếng sét", "dân thường",
        "mạo tên", "nói dối", "rùng rợn", "ăn thịt", "hang hổ", "bốn con hổ", "tảng đá trống không", "mẹ già",
        "chiêu an", "rượu độc", "có độc", "chén rượu", "quỷ nhỏ", "trung nghĩa", "anh hùng", "con dao",
        "bí mật", "chính sử", "Sử chép", "tiểu thuyết", "đầu hàng", "phán quyết", "Hồ Sơ Lịch Sử"]

NEN = "nen_toi"
NEN_DB = -27
PAUSE_PARA = 0.9
SFX = [(67, -0.2, "whoosh", -18), (73, 0.0, "impact", -16), (77, -0.2, "chuong", -19)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, BLUE, GREEN, PURPLE = (255, 210, 58), (200, 50, 43), (40, 110, 190), (40, 140, 80), (150, 70, 170)
CREAM = (246, 231, 176)


def g_su_that(W, H, load):
    im = dark_bg(load, "LQ_04", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "NGƯỜI THẬT · NGƯỜI KHÔNG CÓ THẬT", F(56), GOLD, 5)
    for x, tag, col, t1, l1, l2, l3 in (
            (540, "SỬ THẬT", BLUE, "TỐNG GIANG", "Cuối đời Bắc Tống", "Cầm đầu 36 người", "Cuối cùng đầu hàng triều đình"),
            (1380, "TIỂU THUYẾT · THỦY HỬ", PURPLE, "LÝ QUỲ", "Chính sử không ghi", "một dòng nào", "Được kể bằng máu")):
        d.rounded_rectangle([x - 370, 250, x + 370, 800], 26, fill=(20, 14, 10, 225), outline=col, width=8)
        d.rectangle([x - 362, 258, x + 362, 340], fill=col)
        ct(d, x, 299, tag, F(40, "Bold"), (255, 255, 255), 0)
        ct(d, x, 430, t1, F(82), (255, 255, 255), 5)
        for j, s in enumerate((l1, l2, l3)):
            ct(d, x, 560 + j * 75, s, F(44, "Bold"), CREAM if j < 2 else GOLD, 4)
    ct(d, W / 2, 900, "Người thật chỉ có vài dòng", F(50, "Bold"), (255, 255, 255), 4)
    return im


def g_ban_an(W, H, load):
    im = dark_bg(load, "LQ_07", 0.25); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 330, 110, W / 2 + 330, 180], 12, fill=PURPLE)
    ct(d, W / 2, 145, "TIỂU THUYẾT · THỦY HỬ", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 260, "HỒ SƠ HẮC TOÀN PHONG", F(80), GOLD, 6)
    rows = [("Pháp trường Giang Châu", "chém cả dân thường"),
            ("Kẻ mạo danh", "tha buổi sáng, giết buổi chiều"),
            ("Núi Nghi Lĩnh", "mất mẹ, giết bốn con hổ"),
            ("Vụ Chu Đồng", "\"kế của quân sư và ca ca\"")]
    for j, (a, b) in enumerate(rows):
        y = 380 + j * 120
        d.rounded_rectangle([260, y - 48, 1660, y + 48], 18, fill=(25, 16, 12, 220), outline=(120, 40, 35), width=4)
        d.text((310, y), a, font=F(46), fill=(255, 255, 255), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0))
        d.text((1610, y), b, font=F(40, "Bold"), fill=CREAM, anchor="rm", stroke_width=3, stroke_fill=(0, 0, 0))
    ct(d, W / 2, 900, "Bạn không giết vì ghét ai. Bạn giết vì ca ca cần.", F(48), GOLD, 5)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "LQ_15", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 180, W / 2 + 150, 250], 12, fill=RED)
    ct(d, W / 2, 215, "PHÁN QUYẾT", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 360, "HẮC TOÀN PHONG LÀ…", F(86), (255, 255, 255), 6)
    for x, t, s, c in ((540, "ANH HÙNG", "trung nghĩa nhất Lương Sơn", GREEN),
                       (1380, "CON DAO", "trong tay người khác", RED)):
        d.rounded_rectangle([x - 340, 490, x + 340, 710], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 570, t, F(80), (255, 255, 255), 0)
        ct(d, x, 660, s, F(36, "Bold"), (255, 240, 220), 0)
    ct(d, W / 2, 600, "hay", F(50, "Bold"), GOLD, 4)
    ct(d, W / 2, 830, "Viết phán quyết của bạn xuống phần bình luận", F(44, "Bold"), CREAM, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "LQ_15", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Tiểu thuyết Thủy Hử (các hồi về Lý Quỳ, Tống Giang)",
                           "Chính sử: Tống Giang và toán 36 người cuối đời Bắc Tống",
                           "Vai \"bạn\" là Lý Quỳ – nhân vật tiểu thuyết,",
                           "  chính sử không ghi chép"]):
        d.text((110, 220 + i * 56), ("• " if not s.startswith(" ") else "") + s.strip(), font=F(32, "Bold"), fill=CREAM)
    d.rounded_rectangle([1160, 560, 1800, 840], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1480, 620, "HỒ SƠ TIẾP THEO", F(30, "Bold"), (212, 169, 58), 0)
    ct(d, 1480, 720, "LẦN SAU", F(64), (255, 255, 255), 0)
    ct(d, 1480, 795, "ta mở tiếp…", F(44, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(52), fill=CREAM)
    return im


GFX = dict(su_that=g_su_that, ban_an=g_ban_an, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
TH, ST = "TH", "ST"

PLAN = [
    (0, [S("LQ_01"), S("LQ_01", 0.22, 0.35, 1.7)]),
    (1, [S("LQ_01", 0.62, 0.45, 1.5)]),
    (2, [S("CHAR_LY_QUY", 0.4, 0.5, 1.3, lab=TH)]),
    (3, [S("CHAR_LY_QUY", 0.72, 0.3, 1.9)]),
    (4, [S("LQ_10", 0.4, 0.42, 1.8, cap="Thôn Bách Trượng, huyện Nghi Thủy")]),
    (5, [S("LQ_02", lab=TH), S("LQ_02", 0.4, 0.32, 1.8)]),
    (6, [S("LQ_02", 0.15, 0.45, 1.8)]),
    (7, [S("LQ_01", 0.4, 0.22, 1.6)]),
    (8, [S("LQ_03", lab=TH), S("CHAR_TONG_GIANG", 0.3, 0.45, 1.5)]),
    (9, [S("LQ_03", 0.47, 0.55, 1.9, cap="Mười lạng bạc")]),
    (10, [S("LQ_03", 0.65, 0.42, 1.8)]),
    (11, [S("LQ_03", 0.28, 0.45, 1.8)]),
    (12, [S("LQ_03", 0.5, 0.5, 1.3)]),
    (14, [S("LQ_04")]),
    (16, [S("LQ_04", 0.72, 0.45, 2.0, lab=TH)]),
    (17, [S("CHAR_TONG_GIANG", 0.83, 0.3, 1.8, lab=ST)]),
    (18, [S("LQ_04", 0.25, 0.62, 1.8, lab=ST, src="Chính sử Bắc Tống"), G("su_that")]),
    (20, [S("LQ_04", 0.72, 0.5, 1.5)]),
    (21, [S("LQ_05", 0.2, 0.5, 1.6, lab=TH, cap="Lầu Tầm Dương")]),
    (22, [S("LQ_05", 0.65, 0.55, 1.7)]),
    (23, [S("LQ_06", 0.3, 0.7, 1.6, cap="Pháp trường Giang Châu")]),
    (24, [S("LQ_06", 0.78, 0.42, 1.9)]),
    (25, [S("LQ_06")]),
    (26, [S("LQ_07", 0.45, 0.45, 1.5, lab=TH)]),
    (27, [S("LQ_07", 0.12, 0.45, 1.9)]),
    (29, [S("LQ_07", 0.82, 0.42, 1.8)]),
    (30, [S("LQ_06", 0.78, 0.62, 1.8)]),
    (31, [S("LQ_07", 0.5, 0.5, 1.25)]),
    (32, [S("LQ_06", 0.22, 0.75, 1.9)]),
    (33, [S("LQ_15", 0.75, 0.6, 1.6, lab=TH)]),
    (34, [S("LQ_10", 0.38, 0.45, 1.5)]),
    (35, [S("LQ_08", lab=TH), S("LQ_08", 0.72, 0.62, 1.8)]),
    (37, [S("LQ_08", 0.42, 0.38, 1.8)]),
    (38, [S("LQ_08", 0.75, 0.68, 2.0)]),
    (39, [S("LQ_08", 0.56, 0.55, 1.9)]),
    (41, [S("LQ_09", 0.55, 0.5, 1.4, lab=TH)]),
    (42, [S("LQ_09", 0.38, 0.5, 1.8)]),
    (43, [S("LQ_09", 0.62, 0.62, 2.0)]),
    (45, [S("LQ_09", 0.5, 0.5, 1.3)]),
    (46, [S("LQ_10", 0.38, 0.45, 1.8, lab=TH)]),
    (47, [S("LQ_10", 0.45, 0.35, 1.3, cap="Núi Nghi Lĩnh")]),
    (48, [S("LQ_10", 0.68, 0.62, 1.8)]),
    (49, [S("LQ_10", 0.72, 0.65, 2.0)]),
    (50, [S("LQ_10", 0.86, 0.25, 2.0)]),
    (51, [S("LQ_11", 0.55, 0.45, 1.3)]),
    (52, [S("LQ_11", 0.35, 0.42, 1.9)]),
    (53, [S("LQ_10", 0.65, 0.6, 1.4)]),
    (54, [S("LQ_12", lab=TH)]),
    (55, [S("LQ_12", 0.3, 0.3, 1.9, cap="Tướng Chu Đồng"), S("LQ_12", 0.3, 0.72, 1.9)]),
    (56, [S("LQ_12", 0.6, 0.6, 1.5)]),
    (57, [S("LQ_12", 0.83, 0.42, 2.0)]),
    (58, [G("ban_an")]),
    (59, [S("LQ_01", 0.22, 0.28, 2.0)]),
    (61, [S("LQ_10", 0.4, 0.45, 1.9)]),
    (62, [S("CHAR_TONG_GIANG", 0.83, 0.33, 2.0)]),
    (63, [S("LQ_13", 0.15, 0.45, 1.6, lab=TH, cap="Chiếu chiêu an")]),
    (64, [S("LQ_13", 0.75, 0.45, 1.8)]),
    (65, [S("LQ_13", 0.35, 0.78, 1.7)]),
    (66, [S("LQ_13", 0.57, 0.42, 1.9)]),
    (67, [S("LQ_14", lab=TH)]),
    (68, [S("LQ_14", 0.75, 0.45, 1.8)]),
    (70, [S("CHAR_TONG_GIANG", 0.8, 0.6, 2.3)]),
    (71, [S("LQ_14", 0.6, 0.6, 1.8, cap="Chén rượu")]),
    (72, [S("LQ_14", 0.3, 0.4, 1.9)]),
    (73, [S("LQ_14", 0.75, 0.42, 2.1)]),
    (74, [S("LQ_14", 0.3, 0.45, 1.7)]),
    (76, [S("CHAR_LY_QUY", 0.72, 0.3, 2.0)]),
    (77, [S("LQ_14", 0.5, 0.5, 1.3)]),
    (78, [S("LQ_15")]),
    (79, [S("LQ_15", 0.3, 0.62, 1.8), G("binh_luan")]),
    (81, [G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    a = max(0.0, s[0]["start"] - 0.15)
    b = min(s[7]["end"] + 0.45, s[8]["start"] - 0.1)
    return {
        1: dict(a=round(a, 2), b=round(b, 2), head="HẮC TOÀN PHONG LÝ QUỲ\nCÓ THẬT LÀ ANH HÙNG?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="NGƯỜI ĐỜI GỌI BẠN LÀ\nHẮC TOÀN PHONG", cta=False, vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {"LQ_01": (0.15, 0.35), "LQ_02": (0.3, 0.55), "LQ_03": (0.3, 0.65), "LQ_04": (0.25, 0.75),
         "LQ_05": (0.2, 0.7), "LQ_06": (0.35, 0.8), "LQ_07": (0.4, 0.55), "LQ_08": (0.4, 0.72),
         "LQ_09": (0.38, 0.65), "LQ_10": (0.38, 0.75), "LQ_11": (0.35, 0.68), "LQ_12": (0.3, 0.8),
         "LQ_13": (0.55, 0.78), "LQ_14": (0.3, 0.75), "LQ_15": (0.3, 0.7),
         "CHAR_LY_QUY": (0.2, 0.75), "CHAR_TONG_GIANG": (0.3, 0.83)}

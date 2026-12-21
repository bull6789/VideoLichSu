"""Ke hoach dung: Lã Bố và "Lã Bố của Việt Nam" Nguyễn Hữu Chỉnh (kieu tai lieu so sanh, tach TIEU THUYET / SU THAT)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "LaBo_NguyenHuuChinh"
FPS = 30
HOOK = ("TRUNG QUỐC CÓ LÃ BỐ BA HỌ", "VIỆT NAM CÓ AI BA PHE?")
KEYS = ["Lã Bố", "Nguyễn Hữu Chỉnh", "gia nô ba họ", "Đinh Nguyên", "Đổng Trác", "Trương Phi", "Lưu Bị", "Tào Tháo",
        "Xích Thố", "Từ Châu", "chúa Trịnh", "phủ chúa Trịnh", "Đàng Ngoài", "Tây Sơn", "vua Lê", "Thăng Long",
        "Hương cống", "Nguyễn Nhạc", "Nguyễn Huệ", "Hoàng Đình Bảo", "kiêu binh", "Lê Chiêu Thống", "Vũ Văn Nhậm",
        "Nghệ An", "Bắc Hà", "Bắc Giang", "Đại tư đồ", "phù Lê diệt Trịnh", "mật chỉ", "xử tử", "Chính sử",
        "tiểu thuyết", "ba phe", "ba họ", "hai lần giết cha", "hai lần quay lưng", "một triều đại sụp đổ",
        "nhân trung Lã Bố, mã trung Xích Thố", "nửa con mắt", "tham vọng trần trụi", "chạy trốn để sống",
        "phản phúc", "cây kích", "bộ óc", "sinh nhầm thời", "lòng tham", "cha nuôi", "thủy chiến", "đoạn đầu đài",
        "1782", "1786", "1787", "1788"]

NEN = "nen_toi"
NEN_DB = -27
PAUSE_PARA = 0.9
SFX = [(2, 3.5, "impact", -17), (14, -0.2, "whoosh", -18), (21, -0.2, "whoosh", -18), (37, 0.2, "impact", -17),
       (55, -0.2, "whoosh", -18), (58, 0.0, "impact", -17), (69, 4.0, "chuong", -19)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.3, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, WHITE, CREAM = (255, 210, 58), (200, 50, 43), (255, 255, 255), (246, 231, 176)
CRIMSON, NAVY = (170, 40, 40), (30, 80, 150)


def g_ba_ho(W, H, load):
    im = dark_bg(load, "NHC_01", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 120, "BA HỌ – BA PHE", F(74), GOLD, 6)
    for x, t, sub, items, col in ((500, "LÃ BỐ", "gia nô ba họ", ["Họ Lã", "Đinh Nguyên", "Đổng Trác"], CRIMSON),
                                  (1420, "NGUYỄN HỮU CHỈNH", "phục vụ ba phe", ["Chúa Trịnh", "Tây Sơn", "Vua Lê"], NAVY)):
        d.rounded_rectangle([x - 380, 220, x + 380, 330], 24, fill=col + (240,), outline=(0, 0, 0), width=5)
        ct(d, x, 275, t, F(58 if len(t) < 10 else 50), WHITE, 0)
        ct(d, x, 375, sub, F(36, "Bold"), CREAM, 4)
        for i, it in enumerate(items):
            y = 480 + i * 150
            d.rounded_rectangle([x - 280, y - 52, x + 280, y + 52], 20, fill=(20, 14, 10, 220), outline=col, width=5)
            ct(d, x, y, it, F(48, "Bold"), WHITE, 0)
            if i < 2: d.polygon([(x - 22, y + 62), (x + 22, y + 62), (x, y + 92)], fill=GOLD)
    ct(d, W / 2, 1000, "HAI LẦN QUAY LƯNG", F(54), GOLD, 5)
    return im


def g_giong_1(W, H, load):
    im = dark_bg(load, "NHC_04", 0.28); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 330, 200, W / 2 + 330, 280], 14, fill=RED)
    ct(d, W / 2, 240, "ĐIỂM GIỐNG NHAU #1", F(42, "Bold"), WHITE, 0)
    ct(d, W / 2, 470, "TÀI TỚI MỨC", F(70), WHITE, 6)
    ct(d, W / 2, 570, "AI CŨNG MUỐN CÓ", F(84), GOLD, 6)
    ct(d, W / 2, 720, "SỢ TỚI MỨC", F(70), WHITE, 6)
    ct(d, W / 2, 820, "KHÔNG AI DÁM GIỮ", F(84), GOLD, 6)
    return im


def g_giong_2(W, H, load):
    im = dark_bg(load, "NHC_06", 0.28); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 330, 200, W / 2 + 330, 280], 14, fill=RED)
    ct(d, W / 2, 240, "ĐIỂM GIỐNG NHAU #2", F(42, "Bold"), WHITE, 0)
    ct(d, W / 2, 470, "LẦN PHẢN BỘI ĐẦU TIÊN", F(78), WHITE, 6)
    ct(d, W / 2, 600, "ĐỀU CÓ LÝ DO", F(84), GOLD, 6)
    ct(d, W / 2, 710, "ĐỂ BIỆN HỘ", F(84), GOLD, 6)
    return im


def g_moc(W, H, load):
    im = dark_bg(load, "NHC_09", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "NGUYỄN HỮU CHỈNH – BA BƯỚC", F(66), GOLD, 6)
    y = 540; d.line([(220, y), (1700, y)], fill=CREAM, width=8)
    pts = [("1782", "Bỏ phủ chúa Trịnh", "theo Tây Sơn"), ("1786", "Dùng Tây Sơn", "diệt Trịnh"),
           ("1787–1788", "Dùng vua Lê chống Tây Sơn", "chết dưới tay Tây Sơn")]
    for i, (a, b, c) in enumerate(pts):
        x = 360 + i * 600
        d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=GOLD if i < 2 else RED, outline=(0, 0, 0), width=4)
        ct(d, x, y - 100, a, F(64), WHITE, 5)
        ct(d, x, y + 100, b, F(40 if len(b) < 20 else 34, "Bold"), GOLD, 4)
        ct(d, x, y + 160, c, F(38 if len(c) < 20 else 34, "Bold"), WHITE, 4)
    return im


def g_kich_oc(W, H, load):
    im = dark_bg(load, "NHC_14", 0.3); d = ImageDraw.Draw(im)
    for x, t, a, col in ((490, "LÃ BỐ", "CÂY KÍCH", CRIMSON), (1430, "NGUYỄN HỮU CHỈNH", "BỘ ÓC", NAVY)):
        d.rounded_rectangle([x - 420, 300, x + 420, 760], 30, fill=(20, 14, 10, 215), outline=col, width=8)
        d.rectangle([x - 412, 308, x + 412, 420], fill=col)
        ct(d, x, 364, t, F(56 if len(t) < 10 else 48), WHITE, 0)
        ct(d, x, 520, "phản bằng", F(46, "Bold"), CREAM, 4)
        ct(d, x, 640, a, F(96), GOLD, 6)
    ct(d, W / 2, 170, "PHẢN BẰNG GÌ?", F(70), WHITE, 6)
    ct(d, W / 2, 880, "Kích giết một người · Mưu kế sụp cả phủ chúa", F(44, "Bold"), CREAM, 4)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "NHC_14", 0.32); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 190, W / 2 + 150, 260], 12, fill=RED)
    ct(d, W / 2, 225, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 370, "AI MỚI LÀ KẺ PHẢN PHÚC?", F(84), WHITE, 6)
    for x, t, s, c in ((500, "LÃ BỐ", "ba họ", CRIMSON), (1420, "NGUYỄN HỮU CHỈNH", "ba phe", NAVY)):
        d.rounded_rectangle([x - 400, 500, x + 400, 720], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 580, t, F(70 if len(t) < 10 else 54), WHITE, 0)
        ct(d, x, 670, s, F(42, "Bold"), (255, 240, 220), 0)
    ct(d, W / 2, 610, "hay", F(50, "Bold"), GOLD, 4)
    ct(d, W / 2, 860, "Bạn có dám dùng một người như vậy?", F(46, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "NHC_01", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Trần Thọ – Tam Quốc Chí (Lã Bố truyện)",
                           "La Quán Trung – Tam Quốc Diễn Nghĩa (tiểu thuyết)",
                           "Khâm định Việt sử thông giám cương mục (thời Lê – Trịnh – Tây Sơn)",
                           "Ngô gia văn phái – Hoàng Lê nhất thống chí"]):
        d.text((110, 220 + i * 60), "• " + s, font=F(34, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 540, 1800, 880], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 610, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 710, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 810, "Bạn chọn ai?", F(44, "Bold"), GOLD, 0)
    d.text((110, 660), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(ba_ho=g_ba_ho, giong_1=g_giong_1, giong_2=g_giong_2, moc=g_moc, kich_oc=g_kich_oc,
           binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
DN, ST = "DN", "ST"
CH = "CHAR_NGUYEN_HUU_CHINH"

PLAN = [
    (0, [S("NHC_01")]),
    (1, [S("NHC_01", 0.72, 0.4, 1.7)]),
    (2, [S("NHC_03"), S("NHC_07", 0.5, 0.3, 1.6)]),
    (3, [S(CH, 0.2, 0.42, 1.9, cap="Nguyễn Hữu Chỉnh", mode="in")]),
    (4, [S("NHC_02", 0.45, 0.4, 1.5, lab=DN), S("CHAR_LA_BO", 0.15, 0.45, 1.8, lab=DN)]),
    (5, [S("NHC_02", 0.5, 0.55, 1.6, lab=DN, cap="Ba họ · hai lần giết cha")]),
    (6, [S("NHC_02", 0.2, 0.6, 1.7, lab=DN)]),
    (7, [S("NHC_05", 0.62, 0.42, 1.7, mode="in")]),
    (8, [S("NHC_03", 0.42, 0.65, 1.6)]),
    (9, [S("NHC_03", 0.17, 0.4, 1.8, cap="Phủ chúa Trịnh · Đàng Ngoài")]),
    (10, [S("NHC_03", 0.5, 0.45, 1.8, cap="Tây Sơn · phương Nam")]),
    (11, [S("NHC_03", 0.85, 0.4, 1.8, cap="Vua Lê · Thăng Long")]),
    (12, [G("ba_ho")]),
    (14, [G("giong_1")]),
    (16, [S("NHC_04", 0.45, 0.5, 1.5), S("NHC_04")]),
    (17, [S("NHC_04", 0.12, 0.25, 1.8), S("NHC_04", 0.88, 0.25, 1.8)]),
    (18, [S("NHC_05", 0.2, 0.6, 1.7, cap="16 tuổi đỗ Hương cống"), S("NHC_09", 0.85, 0.45, 1.8, cap="Giỏi thủy chiến"),
          S("NHC_05", 0.72, 0.5, 1.5, cap="Thuyết phục Nguyễn Nhạc")]),
    (19, [S("NHC_03", mode="out")]),
    (20, [S("NHC_09", 0.62, 0.45, 1.8)]),
    (21, [G("giong_2")]),
    (23, [S("NHC_06", 0.17, 0.6, 1.7, lab=ST, cap="Chính sử: Lã Bố giết Đinh Nguyên")]),
    (24, [S("CHAR_LA_BO", 0.65, 0.5, 1.6, lab=DN, cap="Ngựa Xích Thố làm quà")]),
    (26, [S("NHC_06", 0.65, 0.35, 1.8, lab=ST, mode="in")]),
    (27, [S("NHC_06", 0.7, 0.5, 1.5, lab=ST), S("NHC_06", 0.88, 0.5, 1.9, lab=ST)]),
    (28, [S("NHC_06", mode="out")]),
    (30, [S("NHC_07", lab=ST, cap="Năm 1782")]),
    (31, [S("NHC_07", 0.2, 0.5, 1.7, lab=ST, cap="Hoàng Đình Bảo bị kiêu binh giết")]),
    (32, [S("NHC_07", 0.5, 0.25, 1.7)]),
    (33, [S("NHC_07", 0.62, 0.62, 1.6, mode="in"), S("NHC_07", 0.8, 0.7, 1.8, mode="out")]),
    (34, [S("NHC_07", 0.55, 0.55, 1.9)]),
    (36, [S("NHC_14", 0.5, 0.5, 1.15)]),
    (38, [S("NHC_08"), S("NHC_08", 0.42, 0.55, 1.7, cap="Lã Bố cướp Từ Châu của Lưu Bị")]),
    (39, [S("NHC_08", 0.15, 0.5, 1.8)]),
    (40, [S("NHC_08", 0.8, 0.55, 1.7, mode="in")]),
    (41, [S("NHC_09", mode="in")]),
    (42, [S("NHC_09", 0.22, 0.6, 1.7, lab=ST, cap="Năm 1786 · phù Lê diệt Trịnh"), S("NHC_09", 0.6, 0.45, 1.7, lab=ST, cap="Nguyễn Huệ")]),
    (43, [S("NHC_03", 0.17, 0.4, 1.6, lab=ST)]),
    (44, [S("NHC_10", 0.8, 0.5, 1.7, lab=ST), S("NHC_10")]),
    (45, [S("NHC_10", 0.35, 0.6, 1.8, lab=ST, cap="Trấn thủ Nghệ An")]),
    (46, [S("NHC_11", 0.55, 0.55, 1.8, lab=ST, cap="Vua Lê Chiêu Thống")]),
    (47, [S("NHC_11", lab=ST), S("NHC_11", 0.72, 0.4, 1.7, lab=ST, cap="Đại tư đồ"), S("NHC_11", 0.3, 0.75, 1.7)]),
    (48, [S("NHC_11", 0.65, 0.45, 1.3, mode="in")]),
    (49, [S("NHC_08", 0.42, 0.55, 1.6)]),
    (50, [S("NHC_09", 0.4, 0.5, 1.4)]),
    (51, [S("NHC_11", 0.72, 0.4, 1.9, lab=ST)]),
    (52, [S("NHC_12", 0.45, 0.35, 1.7, lab=ST, cap="Vũ Văn Nhậm")]),
    (53, [S("NHC_12", 0.2, 0.6, 1.6, lab=ST), S("NHC_12", 0.83, 0.55, 1.7, lab=ST, cap="Chạy lên Bắc Giang"),
          S("NHC_13", 0.72, 0.55, 1.7, lab=ST, cap="Cuối 1787 – đầu 1788")]),
    (54, [S("NHC_14", 0.5, 0.4, 1.3, mode="in")]),
    (55, [S("NHC_13", 0.12, 0.65, 1.8), S("NHC_13", 0.4, 0.35, 1.7, cap="Lưu Bị"), S("NHC_13", 0.3, 0.42, 1.8, cap="Tào Tháo")]),
    (56, [S("NHC_13", 0.72, 0.55, 1.6, mode="in")]),
    (57, [G("moc")]),
    (58, [G("kich_oc")]),
    (60, [S("NHC_14", 0.4, 0.75, 1.7, mode="in")]),
    (61, [S("NHC_14", 0.55, 0.75, 1.7, mode="out")]),
    (62, [S("NHC_14")]),
    (64, [S("NHC_06", 0.65, 0.35, 1.4)]),
    (65, [S("NHC_03"), S("NHC_12")]),
    (66, [S("NHC_01"), S("NHC_14", 0.5, 0.35, 1.6)]),
    (67, [G("binh_luan")]),
    (69, [S("NHC_01", 0.5, 0.4, 1.2), G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    a = max(0.0, s[0]["start"] - 0.12)
    b = min(s[13]["end"] + 0.45, s[14]["start"] - 0.05)
    return {
        1: dict(a=round(a, 2), b=round(b, 2), head="LÃ BỐ CỦA VIỆT NAM\nPHỤC VỤ BA PHE?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="LÃ BỐ BA HỌ\nNGUYỄN HỮU CHỈNH BA PHE", cta=False, vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {"NHC_01": (0.3, 0.72), "NHC_02": (0.2, 0.5), "NHC_03": (0.17, 0.85), "NHC_04": (0.4, 0.5), "NHC_05": (0.2, 0.72),
         "NHC_06": (0.17, 0.75), "NHC_07": (0.2, 0.75), "NHC_08": (0.16, 0.8), "NHC_09": (0.22, 0.62), "NHC_10": (0.35, 0.8),
         "NHC_11": (0.3, 0.72), "NHC_12": (0.2, 0.83), "NHC_13": (0.16, 0.72), "NHC_14": (0.38, 0.6),
         "CHAR_LA_BO": (0.16, 0.65), CH: (0.16, 0.84), "CHAR_TAO_THAO": (0.16, 0.4), "CHAR_LUU_BI": (0.16, 0.4)}

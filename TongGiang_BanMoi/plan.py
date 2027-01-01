"""Ke hoach dung: TongGiang_BanMoi - 108 nguoi xuong nui, 27 nguoi ve: Tong Giang chieu an
Brief: MOT video ngang duy nhat, khong Shorts, khong ban doc; audio nguyen file (khong chen khoang lang)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "TongGiang_BanMoi"
FPS = 30
HOOK = ("108 NGƯỜI XUỐNG NÚI, 27 NGƯỜI VỀ", "CHIÊU AN LÀ BẪY?")
KEYS = ["Tống Giang", "Lương Sơn", "Thủy Hử", "tiểu thuyết Thủy Hử", "Lý Quỳ", "Cao Cầu", "Phương Lạp", "Điền Hổ",
        "Vương Khánh", "Liêu", "Giang Nam", "chiêu an", "cái bẫy", "bẫy", "rượu độc", "chén rượu độc",
        "Thế thiên hành đạo", "Thay trời hành đạo", "Thuận thiên hộ quốc", "Thuận theo trời, phò tá nước",
        "Một trăm linh tám", "một trăm linh tám", "hai mươi bảy", "Tám mươi mốt", "ba mươi sáu", "1121",
        "huynh đệ", "đại ca", "triều đình", "gian thần", "lá cờ", "đổi cờ", "giặc cỏ", "trung nghĩa",
        "xóa tội", "tha tội", "cú lật", "Sử thật", "sử thật", "đầu hàng", "thua trận", "tin lầm", "tin thật",
        "xuống núi", "đường sống", "giặc đánh giặc", "không lỗ", "điểm dừng", "đầm nước", "rửa sạch tội danh"]

NEN = "chien"
NEN_DB = -27
PAUSE_PARA = 0.0   # brief: am thanh nguyen file, mot mach -> khong chen them khoang lang
PAUSE = {}
SFX = [(13, 0.0, "whoosh", -18), (44, 0.0, "impact", -16), (50, 0.0, "trong_tran", -19), (66, 0.0, "kim_loai", -19),
       (74, 0.0, "impact", -16), (88, 0.0, "whoosh", -18), (111, 0.0, "tim", -20)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.3, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, BLUE, GREEN, GREY = (255, 210, 58), (200, 50, 43), (40, 110, 190), (40, 140, 80), (120, 120, 120)
CREAM, WHITE, ORANGE, PURPLE = (246, 231, 176), (255, 255, 255), (190, 110, 30), (150, 70, 170)


def g_co(W, H, load):
    im = dark_bg(load, "TGA_04", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "CHỈ ĐỔI BỐN CHỮ TRÊN LÁ CỜ", F(64), GOLD, 6)
    for i, (t1, t2, t3, col) in enumerate((("NGÀY ĐẦU", "THẾ THIÊN HÀNH ĐẠO", "Thay trời hành đạo", GREEN),
                                           ("TỐNG GIANG ĐỔI", "THUẬN THIÊN HỘ QUỐC", "Thuận theo trời, phò tá nước", RED))):
        x = 500 + i * 920
        d.rounded_rectangle([x - 400, 260, x + 400, 700], 28, fill=(20, 14, 10, 225), outline=col, width=8)
        d.rounded_rectangle([x - 240, 290, x + 240, 360], 18, fill=col)
        ct(d, x, 325, t1, F(36, "Bold"), WHITE, 0)
        ct(d, x, 480, t2, F(54), WHITE, 5)
        ct(d, x, 590, t3, F(38, "Bold"), CREAM, 4)
    ct(d, W / 2, 480, "→", F(100), GOLD, 5)
    ct(d, W / 2, 800, "Từ thay trời giữ lẽ phải → xin triều đình công nhận", F(44, "Bold"), GOLD, 5)
    return im


def g_hai_cach(W, H, load):
    im = dark_bg(load, "TGA_01", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "HAI CHỮ CHIÊU AN, HAI CÁCH HIỂU", F(62), WHITE, 6)
    rows = [("TỐNG GIANG TIN", "Triều đình cần", "LÒNG TRUNG THÀNH", "Được công nhận để sống yên", GREEN),
            ("TRIỀU ĐÌNH CẦN", "Chỉ cần", "SỨC ĐÁNH TRẬN", "Chết bao nhiêu cũng không xót", RED)]
    for i, (a, b, c, e, col) in enumerate(rows):
        x = 510 + i * 900
        d.rounded_rectangle([x - 400, 240, x + 400, 360], 22, fill=col)
        ct(d, x, 300, a, F(50), WHITE, 0)
        d.rounded_rectangle([x - 400, 380, x + 400, 760], 22, fill=(20, 14, 10, 220))
        ct(d, x, 450, b, F(40, "Bold"), CREAM, 0)
        ct(d, x, 555, c, F(56 if len(c) < 16 else 50), GOLD, 5)
        ct(d, x, 680, e, F(36, "Bold"), WHITE, 4)
    ct(d, W / 2, 860, "Một bên muốn sống yên · Một bên muốn một đội quân để tiêu hao", F(38, "Bold"), CREAM, 4)
    return im


def g_tran(W, H, load):
    im = dark_bg(load, "TGA_09", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "NHỮNG TRẬN KHÓ NHẤT GIAO CHO LƯƠNG SƠN", F(58), GOLD, 6)
    y = 460; d.line([(200, y), (1720, y)], fill=CREAM, width=8)
    pts = [("LIÊU", "biên cương"), ("ĐIỀN HỔ", ""), ("VƯƠNG KHÁNH", ""), ("PHƯƠNG LẠP", "Giang Nam")]
    for i, (a, b) in enumerate(pts):
        x = 330 + i * 420; col = RED if i == 3 else GOLD
        d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=col, outline=(0, 0, 0), width=4)
        ct(d, x, y - 95, a, F(54 if len(a) < 9 else 44), WHITE, 6)
        if b: ct(d, x, y + 90, b, F(38, "Bold"), col, 4)
    ct(d, W / 2, 690, "Giặc đánh giặc", F(70), RED, 6)
    ct(d, W / 2, 800, "Thắng hay thua, triều đình đều không lỗ", F(46, "Bold"), WHITE, 5)
    return im


def g_so(W, H, load):
    im = dark_bg(load, "TGA_15", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "CÁI GIÁ CỦA CHIÊU AN", F(66), WHITE, 6)
    for i, (n, t, col) in enumerate((("108", "hảo hán xuống núi", GOLD), ("81", "người đã chết", RED), ("27", "người trở về", CREAM))):
        x = 380 + i * 580
        d.rounded_rectangle([x - 250, 260, x + 250, 660], 30, fill=(20, 14, 10, 225), outline=col, width=8)
        ct(d, x, 420, n, F(190), col, 8)
        ct(d, x, 590, t, F(40, "Bold"), WHITE, 4)
    ct(d, W / 2, 790, "Chết để chứng minh với triều đình rằng họ trung thành", F(44, "Bold"), GOLD, 5)
    return im


def g_su_that(W, H, load):
    im = dark_bg(load, "TGA_16", 0.22); d = ImageDraw.Draw(im)
    ct(d, W / 2, 110, "TIỂU THUYẾT  ≠  SỬ THẬT", F(66), WHITE, 6)
    cols = [("TIỂU THUYẾT THỦY HỬ", PURPLE, ["108 hảo hán", "Đổi cờ, xin chiêu an", "Đánh liền nhiều trận", "Chết vì rượu độc Cao Cầu"]),
            ("SỬ THẬT", BLUE, ["36 người", "Năm 1121 bị đánh bại", "Thuyền bị đốt, hết đường lui", "Thua trận nên đầu hàng"])]
    for i, (t, col, items) in enumerate(cols):
        x = 510 + i * 900
        d.rounded_rectangle([x - 400, 200, x + 400, 310], 22, fill=col)
        ct(d, x, 255, t, F(46), WHITE, 0)
        d.rounded_rectangle([x - 400, 330, x + 400, 800], 22, fill=(20, 14, 10, 220))
        for k, it in enumerate(items):
            ct(d, x, 400 + k * 110, it, F(44 if len(it) < 22 else 38, "Bold"), GOLD if k == 0 else WHITE, 4)
    ct(d, W / 2, 870, "Truyện hay hơn sử thật", F(44, "Bold"), CREAM, 4)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "TGA_03", 0.36); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 170, W / 2 + 150, 240], 12, fill=RED)
    ct(d, W / 2, 205, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 340, "NẾU BẠN LÀ HUYNH ĐỆ LƯƠNG SƠN?", F(70), WHITE, 6)
    for x, t, c in ((520, "XUỐNG NÚI CHIÊU AN", RED), (1400, "Ở LẠI ĐẦM NƯỚC", GREEN)):
        d.rounded_rectangle([x - 380, 500, x + 380, 660], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 580, t, F(54 if len(t) < 16 else 46), WHITE, 0)
    ct(d, W / 2, 580, "hay", F(48, "Bold"), GOLD, 4)
    ct(d, W / 2, 760, "Chiêu an là đường sống, hay là bẫy?", F(48, "Bold"), CREAM, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "TGA_15", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Tiểu thuyết Thủy Hử", "Sử thật: Tống Giang đầu hàng năm 1121",
                           "Nội dung tiểu thuyết được ghi nhãn riêng"]):
        d.text((110, 220 + i * 60), "• " + s, font=F(34, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 520, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 590, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 690, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 790, "Đường sống hay là bẫy?", F(40, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(co=g_co, hai_cach=g_hai_cach, tran=g_tran, so=g_so, su_that=g_su_that, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
TH, ST = "TH", "ST"

PLAN = [
    # Hook (khung dau sang ro, vao thang)
    (0, [S("TGA_13", 0.5, 0.55, 1.0), S("TGA_15", 0.62, 0.62, 1.6, lab=TH)]),
    (1, [S("CHAR_LY_QUY", 0.79, 0.2, 3.0, lab=TH, cap="Tiểu thuyết Thủy Hử")]),
    (2, [S("TGA_09", 0.62, 0.5, 1.4, lab=TH)]),
    (4, [S("TGA_10", 0.6, 0.62, 1.7, lab=TH)]),
    (5, [S("TGA_01", 0.68, 0.55, 1.7, cap="Chiêu an: cứu người hay đổi cách chết?")]),
    # La co
    (7, [S("TGA_04", 0.8, 0.2, 2.2, lab=TH, cap="Lá cờ trên Lương Sơn")]),
    (9, [S("TGA_09", 0.12, 0.2, 2.4, cap="Thế thiên hành đạo · Thay trời hành đạo")]),
    (11, [S("TGA_06", 0.5, 0.35, 1.5, lab=TH)]),
    (12, [S("TGA_04", 0.6, 0.6, 1.3, lab=TH)]),
    (13, [S("TGA_04", 0.15, 0.3, 2.0, lab=TH, cap="Tống Giang đổi cờ"), S("TGA_01", 0.28, 0.2, 2.2)]),
    (16, [G("co")]),
    (18, [S("TGA_01", 0.52, 0.35, 1.8, lab=TH)]),
    (19, [S("TGA_08", 0.6, 0.75, 2.0, lab=TH, cap="Đại ca đã quyết xuống núi")]),
    (20, [S("TGA_03", 0.5, 0.5, 1.1)]),
    # Tong Giang nghi gi
    (21, [S("CHAR_TONG_GIANG", 0.53, 0.2, 3.0, lab=TH, cap="Tống Giang · từng làm áp ti ở huyện")]),
    (22, [S("TGA_12", 0.25, 0.45, 1.8, lab=TH)]),
    (23, [S("TGA_02", 0.45, 0.55, 1.5, lab=TH)]),
    (24, [S("TGA_13", 0.45, 0.75, 1.9, lab=TH, cap="Xóa tội · phong chức · ngẩng đầu làm người")]),
    # Cai bay
    (25, [S("TGA_01", 0.5, 0.5, 1.0)]),
    (27, [S("TGA_01", 0.75, 0.55, 2.0, lab=TH)]),
    (28, [S("TGA_01", 0.25, 0.35, 1.9, lab=TH)]),
    (29, [G("hai_cach")]),
    (32, [S("TGA_07", 0.4, 0.45, 1.6, lab=TH)]),
    # Huynh de phan doi
    (34, [S("TGA_06", 0.8, 0.55, 1.8, lab=TH, cap="Nhiều huynh đệ phản đối")]),
    (35, [S("TGA_12", 0.65, 0.55, 1.7, lab=TH)]),
    (36, [S("TGA_06", 0.42, 0.45, 2.0, lab=TH)]),
    (38, [S("TGA_07", 0.85, 0.55, 2.0, lab=TH)]),
    (39, [S("TGA_02", 0.3, 0.55, 1.8)]),
    # Dai ca thuyet phuc
    (40, [S("TGA_07", 0.33, 0.35, 1.8, lab=TH, cap="Tống Giang là đại ca")]),
    (41, [S("TGA_07", 0.5, 0.55, 1.1, lab=TH)]),
    (42, [S("TGA_04", 0.75, 0.55, 1.7, lab=TH)]),
    (43, [S("TGA_08", 0.75, 0.75, 2.0, lab=TH)]),
    # Cu lat
    (44, [S("TGA_03", 0.2, 0.55, 1.8, cap="Cú lật đau nhất")]),
    (45, [S("TGA_03", 0.6, 0.45, 1.3, lab=TH)]),
    (46, [S("TGA_08", 0.32, 0.75, 2.0, lab=TH, cap="Tự rời nơi an toàn nhất")]),
    # Xuong nui danh tran
    (47, [S("TGA_13", 0.45, 0.72, 1.8, lab=TH, cap="Thành quân triều đình")]),
    (48, [S("TGA_13", 0.5, 0.35, 1.6, lab=TH)]),
    (49, [S("TGA_09", 0.7, 0.55, 1.6, lab=TH)]),
    (50, [G("tran")]),
    (54, [S("TGA_09", 0.3, 0.55, 1.5, lab=TH)]),
    (55, [S("TGA_01", 0.88, 0.5, 2.0, lab=TH)]),
    (56, [S("TGA_10", 0.82, 0.25, 2.0, lab=TH)]),
    (57, [S("TGA_13", 0.5, 0.3, 1.9)]),
    # Khong diem dung
    (58, [S("TGA_05", 0.62, 0.7, 2.0, lab=TH, cap="Phần thưởng: vài lời khen, vài chức nhỏ")]),
    (59, [S("TGA_15", 0.4, 0.75, 2.0, lab=TH)]),
    (60, [S("TGA_02", 0.6, 0.45, 1.8)]),
    (62, [S("TGA_07", 0.2, 0.75, 1.9, lab=TH, cap="Bao nhiêu mạng mới đủ?")]),
    (63, [S("TGA_13", 0.5, 0.5, 1.0)]),
    (64, [S("TGA_09", 0.5, 0.5, 1.0, lab=TH)]),
    (65, [S("TGA_14", 0.22, 0.55, 1.8, lab=TH, cap="Gian thần càng sợ")]),
    # Phuong Lap
    (66, [S("TGA_16", 0.2, 0.8, 2.2, lab=TH, cap="Trận Phương Lạp · Giang Nam")]),
    (67, [S("TGA_10", 0.5, 0.5, 1.0, lab=TH)]),
    (68, [S("TGA_10", 0.8, 0.35, 2.0, lab=TH)]),
    (69, [S("TGA_10", 0.62, 0.7, 2.0, lab=TH)]),
    (70, [S("TGA_15", 0.62, 0.65, 1.8, lab=TH)]),
    (71, [G("so")]),
    (73, [S("TGA_15", 0.5, 0.5, 1.0)]),
    # Ruou doc
    (74, [S("TGA_14", 0.25, 0.5, 1.9, lab=TH, cap="Cao Cầu · rượu độc")]),
    (76, [S("TGA_14", 0.2, 0.42, 2.3, lab=TH)]),
    (77, [S("TGA_14", 0.75, 0.6, 1.8, lab=TH, cap="Tống Giang lừa Lý Quỳ uống rượu độc")]),
    (78, [S("TGA_14", 0.66, 0.6, 2.4, lab=TH)]),
    (79, [S("TGA_13", 0.6, 0.2, 2.2, lab=TH)]),
    # Khong the goi la cuu nguoi
    (80, [S("TGA_15", 0.5, 0.5, 1.1)]),
    (81, [S("TGA_15", 0.42, 0.7, 2.0, cap="108 người → 27 người")]),
    (82, [S("TGA_14", 0.38, 0.5, 2.2)]),
    (83, [S("TGA_07", 0.33, 0.4, 2.0, lab=TH)]),
    (84, [S("TGA_04", 0.33, 0.42, 2.0, lab=TH, cap="Ông tin thật")]),
    (86, [S("TGA_01", 0.55, 0.45, 1.5, lab=TH)]),
    (87, [S("TGA_08", 0.58, 0.75, 2.0, lab=TH)]),
    # Su that
    (88, [S("TGA_11", 0.5, 0.5, 1.0, cap="Nhưng phải tách rõ")]),
    (90, [S("TGA_16", 0.5, 0.8, 2.0, lab=ST)]),
    (91, [S("TGA_03", 0.45, 0.5, 1.4, lab=ST, cap="Sử thật: chỉ ba mươi sáu người")]),
    (93, [S("TGA_04", 0.8, 0.2, 2.2, lab=ST, cap="Không có lá cờ đổi chữ")]),
    (94, [S("TGA_09", 0.7, 0.35, 1.7, lab=ST)]),
    (95, [S("TGA_14", 0.3, 0.55, 1.6, lab=ST, cap="Không có chén rượu độc")]),
    (96, [S("TGA_16", 0.15, 0.8, 2.3, lab=ST, cap="Năm 1121 · bị đánh bại, thuyền bị đốt")]),
    (97, [S("TGA_16", 0.35, 0.8, 2.0, lab=ST, cap="Hàng vì thua trận")]),
    (98, [G("su_that")]),
    # Cau tra loi
    (100, [S("TGA_11", 0.22, 0.6, 1.8, cap="Chiêu an là cái bẫy (trong tiểu thuyết)")]),
    (102, [S("TGA_13", 0.5, 0.45, 1.3, lab=TH)]),
    (103, [S("TGA_05", 0.62, 0.7, 2.1, lab=TH)]),
    (104, [S("TGA_09", 0.55, 0.6, 1.6, lab=TH)]),
    (105, [S("TGA_15", 0.62, 0.62, 1.7, lab=TH)]),
    (106, [S("TGA_14", 0.27, 0.6, 2.4, lab=TH)]),
    # Tin lam
    (107, [S("TGA_07", 0.33, 0.4, 1.7, lab=TH)]),
    (108, [S("TGA_01", 0.55, 0.5, 1.7, lab=TH, cap="Đổi lấy lời hứa rửa sạch tội danh")]),
    (109, [S("TGA_01", 0.9, 0.45, 2.0, lab=TH)]),
    (110, [S("TGA_10", 0.55, 0.6, 1.3, lab=TH)]),
    (111, [S("TGA_15", 0.45, 0.7, 1.7, cap="Đại ca tin lầm, huynh đệ trả giá bằng mạng")]),
    (112, [S("TGA_04", 0.8, 0.2, 2.0, lab=TH)]),
    (113, [S("TGA_08", 0.75, 0.75, 2.0, lab=TH)]),
    # Binh luan + ket
    (114, [S("TGA_03", 0.35, 0.5, 1.3), G("binh_luan")]),
    (116, [G("end", end=True)]),
]

CLIPS = {}   # brief: khong Shorts, khong ban doc
FOCUS = {}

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

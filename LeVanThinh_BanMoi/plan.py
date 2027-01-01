"""Ke hoach dung: LeVanThinh_BanMoi - 1 tam luoi bat Thai su: Le Van Thinh hoa ho hay bi thanh trung?
Brief: MOT video ngang duy nhat, khong Shorts, khong ban doc; audio nguyen file (khong chen khoang lang)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "LeVanThinh_BanMoi"
FPS = 30
HOOK = ("1 TẤM LƯỚI BẮT THÁI SƯ", "HÓA HỔ HAY BỊ THANH TRỪNG?")
KEYS = ["Lê Văn Thịnh", "Mục Thận", "Lý Nhân Tông", "Hồ Tây", "Dâm Đàm", "hồ Dâm Đàm", "Thái sư", "triều Lý", "nhà Lý",
        "Thao Giang", "Đại Việt sử lược", "Đại Việt sử ký toàn thư", "Hồ Sơ Lịch Sử", "con hổ", "một con hổ", "hổ",
        "hóa hổ", "hóa thành hổ", "tấm lưới", "sương mù", "mưu phản", "mưu giết vua", "giết vua", "cướp ngôi",
        "phép thuật", "phạm thượng", "mất đầu", "cứu vua", "quyền thần", "thanh trừng", "hung khí", "áp sát",
        "bị đày", "đày", "phong quan", "bản án làm sẵn", "sớm hơn", "đời sau", "hàng trăm năm", "bá quan",
        "đỗ đầu", "cú lật", "bị loại bỏ", "loại bỏ", "không đứng vững", "nghịch lý", "phóng mác", "quăng lưới"]

NEN = "nen_toi"
NEN_DB = -27
PAUSE_PARA = 0.0   # brief: am thanh nguyen file, mot mach -> khong chen them khoang lang
PAUSE = {}
SFX = [(33, 0.4, "kim_loai", -19), (36, 0.0, "whoosh", -18), (54, 0.0, "impact", -16), (60, 0.0, "whoosh", -18),
       (84, 0.0, "impact", -17), (106, 0.0, "whoosh", -18), (113, 0.0, "tim", -20)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.3, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, BLUE, GREEN, GREY = (255, 210, 58), (200, 50, 43), (40, 110, 190), (40, 140, 80), (120, 120, 120)
CREAM, WHITE, ORANGE = (246, 231, 176), (255, 255, 255), (190, 110, 30)


def g_moc(W, H, load):
    im = dark_bg(load, "LVT_08", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "TỪ ĐỈNH CAO ĐẾN TẤM LƯỚI", F(66), GOLD, 6)
    y = 470; d.line([(200, y), (1720, y)], fill=CREAM, width=8)
    pts = [("1075", "Đỗ đầu", "khoa thi"), ("THÁI SƯ", "Đứng đầu", "bá quan nhà Lý"),
           ("1096", "Hồ Dâm Đàm", "bị bắt trong lưới"), ("SAU ĐÓ", "Bị đày", "đi Thao Giang")]
    for i, (a, b, c) in enumerate(pts):
        x = 330 + i * 420
        col = RED if i >= 2 else GOLD
        d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=col, outline=(0, 0, 0), width=4)
        ct(d, x, y - 100, a, F(64 if len(a) < 6 else 52), WHITE, 6)
        ct(d, x, y + 95, b, F(46 if len(b) < 9 else 40), col, 5)
        ct(d, x, y + 160, c, F(32, "Bold"), WHITE, 4)
    ct(d, W / 2, 790, "Người ở đỉnh cao quyền lực, chỉ dưới vua", F(46, "Bold"), CREAM, 4)
    return im


def g_sach(W, H, load):
    im = dark_bg(load, "LVT_12", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "CON HỔ BƯỚC VÀO CÂU CHUYỆN RẤT MUỘN", F(60), GOLD, 6)
    rows = [("Đại Việt sử lược", "bộ sử sớm hơn", "KHÔNG CÓ HỔ", GREEN),
            ("Đại Việt sử ký toàn thư", "viết về sau, cách hàng trăm năm", "CÓ HỔ", RED)]
    for i, (a, b, c, col) in enumerate(rows):
        x = 530 + i * 860
        d.rounded_rectangle([x - 380, 260, x + 380, 720], 28, fill=(20, 14, 10, 225), outline=col, width=8)
        ct(d, x, 350, a, F(50 if len(a) < 18 else 44), WHITE, 4)
        ct(d, x, 435, b, F(34, "Bold"), CREAM, 0)
        d.rounded_rectangle([x - 260, 540, x + 260, 660], 24, fill=col)
        ct(d, x, 600, c, F(58), WHITE, 0)
    ct(d, W / 2, 490, "→", F(90), GOLD, 5)
    ct(d, W / 2, 790, "Không hóa hổ · Không phép thuật · Chỉ có thuyền áp sát và hung khí", F(40, "Bold"), GOLD, 5)
    return im


def g_hai_ban(W, H, load):
    im = dark_bg(load, "LVT_16", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 120, "HAI PHIÊN BẢN CỦA CÙNG MỘT VỤ ÁN", F(62), WHITE, 6)
    cols = [("PHIÊN BẢN SỚM HƠN", "Đại Việt sử lược", GREEN,
             ["Sương mù", "Một con thuyền áp sát", "Có hung khí", "Thái sư bị bắt", "Bị đày đi Thao Giang"]),
            ("PHIÊN BẢN ĐỜI SAU", "Đại Việt sử ký toàn thư", RED,
             ["Sương mù", "Một con hổ áp sát", "Tấm lưới quăng xuống", "Hổ biến thành Thái sư", "Không cần xét hỏi thêm"])]
    for i, (t, s, col, items) in enumerate(cols):
        x = 510 + i * 900
        d.rounded_rectangle([x - 400, 210, x + 400, 330], 22, fill=col)
        ct(d, x, 250, t, F(44), WHITE, 0)
        ct(d, x, 302, s, F(30, "Bold"), (255, 246, 225), 0)
        d.rounded_rectangle([x - 400, 350, x + 400, 800], 22, fill=(20, 14, 10, 215))
        for k, it in enumerate(items):
            yy = 405 + k * 88
            hot = (k in (1, 3)) and i == 1
            ct(d, x, yy, it, F(46, "Bold"), GOLD if hot else WHITE, 4)
    return im


def g_ba_nguoi(W, H, load):
    im = dark_bg(load, "LVT_14", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "BA NGƯỜI TRONG VỤ ÁN", F(72), WHITE, 6)
    for i, (t1, t2, col) in enumerate((("MỤC THẬN", "được thưởng", BLUE), ("LÊ VĂN THỊNH", "bị đày", RED),
                                       ("LÝ NHÂN TÔNG", "là vua", ORANGE))):
        x = 380 + i * 580
        d.rounded_rectangle([x - 265, 300, x + 265, 560], 28, fill=col + (235,), outline=(0, 0, 0), width=6)
        ct(d, x, 390, t1, F(52 if len(t1) < 10 else 44), WHITE, 4)
        ct(d, x, 480, t2, F(42, "Bold"), CREAM, 0)
    d.rounded_rectangle([W / 2 - 560, 620, W / 2 + 560, 800], 28, fill=(20, 14, 10, 230), outline=GOLD, width=6)
    ct(d, W / 2, 680, "CON HỔ", F(56), GOLD, 5)
    ct(d, W / 2, 750, "không ai kiểm chứng được", F(44, "Bold"), WHITE, 4)
    return im


def g_lap_truong(W, H, load):
    im = dark_bg(load, "LVT_13", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "LẬP TRƯỜNG HỒ SƠ LỊCH SỬ", F(66), GOLD, 6)
    d.rounded_rectangle([200, 270, 880, 570], 30, fill=(70, 70, 70, 220), outline=(0, 0, 0), width=6)
    ct(d, 540, 375, "VỤ ÁN", F(54), (220, 220, 220), 4)
    ct(d, 540, 465, "PHÉP THUẬT", F(58), (220, 220, 220), 4)
    d.rounded_rectangle([1040, 240, 1720, 610], 30, fill=RED + (240,), outline=GOLD, width=8)
    ct(d, 1380, 300, "NGHIÊNG VỀ", F(38, "Bold"), GOLD, 0)
    ct(d, 1380, 405, "THANH TRỪNG", F(66), WHITE, 5)
    ct(d, 1380, 505, "QUYỀN THẦN", F(66), WHITE, 5)
    ct(d, 960, 420, "<", F(110), GOLD, 6)
    ct(d, W / 2, 715, "Thuyền áp sát + hung khí: có trong ghi chép sớm hơn", F(42, "Bold"), WHITE, 4)
    ct(d, W / 2, 785, "Hóa hổ: chỉ có trong sử đời sau", F(42, "Bold"), GOLD, 4)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "LVT_03", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 170, W / 2 + 150, 240], 12, fill=RED)
    ct(d, W / 2, 205, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 340, "LỰA CHỌN CỦA BẠN?", F(80), WHITE, 6)
    for x, t, c in ((520, "MƯU PHẢN THẬT", RED), (1400, "THANH TRỪNG QUYỀN THẦN", BLUE)):
        d.rounded_rectangle([x - 380, 500, x + 380, 660], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 580, t, F(54 if len(t) < 16 else 44), WHITE, 0)
    ct(d, W / 2, 580, "hay", F(48, "Bold"), GOLD, 4)
    ct(d, W / 2, 760, "Để lại ở phần bình luận", F(48, "Bold"), CREAM, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "LVT_15", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Đại Việt sử lược", "Đại Việt sử ký toàn thư",
                           "Vai \"bạn\" (Mục Thận) có phần hư cấu"]):
        d.text((110, 220 + i * 60), "• " + s, font=F(34, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 520, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 590, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 690, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 790, "Mưu phản hay thanh trừng?", F(40, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(moc=g_moc, sach=g_sach, hai_ban=g_hai_ban, ba_nguoi=g_ba_nguoi, lap_truong=g_lap_truong,
           binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST, TT = "HC", "ST", "TT"
SL, TTH = "Đại Việt sử lược", "Đại Việt sử ký toàn thư"

PLAN = [
    # Hook
    (0, [S("LVT_01")]),
    (1, [S("LVT_16", 0.55, 0.55, 1.3)]),
    (2, [S("LVT_05", 0.47, 0.6, 1.8, cap="Thái sư Lê Văn Thịnh")]),
    (3, [S("LVT_05", 0.35, 0.45, 1.3)]),
    (4, [S("LVT_12", 0.5, 0.6, 1.5, cap="Bộ sử sớm hơn: không nhắc tới con hổ")]),
    (5, [S("LVT_03")]),
    # Ban la Muc Than
    (6, [S("LVT_01", 0.4, 0.5, 1.6, lab=HC, cap="Bạn là Mục Thận · hồ Dâm Đàm")]),
    (8, [S("LVT_06", 0.2, 0.55, 1.9, lab=HC), S("LVT_06", 0.72, 0.45, 1.8, lab=HC)]),
    (10, [S("LVT_10", 0.8, 0.5, 1.9, lab=HC, cap="Cứu vua: được thưởng")]),
    (11, [S("LVT_04", 0.35, 0.6, 1.8, lab=HC, cap="Phạm thượng: mất đầu")]),
    (12, [S("LVT_15", 0.2, 0.55, 1.7, lab=HC)]),
    # So phan Le Van Thinh
    (13, [S("LVT_08", 0.27, 0.35, 2.2)]),
    (14, [S("LVT_04", 0.82, 0.4, 1.8)]),
    (15, [S("LVT_03", 0.72, 0.5, 1.8)]),
    (16, [S("LVT_13", 0.62, 0.45, 1.6)]),
    (17, [S("LVT_13", 0.62, 0.38, 2.0, cap="Mưu phản bằng phép thuật hay quyền thần bị loại bỏ?")]),
    (18, [S("LVT_09", 0.5, 0.7, 1.6)]),
    # Nghich ly
    (19, [S("LVT_07", 0.25, 0.6, 1.8, lab=ST, cap="Năm 1075 · đỗ đầu khoa thi")]),
    (20, [G("moc")]),
    (23, [S("LVT_08", 0.3, 0.4, 1.7)]),
    (24, [S("LVT_04", 0.82, 0.4, 1.9)]),
    (25, [S("LVT_05", 0.5, 0.6, 1.4)]),
    # Nam 1096
    (26, [S("CHAR_LY_NHAN_TONG", 0.5, 0.25, 2.0, cap="Năm 1096 · hồ Dâm Đàm, nay là Hồ Tây")]),
    (28, [S("LVT_02", 0.3, 0.55, 1.7, cap="Vua Lý Nhân Tông ngự thuyền xem đánh cá")]),
    (29, [S("LVT_02", 0.75, 0.55, 1.8, lab=HC)]),
    (30, [S("LVT_03")]),
    (31, [S("LVT_03", 0.3, 0.4, 1.7)]),
    (32, [S("LVT_03", 0.72, 0.5, 2.0)]),
    # Quang luoi
    (33, [S("LVT_04", 0.4, 0.6, 1.5)]),
    (34, [S("LVT_01", 0.45, 0.5, 1.4, lab=HC)]),
    (36, [S("LVT_04", 0.82, 0.4, 1.9, lab=TT, cap="Theo chuyện đời sau kể lại")]),
    (37, [S("LVT_16", 0.6, 0.5, 1.6, lab=TT)]),
    (38, [S("LVT_03", 0.5, 0.5, 1.1)]),
    (40, [S("LVT_01", 0.82, 0.4, 1.9)]),
    # Ket toi
    (41, [S("LVT_13")]),
    (42, [S("LVT_13", 0.62, 0.42, 1.8, lab=ST, cap="Tội: học phép thuật, hóa hổ, mưu giết vua")]),
    (44, [S("LVT_04", 0.38, 0.6, 1.7)]),
    (45, [S("LVT_13", 0.85, 0.6, 1.8)]),
    (46, [S("LVT_09", 0.5, 0.7, 1.5, lab=ST, cap="Bị đày đi Thao Giang")]),
    (47, [S("LVT_15", 0.7, 0.5, 1.5)]),
    # Muc Than duoc phong quan
    (48, [S("LVT_10", 0.8, 0.5, 1.9, lab=HC, cap="Mục Thận được phong quan")]),
    (50, [S("LVT_10", 0.25, 0.5, 1.8)]),
    (51, [S("LVT_11", 0.3, 0.6, 1.8, lab=HC)]),
    (53, [S("LVT_15", 0.18, 0.55, 1.9, lab=HC)]),
    # Cu lat: sach su
    (54, [S("LVT_12", 0.5, 0.5, 1.0)]),
    (55, [S("LVT_12", 0.3, 0.78, 2.0, lab=ST, src=SL, cap="Thuyền áp sát · có hung khí")]),
    (56, [S("LVT_09", 0.5, 0.7, 1.6, lab=ST, src=SL)]),
    (60, [G("sach")]),
    (62, [S("LVT_12", 0.42, 0.72, 1.7)]),
    # Con ho tu dau ra
    (63, [S("LVT_16", 0.55, 0.5, 1.4)]),
    (65, [S("LVT_12", 0.75, 0.45, 1.8)]),
    (67, [S("LVT_05", 0.47, 0.62, 2.0)]),
    (68, [S("LVT_12", 0.45, 0.75, 1.5), S("LVT_13", 0.5, 0.5, 1.1)]),
    # Cong bang
    (70, [S("LVT_03", 0.5, 0.5, 1.1)]),
    (72, [S("LVT_06", 0.72, 0.45, 1.7, lab=ST, src=SL, cap="Thuyền áp sát · có hung khí"), S("LVT_03", 0.72, 0.5, 1.9)]),
    (74, [S("LVT_04", 0.38, 0.6, 1.8)]),
    (75, [S("LVT_01", 0.4, 0.5, 1.5, lab=HC)]),
    (76, [S("LVT_13", 0.62, 0.45, 1.5)]),
    # Ban an lam san
    (78, [S("LVT_16")]),
    (80, [S("LVT_16", 0.45, 0.55, 2.0)]),
    (81, [S("LVT_05", 0.47, 0.62, 1.9)]),
    (83, [S("LVT_16", 0.6, 0.55, 1.6, cap="Con hổ: bản án làm sẵn")]),
    # Hai phien ban
    (85, [S("LVT_12", 0.5, 0.5, 1.1)]),
    (86, [G("hai_ban")]),
    (90, [S("LVT_13", 0.5, 0.5, 1.0)]),
    (91, [S("LVT_04", 0.82, 0.4, 1.8)]),
    # Thao Giang
    (92, [S("LVT_09", 0.5, 0.7, 1.4, cap="Đày đi Thao Giang")]),
    (94, [S("LVT_13", 0.62, 0.4, 1.9)]),
    (95, [S("LVT_13", 0.2, 0.5, 1.7)]),
    (96, [S("LVT_15", 0.7, 0.5, 1.4)]),
    # Muc Than o lai
    (97, [S("LVT_15", 0.2, 0.55, 1.6, lab=HC)]),
    (99, [S("LVT_10", 0.8, 0.5, 1.9, lab=HC)]),
    (100, [S("LVT_10", 0.25, 0.5, 1.8)]),
    (101, [S("LVT_12", 0.42, 0.72, 1.8)]),
    (102, [S("LVT_09", 0.5, 0.7, 1.6)]),
    (103, [G("ba_nguoi")]),
    # Lap truong
    (106, [G("lap_truong")]),
    (108, [S("LVT_06", 0.72, 0.45, 1.6, lab=ST, src=SL)]),
    (109, [S("LVT_12", 0.45, 0.75, 1.6, lab=ST, src=TTH)]),
    (110, [S("LVT_13", 0.62, 0.42, 1.6)]),
    (111, [S("LVT_16", 0.55, 0.5, 1.2)]),
    (112, [S("LVT_05", 0.47, 0.6, 1.7)]),
    # Binh luan + ket
    (113, [S("LVT_03", 0.5, 0.5, 1.1), G("binh_luan")]),
    (115, [G("end", end=True)]),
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

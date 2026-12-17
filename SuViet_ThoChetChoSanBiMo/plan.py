"""Ke hoach dung: Su Viet - Tho chet cho san bi nau, bi kich cong than nha Hau Le."""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "SuViet_ThoChetChoSanBiMo"
FPS = 30
HOOK = ("BI KỊCH CÔNG THẦN NHÀ HẬU LÊ", "THỎ CHẾT, CHÓ SĂN BỊ NẤU?")
KEYS = ["Lê Lợi", "Lê Thái Tổ", "Hậu Lê", "nhà Hậu Lê", "quân Minh", "Bình Ngô Đại Cáo", "Đại Việt Sử Ký Toàn Thư", "Toàn Thư",
        "Ngô Sĩ Liên", "Trần Nguyên Hãn", "Trần Nguyên Đán", "Tư đồ", "nhà Trần", "Tả tướng quốc", "Sơn Đông", "Lập Thạch",
        "Nguyễn Trãi", "Lam Sơn", "Phạm Văn Xảo", "Thái bảo", "Lê Khả", "Mộc Thạnh", "Vân Nam", "Liễu Thăng",
        "Lê Tư Tề", "Lê Nguyên Long", "Lê Thái Tông", "Thái Tông", "Lê Sát", "Lê Ngân", "Côn Sơn", "Nguyễn Thị Lộ",
        "Lễ nghi học sĩ", "Chí Linh", "Lệ Chi Viên", "vườn vải", "Gia Bình", "Bắc Ninh", "tru di", "ba họ",
        "Lê Thánh Tông", "minh oan", "Nguyễn Anh Vũ", "Ức Trai", "sao Khuê", "thỏ khôn chết", "chó săn bị nấu",
        "đa nghi", "hay giết", "mưu phản", "chuyên quyền", "nghi kỵ", "lời gièm", "Hồ Sơ Lịch Sử"]

import os as _os
FONT = _os.environ.get("HSLS_FONT", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "font", "Montserrat.ttf"))
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, GREEN, BLUE, PURPLE = (255, 210, 58), (200, 50, 43), (40, 140, 80), (40, 90, 170), (110, 60, 140)
CREAM = (246, 231, 176)


def g_tho_khon(W, H, load):
    im = dark_bg(load, "LS_17", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 190, 220, W / 2 + 190, 290], 12, fill=RED)
    ct(d, W / 2, 255, "NGƯỜI XƯA CÓ CÂU", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 450, "THỎ KHÔN CHẾT", F(110), (255, 255, 255), 7)
    ct(d, W / 2, 620, "CHÓ SĂN BỊ NẤU", F(110), GOLD, 7)
    d.line([(W / 2 - 300, 760), (W / 2 + 300, 760)], fill=CREAM, width=4)
    ct(d, W / 2, 830, "Bi kịch công thần nhà Hậu Lê", F(44, "Bold"), CREAM, 4)
    return im


def g_ngo_si_lien(W, H, load):
    im = dark_bg(load, "LS_03", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "SỬ THẦN NGÔ SĨ LIÊN NHẬN XÉT", F(60), GOLD, 6)
    d.rounded_rectangle([260, 270, 1660, 470], 24, fill=(20, 14, 10, 215), outline=GREEN, width=6)
    ct(d, W / 2, 330, "Lê Lợi", F(40, "Bold"), (200, 230, 200), 0)
    ct(d, W / 2, 405, "có công dựng nước rất lớn", F(62), (255, 255, 255), 4)
    d.rounded_rectangle([260, 530, 1660, 760], 24, fill=(20, 14, 10, 215), outline=RED, width=6)
    ct(d, W / 2, 600, "nhưng", F(40, "Bold"), (240, 190, 180), 0)
    ct(d, W / 2, 685, "“đa nghi, hay giết, đó là chỗ kém”", F(62), GOLD, 4)
    ct(d, W / 2, 820, "Nguồn: Đại Việt Sử Ký Toàn Thư", F(36, "Bold"), CREAM, 4)
    return im


def g_ho_hang(W, H, load):
    im = dark_bg(load, "LS_11", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 120, "HAI NGƯỜI CHÁU CỦA MỘT VỊ TƯ ĐỒ", F(60), GOLD, 6)
    d.rounded_rectangle([W / 2 - 330, 220, W / 2 + 330, 400], 24, fill=(90, 60, 30, 235), outline=(0, 0, 0), width=5)
    ct(d, W / 2, 285, "TRẦN NGUYÊN ĐÁN", F(56), (255, 255, 255), 4)
    ct(d, W / 2, 355, "Tư đồ nhà Trần", F(36, "Bold"), CREAM, 0)
    for x, t1, t2, col in ((520, "TRẦN NGUYÊN HÃN", "cháu nội", RED), (1400, "NGUYỄN TRÃI", "cháu ngoại", BLUE)):
        d.line([(W / 2, 400), (W / 2, 480), (x, 480), (x, 600)], fill=GOLD, width=8, joint="curve")
        ct(d, x, 545, t2, F(40, "Bold"), GOLD, 4)
        d.rounded_rectangle([x - 330, 600, x + 330, 760], 24, fill=col + (235,), outline=(0, 0, 0), width=5)
        ct(d, x, 680, t1, F(54 if len(t1) < 12 else 48), (255, 255, 255), 4)
    ct(d, W / 2, 830, "Hai người tài giỏi nhất của khởi nghĩa Lam Sơn là anh em họ", F(40, "Bold"), (255, 255, 255), 4)
    return im


def g_binh_ngo(W, H, load):
    im = dark_bg(load, "LS_18", 0.26); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 220, 200, W / 2 + 220, 270], 12, fill=RED)
    ct(d, W / 2, 235, "BÌNH NGÔ ĐẠI CÁO", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 430, "“Đem đại nghĩa để thắng hung tàn,", F(70), (255, 255, 255), 6)
    ct(d, W / 2, 560, "lấy chí nhân để thay cường bạo”", F(70), GOLD, 6)
    ct(d, W / 2, 720, "Nguyễn Trãi", F(48, "Bold"), CREAM, 4)
    return im


def g_gia_thuyet(W, H, load):
    im = dark_bg(load, "LS_20", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "VỤ ÁN LỆ CHI VIÊN", F(72), GOLD, 6)
    ct(d, W / 2, 230, "Những giả thuyết", F(44, "Bold"), CREAM, 4)
    for x, t1, t2, col in ((560, "GIẢ THUYẾT 1", "Vua mất vì\nbệnh đột ngột", BLUE), (1360, "GIẢ THUYẾT 2", "Âm mưu của các\nphe trong cung", RED)):
        d.rounded_rectangle([x - 340, 330, x + 340, 730], 26, fill=(20, 14, 10, 220), outline=col, width=8)
        d.rectangle([x - 332, 338, x + 332, 430], fill=col)
        ct(d, x, 384, t1, F(46), (255, 255, 255), 0)
        for k, ln in enumerate(t2.split("\n")):
            ct(d, x, 540 + k * 80, ln, F(54), (255, 255, 255), 4)
    ct(d, W / 2, 810, "Sử sách không cho câu trả lời", F(50, "Bold"), GOLD, 5)
    return im


def g_thoi_gian(W, H, load):
    im = dark_bg(load, "LS_24", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "MƯỜI BỐN NĂM NGÃ XUỐNG", F(70), GOLD, 6)
    y = 540; d.line([(110, y), (1810, y)], fill=CREAM, width=8)
    pts = [("1428", "Lê Lợi", "lên ngôi", GOLD), ("1429", "Trần Nguyên Hãn", "gieo mình xuống sông", RED),
           ("đầu 1430", "Phạm Văn Xảo", "bị giết", RED), ("1433", "Lê Lợi", "qua đời", (200, 200, 200)),
           ("1437", "Lê Sát, Lê Ngân", "bị ban chết", RED), ("1442", "Nguyễn Trãi", "Lệ Chi Viên", RED),
           ("1464", "Lê Thánh Tông", "minh oan", GREEN)]
    for i, (a, b, c, col) in enumerate(pts):
        x = 180 + i * 260
        d.ellipse([x - 24, y - 24, x + 24, y + 24], fill=col, outline=(0, 0, 0), width=4)
        ct(d, x, y - (80 if i % 2 == 0 else 190), a, F(52), (255, 255, 255), 4)
        yy = y + (80 if i % 2 == 0 else 190)
        ct(d, x, yy, b, F(36 if len(b) < 12 else 31, "Black"), col if col != (200, 200, 200) else (230, 230, 230), 4)
        ct(d, x, yy + 48, c, F(30, "Bold"), CREAM, 3)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "LS_24", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 190, W / 2 + 150, 260], 12, fill=RED)
    ct(d, W / 2, 225, "BÌNH LUẬN", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 370, "BI KỊCH CÔNG THẦN LÀ DO ĐÂU?", F(74), (255, 255, 255), 6)
    for x, t1, t2, c in ((520, "LỖI CỦA", "SỰ ĐA NGHI", PURPLE), (1400, "CÁI GIÁ CỦA", "NGAI VÀNG", RED)):
        d.rounded_rectangle([x - 330, 510, x + 330, 720], 30, fill=c, outline=(0, 0, 0), width=5)
        ct(d, x, 570, t1, F(40, "Bold"), CREAM, 0)
        ct(d, x, 650, t2, F(60), (255, 255, 255), 0)
    ct(d, W / 2, 615, "hay", F(48, "Bold"), GOLD, 4)
    ct(d, W / 2, 800, "Để lại suy nghĩ của bạn ở phần bình luận", F(42, "Bold"), CREAM, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "LS_24", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Đại Việt Sử Ký Toàn Thư (kỷ nhà Lê)", "Ngô Sĩ Liên – lời bàn trong Toàn Thư",
                           "Nguyễn Trãi – Bình Ngô Đại Cáo"]):
        d.text((110, 220 + i * 56), "• " + s, font=F(32, "Bold"), fill=CREAM)
    d.rounded_rectangle([1160, 540, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1480, 590, "HỒ SƠ TIẾP THEO", F(30, "Bold"), (212, 169, 58), 0)
    ct(d, 1480, 690, "MẶT TỐI TAM QUỐC", F(58), (255, 255, 255), 0)
    ct(d, 1480, 790, "nạn đói", F(48, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(52), fill=CREAM)
    return im


GFX = dict(tho_khon=g_tho_khon, ngo_si_lien=g_ngo_si_lien, ho_hang=g_ho_hang, binh_ngo=g_binh_ngo,
           gia_thuyet=g_gia_thuyet, thoi_gian=g_thoi_gian, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
DN, ST = "DN", "ST"
TT = "Đại Việt Sử Ký Toàn Thư"

# Luu y: LS_16 co mot la co hien dai o goc tren ben phai -> khong dung khung toan canh, chi cat phan trai/giua.
PLAN = [
    (0, [S("LS_01"), S("LS_01", 0.38, 0.38, 1.7, cap="Năm 1428 · kháng chiến chống Minh kết thúc")]),
    (1, [S("LS_01", 0.4, 0.4, 1.4, cap="Lê Lợi lên ngôi · nhà Hậu Lê")]),
    (2, [S("LS_02", 0.2, 0.45, 1.8), S("LS_09", 0.52, 0.42, 1.6)]),
    (3, [S("LS_02", 0.53, 0.45, 1.8, cap="Người viết Bình Ngô Đại Cáo")]),
    (4, [S("LS_02", 0.86, 0.55, 1.8), S("LS_01", 0.85, 0.3, 1.7)]),
    (5, [S("LS_17", 0.75, 0.62, 1.8)]),
    (6, [G("tho_khon")]),
    (7, [S("LS_03"), S("LS_03", 0.55, 0.7, 1.7, cap="Đại Việt Sử Ký Toàn Thư")]),
    (8, [S("LS_04", cap="Triều đình năm 1428")]),
    (9, [S("LS_04", 0.3, 0.32, 1.8)]),
    (10, [S("LS_04", 0.55, 0.5, 1.6), S("LS_06", 0.6, 0.5, 1.4)]),
    (11, [S("LS_04", 0.47, 0.52, 1.9, cap="Dòng máu tôn thất nhà Trần")]),
    (12, [S("LS_06")]),
    (13, [S("LS_05"), S("LS_05", 0.72, 0.4, 1.7)]),
    (14, [S("LS_03", 0.3, 0.45, 1.7, cap="Sử thần Ngô Sĩ Liên")]),
    (15, [G("ngo_si_lien")]),
    (16, [S("LS_09")]),
    (17, [S("LS_11", 0.22, 0.5, 1.8, cap="Cháu nội Tư đồ Trần Nguyên Đán")]),
    (18, [S("LS_06", 0.22, 0.5, 1.7, cap="Trần Nguyên Hãn"), S("LS_06", 0.8, 0.5, 1.6)]),
    (19, [S("LS_04", 0.47, 0.55, 1.6, cap="Tả tướng quốc")]),
    (20, [S("LS_05", 0.3, 0.5, 1.6)]),
    (21, [S("LS_07", cap="Sơn Đông, Lập Thạch"), S("LS_07", 0.3, 0.5, 1.7)]),
    (22, [S("LS_08"), S("LS_08", 0.62, 0.45, 1.7)]),
    (23, [S("LS_08", 0.85, 0.45, 1.8, cap="Năm 1429"), S("LS_09", 0.2, 0.7, 1.7)]),
    (24, [S("LS_09", 0.52, 0.42, 1.4, mode="in")]),
    (25, [S("LS_09", 0.52, 0.35, 1.9, src=TT), S("LS_09", 0.8, 0.5, 1.7)]),
    (26, [S("LS_10"), S("LS_10", 0.7, 0.75, 1.8)]),
    (27, [S("LS_11")]),
    (28, [G("ho_hang")]),
    (30, [S("LS_11", 0.5, 0.5, 1.6)]),
    (31, [S("LS_11", 0.8, 0.5, 1.8), S("LS_02", 0.53, 0.45, 1.6)]),
    (32, [S("LS_12", cap="Thái bảo Phạm Văn Xảo")]),
    (33, [S("LS_12", 0.25, 0.6, 1.7, cap="Chặn viện binh Mộc Thạnh")]),
    (34, [S("LS_12", 0.7, 0.6, 1.7)]),
    (35, [S("LS_13"), S("LS_13", 0.25, 0.45, 1.8, cap="Bị khép tội mưu phản")]),
    (36, [S("LS_13", 0.75, 0.75, 1.8)]),
    (37, [S("LS_13", 0.7, 0.35, 1.6)]),
    (38, [S("LS_12", 0.5, 0.5, 1.2, mode="pan_l")]),
    (39, [S("LS_14", 0.75, 0.25, 1.8, cap="Năm 1433 · Lê Lợi qua đời")]),
    (40, [S("LS_05", 0.3, 0.5, 1.5), S("LS_14")]),
    (41, [S("LS_14", 0.32, 0.55, 1.9, cap="Lê Thái Tông · khoảng 10 tuổi")]),
    (42, [S("LS_14", 0.55, 0.35, 1.7, cap="Phụ chính Lê Sát")]),
    (43, [S("LS_15"), S("LS_15", 0.3, 0.5, 1.8)]),
    (44, [S("LS_15", 0.75, 0.6, 1.7)]),
    (45, [S("LS_04", 0.7, 0.68, 1.8), S("LS_15", 0.62, 0.45, 1.6)]),
    (46, [S("LS_17")]),
    (47, [S("LS_16", 0.25, 0.4, 1.8)]),
    (48, [S("LS_16", 0.3, 0.5, 1.5, cap="Năm 1437 · Lê Sát bị ban chết"), S("LS_16", 0.45, 0.6, 1.9)]),
    (49, [S("LS_14", 0.45, 0.4, 1.8, cap="Lê Ngân")]),
    (50, [S("LS_17", 0.25, 0.5, 1.7)]),
    (51, [S("LS_17", 0.75, 0.62, 1.6)]),
    (52, [S("LS_04", 0.7, 0.65, 1.7)]),
    (53, [S("LS_15", 0.5, 0.5, 1.2)]),
    (54, [S("LS_18", cap="Côn Sơn")]),
    (55, [S("LS_18", 0.3, 0.6, 1.7), S("LS_18", 0.5, 0.5, 1.8, cap="Bà Nguyễn Thị Lộ")]),
    (56, [S("LS_19", cap="Tháng 8 năm 1442"), S("LS_19", 0.3, 0.45, 1.7)]),
    (57, [S("LS_19", 0.8, 0.5, 1.8)]),
    (58, [S("LS_20", cap="Lệ Chi Viên · vườn vải")]),
    (59, [S("LS_20", 0.62, 0.5, 1.7)]),
    (60, [S("LS_20", 0.35, 0.8, 1.8, cap="Vua mới 18 tuổi")]),
    (61, [S("LS_22")]),
    (62, [S("LS_21"), S("LS_21", 0.2, 0.45, 1.7)]),
    (63, [S("LS_21", 0.55, 0.5, 1.8, cap="Tru di ba họ"), S("LS_21", 0.75, 0.7, 1.8)]),
    (64, [G("binh_ngo")]),
    (65, [S("LS_22", 0.25, 0.55, 1.7)]),
    (66, [G("gia_thuyet")]),
    (68, [S("LS_22", 0.55, 0.65, 1.7)]),
    (69, [S("LS_20", 0.5, 0.5, 1.2, mode="pan_r")]),
    (70, [S("LS_23")]),
    (71, [S("LS_23", 0.5, 0.6, 1.6, cap="Năm 1464 · Lê Thánh Tông minh oan")]),
    (72, [S("LS_23", 0.2, 0.3, 1.8)]),
    (73, [S("LS_23", 0.82, 0.38, 1.8, cap="“Lòng Ức Trai sáng như sao Khuê”")]),
    (74, [S("LS_24", 0.18, 0.45, 1.7, cap="Đền thờ Trần Nguyên Hãn"), S("LS_24")]),
    (75, [G("thoi_gian")]),
    (76, [S("LS_09", 0.52, 0.45, 1.5)]),
    (77, [S("LS_05", 0.72, 0.4, 1.6), S("LS_21", 0.2, 0.45, 1.5)]),
    (78, [S("LS_24", 0.85, 0.6, 1.7), S("LS_03", 0.55, 0.7, 1.5)]),
    (79, [G("binh_luan")]),
    (80, [S("LS_24", 0.5, 0.5, 1.1, mode="out"), G("end", end=True)]),
]

CLIPS = {
    1: dict(a=0.8, b=36.6, head="DỰNG NÊN NHÀ HẬU LÊ\nRỒI LẦN LƯỢT NGÃ XUỐNG"),
    2: dict(a=87.6, b=139.5, head="TRẦN NGUYÊN HÃN\nVÌ SAO GIEO MÌNH XUỐNG SÔNG?"),
    3: dict(a=261.2, b=315.9, head="ĐÊM LỆ CHI VIÊN\nNỖI OAN NGUYỄN TRÃI"),
}
FOCUS = {"LS_01": (0.3, 0.6), "LS_02": (0.2, 0.85), "LS_03": (0.3, 0.6), "LS_04": (0.3, 0.7), "LS_05": (0.3, 0.7),
         "LS_06": (0.2, 0.6), "LS_07": (0.3, 0.7), "LS_08": (0.35, 0.65), "LS_09": (0.45, 0.6), "LS_10": (0.35, 0.7),
         "LS_11": (0.22, 0.8), "LS_12": (0.25, 0.7), "LS_13": (0.25, 0.7), "LS_14": (0.3, 0.6), "LS_15": (0.3, 0.7),
         "LS_16": (0.2, 0.45), "LS_17": (0.25, 0.75), "LS_18": (0.3, 0.55), "LS_19": (0.3, 0.75), "LS_20": (0.4, 0.65),
         "LS_21": (0.25, 0.7), "LS_22": (0.25, 0.6), "LS_23": (0.45, 0.8), "LS_24": (0.15, 0.85)}

CLIPS[9] = dict(a=0.0, b=383.7,  # b = T trong sents.json + 2.3
    head="THỎ CHẾT, CHÓ SĂN BỊ NẤU\nBI KỊCH CÔNG THẦN NHÀ LÊ", cta=False, vb="auto", suffix="TikTok_Doc")

"""Ke hoach dung: Tam Quoc tap 2 - Luu Bi chi biet khoc hay la kieu hung?"""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "TamQuoc_Tap2_LuuBi"
FPS = 30
HOOK = ("LƯU BỊ CHỈ BIẾT KHÓC?", "VẬY SAO TÀO THÁO PHẢI SỢ?")
KEYS = ["Lưu Bị", "Tào Tháo", "Chu Du", "Tôn Quyền", "Viên Thiệu", "Quan Vũ", "Trương Phi", "Gia Cát Lượng", "Khổng Minh",
        "Trần Thọ", "La Quán Trung", "Tam Quốc Chí", "Tam Quốc Diễn Nghĩa", "Diễn Nghĩa", "Hoa Dương Quốc Chí", "Đông Ngô",
        "vườn đào", "Lư Thực", "Công Tôn Toản", "Từ Châu", "Lữ Bố", "Kinh Châu", "Lưu Biểu", "Tân Dã", "Trường Bản",
        "Giang Lăng", "Lưu Chương", "Ích Châu", "Trương Lỗ", "Hán Trung", "Thục", "Bác Vọng", "Hoàng Trung", "Hạ Hầu Uyên",
        "Định Quân", "Hán Trung Vương", "Di Lăng", "Lục Tốn", "Bạch Đế", "Hán Cao Tổ", "kiêu hùng", "anh hùng", "nhân nghĩa",
        "tham vọng", "hư cấu", "hoàng thúc", "hỏa công", "gian hùng", "xưng đế", "không bỏ cuộc"]

import os as _os
FONT = _os.environ.get("HSLS_FONT", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "font", "Montserrat.ttf"))
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, GREEN, BLUE, PURPLE = (255, 210, 58), (200, 50, 43), (40, 140, 80), (40, 100, 180), (110, 60, 150)


def g_doi_chieu(W, H, load):
    im = dark_bg(load, "LB_05", 0.3); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "HỒ SƠ ĐỐI CHIẾU", F(64), GOLD, 6)
    d.line([(W / 2, 230), (W / 2, 820)], fill=GOLD, width=10)
    d.line([(420, 330), (1500, 330)], fill=GOLD, width=10)
    d.polygon([(W / 2 - 120, 830), (W / 2 + 120, 830), (W / 2, 760)], fill=GOLD)
    for x, t1, t2, col in ((470, "TAM QUỐC CHÍ", "Sử thật · Trần Thọ", GREEN), (1450, "DIỄN NGHĨA", "Tiểu thuyết · La Quán Trung", RED)):
        d.line([(x, 330), (x - 150, 520)], fill=GOLD, width=5); d.line([(x, 330), (x + 150, 520)], fill=GOLD, width=5)
        d.rounded_rectangle([x - 280, 520, x + 280, 700], 24, fill=col + (235,), outline=(0, 0, 0), width=5)
        ct(d, x, 585, t1, F(56), (255, 255, 255), 4)
        ct(d, x, 655, t2, F(32, "Bold"), (255, 240, 210), 0)
    return im


def g_duong_chay(W, H, load):
    im = dark_bg(load, "LB_08", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "MỘT CHUỖI THẤT BẠI DÀI", F(68), GOLD, 6)
    pts = [("Công Tôn Toản", 280, 330), ("Từ Châu", 720, 330), ("Tào Tháo", 1180, 330), ("Viên Thiệu", 1640, 330),
           ("Kinh Châu", 1640, 640), ("Trường Bản", 1180, 640), ("Ích Châu", 720, 640)]
    notes = {"Từ Châu": "mất vào tay Lữ Bố", "Tào Tháo": "nương nhờ rồi bỏ đi", "Viên Thiệu": "nương nhờ rồi rời đi",
             "Kinh Châu": "nương Lưu Biểu", "Trường Bản": "năm 208 · thua lớn", "Ích Châu": "năm 214 · chiếm trọn"}
    for (a, x0, y0), (b, x1, y1) in zip(pts, pts[1:]):
        d.line([(x0, y0), (x1, y1)], fill=(246, 231, 176), width=7)
    for i, (t, x, y) in enumerate(pts):
        last = i == len(pts) - 1
        col = GOLD if last else ((200, 50, 43) if t in ("Từ Châu", "Trường Bản") else (230, 230, 230))
        d.ellipse([x - 24, y - 24, x + 24, y + 24], fill=col, outline=(0, 0, 0), width=4)
        ct(d, x, y - 62, t, F(46 if not last else 54), GOLD if last else (255, 255, 255), 4)
        if t in notes: ct(d, x, y + 58, notes[t], F(32, "Bold"), (246, 231, 176), 3)
    return im


def g_tuoi(W, H, load):
    im = dark_bg(load, "LB_27", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "THUA GẦN CẢ ĐỜI, VẪN XƯNG ĐẾ", F(64), GOLD, 6)
    y = 560; d.line([(160, y), (1760, y)], fill=(246, 231, 176), width=8)
    pts = [("161", "Ra đời", "mồ côi cha"), ("208 · 47 tuổi", "TRƯỜNG BẢN", "vẫn chưa có đất"),
           ("219 · 58 tuổi", "HÁN TRUNG", "VƯƠNG"), ("221 · 60 tuổi", "XƯNG ĐẾ", ""), ("223 · 62 tuổi", "BẠCH ĐẾ", "qua đời")]
    for i, (a, b, c) in enumerate(pts):
        x = 240 + i * 360
        col = (150, 150, 150) if i in (0, 1) else (GOLD if i in (2, 3) else (200, 50, 43))
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=col, outline=(0, 0, 0), width=4)
        ct(d, x, y - 90, a, F(38, "Bold"), (255, 255, 255), 4)
        ct(d, x, y + 90, b, F(48), col if i else (220, 220, 220), 5)
        if c: ct(d, x, y + 160, c, F(36, "Bold"), (255, 255, 255), 4)
    return im


def g_tran_tho(W, H, load):
    im = dark_bg(load, "LB_26", 0.25); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "TRẦN THỌ ĐÁNH GIÁ LƯU BỊ", F(64), GOLD, 6)
    rows = [("+", "Cương nghị, khoan hậu, biết người và đãi sĩ", GREEN),
            ("+", "Có phong thái của Hán Cao Tổ, là bậc anh hùng", GREEN),
            ("–", "Mưu lược quyền biến không bằng Tào Tháo", RED),
            ("+", "Ngã mà không chịu khuất", GOLD)]
    for i, (s, t, c) in enumerate(rows):
        y = 300 + i * 150
        d.rounded_rectangle([220, y - 58, 1700, y + 58], 20, fill=(20, 14, 10, 215))
        d.ellipse([260, y - 32, 324, y + 32], fill=c)
        ct(d, 292, y - 2, s, F(48), (255, 255, 255) if c != GOLD else (0, 0, 0), 0)
        d.text((370, y), t, font=F(48, "Bold"), fill=(255, 255, 255), anchor="lm")
    ct(d, W / 2, 920, "Tam Quốc Chí · Trần Thọ", F(36, "Bold"), (246, 231, 176), 3)
    return im


def g_doi_trong(W, H, load):
    im = dark_bg(load, "LB_26", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "DIỄN NGHĨA CẦN MỘT ĐỐI TRỌNG", F(64), GOLD, 6)
    for x, t1, t2, col in ((560, "TÀO THÁO", "càng gian hùng", PURPLE), (1360, "LƯU BỊ", "càng phải nhân nghĩa", GREEN)):
        d.rounded_rectangle([x - 320, 400, x + 320, 640], 30, fill=col + (235,), outline=(0, 0, 0), width=5)
        ct(d, x, 470, t1, F(70), (255, 255, 255), 4)
        ct(d, x, 570, t2, F(44, "Bold"), (255, 240, 210), 3)
    ct(d, W / 2, 520, "VS", F(60), GOLD, 5)
    ct(d, W / 2, 800, "nước mắt thay cho mưu tính", F(50, "Bold"), (255, 255, 255), 4)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "LB_27", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 200, W / 2 + 150, 270], 12, fill=RED)
    ct(d, W / 2, 235, "BÌNH LUẬN", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 400, "LƯU BỊ THẬT SỰ LÀ AI?", F(80), (255, 255, 255), 6)
    for x, t, c in ((540, "NHÂN NGHĨA THẬT", GREEN), (1380, "KIÊU HÙNG TÀI GIỎI", RED)):
        d.rounded_rectangle([x - 350, 540, x + 350, 680], 30, fill=c, outline=(0, 0, 0), width=5)
        ct(d, x, 610, t, F(52), (255, 255, 255), 0)
    ct(d, W / 2, 610, "hay", F(48, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "LB_27", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Trần Thọ – Tam Quốc Chí", "Hoa Dương Quốc Chí",
                           "La Quán Trung – Tam Quốc Diễn Nghĩa"]):
        d.text((110, 220 + i * 56), "• " + s, font=F(32, "Bold"), fill=(246, 231, 176))
    d.rounded_rectangle([1160, 540, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1480, 590, "HỒ SƠ TIẾP THEO", F(30, "Bold"), (212, 169, 58), 0)
    ct(d, 1480, 690, "CHU DU", F(72), (255, 255, 255), 0)
    ct(d, 1480, 790, "bị bôi xấu oan nhất?", F(44, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(52), fill=(246, 231, 176))
    return im


GFX = dict(doi_chieu=g_doi_chieu, duong_chay=g_duong_chay, tuoi=g_tuoi, tran_tho=g_tran_tho, doi_trong=g_doi_trong,
           binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
DN, ST = "DN", "ST"

PLAN = [
    (0, [S("LB_01"), S("LB_01", 0.25, 0.42, 1.7)]),
    (1, [S("LB_01", 0.75, 0.42, 1.7)]),
    (2, [S("LB_01", 0.3, 0.5, 1.4, lab=ST, src="Tam Quốc Chí"), S("LB_01", 0.22, 0.4, 1.8, lab=ST, cap="“Anh hùng thiên hạ chỉ có sứ quân và Tháo”")]),
    (3, [S("LB_01", 0.72, 0.55, 1.8, lab=ST)]),
    (4, [S("LB_02", lab=ST, src="Hoa Dương Quốc Chí"), S("LB_02", 0.38, 0.45, 1.7, lab=ST)]),
    (5, [S("LB_02", 0.78, 0.42, 1.8, lab=DN)]),
    (6, [S("LB_01", 0.5, 0.45, 1.25, mode="pan_r")]),
    (7, [S("LB_03"), S("LB_03", 0.5, 0.35, 1.7, cap="Hình tượng hậu thế: ông vua hay khóc")]),
    (8, [S("LB_04")]),
    (9, [S("LB_04", 0.3, 0.45, 1.7, cap="Chu Du · đại đô đốc Đông Ngô"), S("LB_04", 0.58, 0.42, 1.7, cap="Tôn Quyền"), S("LB_04", 0.86, 0.3, 1.9)]),
    (10, [S("LB_04", 0.5, 0.5, 1.2, mode="pan_l")]),
    (11, [S("LB_11", 0.5, 0.4, 1.6)]),
    (12, [S("LB_11"), S("LB_03", 0.47, 0.4, 1.6)]),
    (13, [S("LB_05"), G("doi_chieu")]),
    (14, [S("LB_06", lab=DN)]),
    (15, [S("LB_06", 0.2, 0.45, 1.7, lab=DN), S("LB_06", 0.75, 0.45, 1.7, lab=DN, cap="Kết nghĩa vườn đào")]),
    (16, [S("LB_06", 0.45, 0.4, 1.6, lab=DN, cap="Hư cấu: không có trong sử")]),
    (17, [S("LB_07", lab=ST, src="Tam Quốc Chí"), S("LB_07", 0.45, 0.45, 1.6, lab=ST, cap="Ngủ chung một giường, tình như anh em")]),
    (18, [S("LB_07", 0.2, 0.5, 1.8)]),
    (19, [S("LB_08"), S("LB_08", 0.55, 0.42, 1.7)]),
    (20, [S("LB_08", 0.2, 0.4, 1.6, mode="pan_r")]),
    (21, [S("LB_08", 0.78, 0.45, 1.7)]),
    (22, [S("LB_09")]),
    (23, [S("LB_09", 0.27, 0.5, 1.7, cap="Năm 161 · Lưu Bị ra đời"), S("LB_09", 0.5, 0.55, 1.7, cap="Dệt chiếu, bán giày cỏ")]),
    (24, [S("LB_10", 0.22, 0.4, 1.7, cap="Thầy Lư Thực"), S("LB_10", 0.65, 0.6, 1.6, lab=ST)]),
    (25, [S("LB_11"), S("LB_11", 0.5, 0.42, 1.8)]),
    (26, [S("LB_11", 0.25, 0.5, 1.6)]),
    (27, [S("LB_11", 0.5, 0.38, 2.0, mode="in")]),
    (28, [G("duong_chay")]),
    (29, [S("LB_12"), S("LB_12", 0.75, 0.45, 1.7, cap="Lữ Bố cướp Từ Châu")]),
    (30, [S("LB_13", 0.17, 0.5, 1.8, cap="Nương nhờ Tào Tháo")]),
    (31, [S("LB_13", 0.5, 0.45, 1.8, cap="Nương nhờ Viên Thiệu")]),
    (32, [S("LB_13", 0.82, 0.5, 1.8, cap="Kinh Châu · Lưu Biểu"), S("LB_14", 0.3, 0.45, 1.5, cap="Trấn giữ Tân Dã")]),
    (33, [S("LB_16", cap="Năm 208 · Trường Bản"), S("LB_17")]),
    (34, [S("LB_14"), S("LB_14", 0.28, 0.35, 1.8, cap="47 tuổi · chưa có đất riêng")]),
    (35, [S("LB_12", 0.4, 0.5, 1.5)]),
    (36, [S("LB_15", lab=ST)]),
    (37, [S("LB_15", 0.65, 0.5, 1.6, lab=ST, cap="Hơn mười vạn dân theo Lưu Bị"), S("LB_15", 0.2, 0.7, 1.7, lab=ST)]),
    (38, [S("LB_15", 0.4, 0.4, 1.7, cap="Lời khuyên: bỏ dân, giữ Giang Lăng")]),
    (39, [S("LB_15", 0.3, 0.42, 1.9, cap="“Làm việc lớn phải lấy con người làm gốc”")]),
    (40, [S("LB_16"), S("LB_16", 0.4, 0.4, 1.7)]),
    (41, [S("LB_16", 0.85, 0.45, 1.8)]),
    (42, [S("LB_17", 0.3, 0.6, 1.6), S("LB_17", 0.88, 0.45, 2.0)]),
    (43, [S("LB_11", 0.5, 0.45, 1.4)]),
    (44, [S("LB_18")]),
    (45, [S("LB_18", 0.3, 0.45, 1.7, cap="Năm 211 · Lưu Chương mời vào Ích Châu")]),
    (46, [S("LB_18", 0.62, 0.45, 1.7), S("LB_18", 0.78, 0.45, 1.8)]),
    (47, [S("LB_19"), S("LB_19", 0.72, 0.55, 1.7, cap="Năm 214 · chiếm trọn Ích Châu")]),
    (48, [S("LB_19", 0.15, 0.45, 1.8, lab=ST, src="Tam Quốc Chí")]),
    (49, [S("LB_03", 0.47, 0.4, 1.5)]),
    (50, [S("LB_27"), S("LB_27", 0.25, 0.4, 1.8)]),
    (51, [S("LB_08", 0.4, 0.45, 1.4, lab=ST)]),
    (52, [S("LB_20", 0.12, 0.25, 1.8, cap="Năm 202 · trận Bác Vọng")]),
    (53, [S("LB_20")]),
    (54, [S("LB_20", 0.5, 0.5, 1.3, cap="217 – 219 · đánh Hán Trung", mode="pan_r")]),
    (55, [S("LB_20", 0.35, 0.45, 1.8, cap="Hoàng Trung"), S("LB_20", 0.85, 0.7, 1.8, cap="Hạ Hầu Uyên · núi Định Quân")]),
    (56, [S("LB_21"), S("LB_21", 0.3, 0.45, 1.7)]),
    (57, [S("LB_22"), S("LB_22", 0.22, 0.38, 1.8, cap="Năm 219 · Hán Trung Vương · 58 tuổi")]),
    (58, [S("LB_22", 0.6, 0.65, 1.5)]),
    (59, [S("LB_20", 0.12, 0.25, 1.6)]),
    (60, [S("LB_23")]),
    (61, [S("LB_23", 0.1, 0.4, 1.8, cap="Quan Vũ mất Kinh Châu")]),
    (62, [S("LB_23", 0.45, 0.45, 1.7, cap="Năm 221 · Lưu Bị xưng đế"), S("LB_23", 0.83, 0.45, 1.8, cap="Trương Phi bị ám sát")]),
    (63, [S("LB_23", 0.45, 0.4, 2.0)]),
    (64, [S("LB_24", cap="Năm 222 · Di Lăng"), S("LB_24", 0.88, 0.65, 1.8, cap="Lục Tốn · hỏa công"), S("LB_24", 0.28, 0.55, 1.7)]),
    (65, [S("LB_25"), S("LB_25", 0.45, 0.55, 1.6, cap="Năm 223 · mất ở Bạch Đế · 62 tuổi")]),
    (66, [S("LB_23", 0.45, 0.42, 1.6)]),
    (67, [S("LB_24", 0.5, 0.45, 1.3, mode="pan_l")]),
    (68, [S("LB_26"), S("LB_26", 0.15, 0.6, 1.8, cap="Trần Thọ")]),
    (69, [G("tran_tho")]),
    (72, [S("LB_21", 0.3, 0.45, 1.5), S("LB_25", 0.62, 0.5, 1.6)]),
    (73, [S("LB_08", 0.5, 0.45, 1.3, mode="pan_r")]),
    (74, [S("LB_03")]),
    (75, [S("LB_26", 0.85, 0.55, 1.8, cap="La Quán Trung"), G("doi_trong")]),
    (77, [S("LB_26", 0.47, 0.45, 1.5, lab=DN), S("LB_03", 0.6, 0.4, 1.7, lab=DN)]),
    (78, [S("LB_03", 0.5, 0.75, 1.6)]),
    (79, [S("LB_03", 0.47, 0.35, 1.9)]),
    (80, [S("LB_27", 0.3, 0.75, 1.6)]),
    (81, [G("tuoi")]),
    (82, [S("LB_15", 0.3, 0.42, 1.6)]),
    (83, [S("LB_11", 0.5, 0.38, 1.8)]),
    (84, [S("LB_01", 0.22, 0.4, 1.7), S("LB_04", 0.3, 0.42, 1.7)]),
    (85, [S("LB_27", mode="out")]),
    (86, [G("binh_luan")]),
    (88, [G("end", end=True)]),
]

CLIPS = {
    1: dict(a=0.9, b=44.6, head="LƯU BỊ CHỈ BIẾT KHÓC?\nSAO TÀO THÁO PHẢI SỢ?"),
    2: dict(a=236.6, b=277.3, head="LƯU BỊ ĐÁNH CHÍNH\nNGƯỜI ĐÃ MỜI MÌNH?"),
    3: dict(a=83.0, b=125.6, head="KẾT NGHĨA VƯỜN ĐÀO\nLÀ HƯ CẤU?"),
}
FOCUS = {"LB_01": (0.25, 0.75), "LB_02": (0.36, 0.72), "LB_03": (0.45, 0.6), "LB_04": (0.3, 0.6), "LB_05": (0.38, 0.6),
         "LB_06": (0.2, 0.75), "LB_07": (0.2, 0.72), "LB_08": (0.4, 0.75), "LB_09": (0.25, 0.5), "LB_10": (0.3, 0.68),
         "LB_11": (0.45, 0.55), "LB_12": (0.38, 0.72), "LB_13": (0.15, 0.82), "LB_14": (0.25, 0.42), "LB_15": (0.3, 0.45),
         "LB_16": (0.4, 0.82), "LB_17": (0.3, 0.85), "LB_18": (0.3, 0.65), "LB_19": (0.15, 0.7), "LB_20": (0.2, 0.8),
         "LB_21": (0.3, 0.6), "LB_22": (0.22, 0.5), "LB_23": (0.38, 0.55), "LB_24": (0.25, 0.85), "LB_25": (0.42, 0.72),
         "LB_26": (0.2, 0.8), "LB_27": (0.25, 0.4)}

CLIPS[9] = dict(a=0.0, b=483.0,  # b = T trong sents.json + 2.3
    head="LƯU BỊ CHỈ BIẾT KHÓC?\nHAY LÀ KIÊU HÙNG?", cta=False, vb="auto", suffix="TikTok_Doc")

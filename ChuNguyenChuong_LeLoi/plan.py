"""Ke hoach dung: Chu Nguyen Chuong va Le Loi - ai tan nhan hon? (kieu tai lieu so sanh, khuon cu)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "ChuNguyenChuong_LeLoi"
FPS = 30
HOOK = ("CHU NGUYÊN CHƯƠNG & LÊ LỢI", "AI TÀN NHẪN HƠN?")
KEYS = ["Chu Nguyên Chương", "Chu Trùng Bát", "Lê Lợi", "nhà Minh", "nhà Nguyên", "Trung Nguyên", "Khăn Đỏ",
        "Hồ Duy Dung", "Lý Thiện Trường", "Tiêu Hà", "Chu Tiêu", "Chu Doãn Văn", "Lam Ngọc", "Kiến Văn",
        "Yên vương", "Chu Đệ", "Minh Thành Tổ", "Vĩnh Lạc", "Nam Kinh", "nhà Hồ", "Đại Việt", "thuộc Minh",
        "Lam Sơn", "Thanh Hóa", "Trần Nguyên Hãn", "Phạm Văn Xảo", "Ngô Sĩ Liên", "Toàn thư", "Nguyễn Trãi",
        "Lệ Chi Viên", "Thỏ chết chó săn bị nấu", "công thần", "khai quốc công thần", "mưu phản", "đồng đảng",
        "thanh trừng", "ba vạn", "một vạn rưỡi", "hàng vạn", "cành gai", "nhổ hết gai", "dọn hết gai", "cú lật",
        "ăn mày", "tàn nhẫn", "đa nghi, hay giết", "gièm pha", "nghi kỵ", "vụ án dây chuyền", "sợi dây ấy là có thật",
        "tể tướng", "ngai vàng", "giết công thần"]

NEN = "nen_toi"
NEN_DB = -27
PAUSE_PARA = 0.9
PAUSE = {}
SFX = [(18, 0.0, "tim", -19), (37, 0.0, "impact", -17), (40, -0.2, "whoosh", -18), (43, 1.0, "trong", -18),
       (51, -0.2, "whoosh", -18), (56, 0.0, "impact", -18), (71, 4.5, "chuong", -19)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.3, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, WHITE, CREAM = (255, 210, 58), (200, 50, 43), (255, 255, 255), (246, 231, 176)
MING, VIET = (170, 40, 40), (30, 110, 80)


def g_doi_dau(W, H, load):
    im = dark_bg(load, "CL_01", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "HAI KẺ THÙ · MỘT VIỆC GIỐNG NHAU", F(62), GOLD, 6)
    for x, t, sub, yr, col in ((500, "CHU NGUYÊN CHƯƠNG", "DỰNG NHÀ MINH", "1368", MING),
                               (1420, "LÊ LỢI", "ĐÁNH ĐUỔI NHÀ MINH", "1428", VIET)):
        d.rounded_rectangle([x - 390, 280, x + 390, 640], 30, fill=(20, 14, 10, 220), outline=col, width=8)
        d.rectangle([x - 382, 288, x + 382, 400], fill=col)
        ct(d, x, 344, t, F(54 if len(t) < 10 else 46), WHITE, 0)
        ct(d, x, 480, sub, F(50), GOLD, 5)
        ct(d, x, 570, "lên ngôi " + yr, F(40, "Bold"), CREAM, 4)
    ct(d, W / 2, 460, "VS", F(80), WHITE, 6)
    d.rounded_rectangle([W / 2 - 560, 720, W / 2 + 560, 830], 26, fill=RED + (235,), outline=(0, 0, 0), width=5)
    ct(d, W / 2, 775, "GIẾT CÔNG THẦN CỦA CHÍNH MÌNH", F(52), WHITE, 0)
    return im


def g_so_lieu(W, H, load):
    im = dark_bg(load, "CL_06", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "NHỮNG VỤ ÁN DÂY CHUYỀN", F(68), GOLD, 6)
    for x, t, yr, n, col in ((500, "VỤ HỒ DUY DUNG", "từ 1380 · kéo dài 10 năm", "~3 VẠN", MING),
                             (1420, "VỤ LAM NGỌC", "1393", "~1,5 VẠN", (120, 50, 50))):
        d.rounded_rectangle([x - 390, 290, x + 390, 800], 30, fill=(20, 14, 10, 220), outline=col, width=8)
        d.rectangle([x - 382, 298, x + 382, 410], fill=col)
        ct(d, x, 354, t, F(52), WHITE, 0)
        ct(d, x, 480, yr, F(40, "Bold"), CREAM, 4)
        ct(d, x, 620, n, F(120), GOLD, 7)
        ct(d, x, 730, "người bị liên lụy" if "HỒ" in t else "người bị giết", F(40, "Bold"), WHITE, 4)
    ct(d, W / 2, 920, "Theo sử nhà Minh", F(40, "Bold"), CREAM, 4)
    return im


def g_chuoi(W, H, load):
    im = dark_bg(load, "CL_12", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 110, "SỢI DÂY NHÂN QUẢ", F(70), GOLD, 6)
    steps = [("Thanh trừng công thần", "Nam Kinh · 1380–1393"), ("Cháu không còn tướng giỏi", "Kiến Văn đế · 1398"),
             ("Chu Đệ cướp ngôi", "Vĩnh Lạc · 1402"), ("Vĩnh Lạc đánh Đại Việt", "1406 · 20 năm thuộc Minh"),
             ("Lê Lợi khởi nghĩa", "Lam Sơn · 1418")]
    for i, (a, b) in enumerate(steps):
        y = 225 + i * 148
        col = VIET if i == 4 else (MING if i < 3 else RED)
        d.rounded_rectangle([460, y - 56, 1460, y + 56], 22, fill=(20, 14, 10, 225), outline=col, width=6)
        d.ellipse([480, y - 40, 560, y + 40], fill=col); ct(d, 520, y, str(i + 1), F(44), WHITE, 0)
        d.text((600, y - 18), a, font=F(46), fill=WHITE, anchor="lm")
        d.text((600, y + 34), b, font=F(30, "Bold"), fill=GOLD, anchor="lm")
        if i < 4: d.polygon([(W / 2 - 20, y + 60), (W / 2 + 20, y + 60), (W / 2, y + 88)], fill=GOLD)
    return im


def g_trich_dan(W, H, load):
    im = dark_bg(load, "CL_14", 0.24); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 200, 230, W / 2 + 200, 300], 12, fill=(40, 110, 190))
    ct(d, W / 2, 265, "SỬ THẬT", F(38, "Bold"), WHITE, 0)
    ct(d, W / 2, 470, "“Vua đa nghi, hay giết,", F(92), WHITE, 6)
    ct(d, W / 2, 600, "đó là chỗ kém.”", F(92), GOLD, 6)
    ct(d, W / 2, 760, "— Ngô Sĩ Liên, Đại Việt sử ký toàn thư", F(44, "Bold"), CREAM, 4)
    return im


def g_quy_mo(W, H, load):
    im = dark_bg(load, "CL_15", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 110, "GIỐNG NHAU – NHƯNG QUY MÔ KHÁC XA", F(54), GOLD, 6)
    XA, XB = 980, 1520
    for x, t, c in ((XA, "CHU NGUYÊN CHƯƠNG", MING), (XB, "LÊ LỢI", VIET)):
        d.rounded_rectangle([x - 265, 210, x + 265, 300], 20, fill=c)
        ct(d, x, 255, t, F(40 if len(t) > 10 else 50), WHITE, 0)
    rows = [("Nghi kỵ công thần", "Có", "Có"), ("Cách làm", "Vụ án dây chuyền", "Vài cái chết bi kịch"),
            ("Số người chết", "Hàng vạn", "Ít, toàn công thần"), ("Triều đình", "Đổi cả cơ cấu", "Nguyễn Trãi vẫn sống")]
    for i, (k, a, b) in enumerate(rows):
        y = 410 + i * 150
        d.rounded_rectangle([120, y - 58, 1800, y + 58], 18, fill=(20, 14, 10, 215))
        d.text((160, y), k, font=F(40, "Bold"), fill=(200, 180, 140), anchor="lm")
        ct(d, XA, y, a, F(40, "Bold"), WHITE, 0)
        ct(d, XB, y, b, F(40, "Bold"), GOLD, 0)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "CL_16", 0.32); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 160, W / 2 + 150, 230], 12, fill=RED)
    ct(d, W / 2, 195, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 330, "AI TÀN NHẪN HƠN?", F(88), WHITE, 6)
    for x, t, s, c in ((520, "CHU NGUYÊN CHƯƠNG", "giết hàng vạn người", MING), (1400, "LÊ LỢI", "giết ít, toàn người cùng vào sinh ra tử", VIET)):
        d.rounded_rectangle([x - 360, 440, x + 360, 640], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 510, t, F(50 if len(t) > 10 else 70), WHITE, 0)
        ct(d, x, 590, s, F(30 if len(s) > 22 else 38, "Bold"), (255, 240, 220), 0)
    ct(d, W / 2, 540, "hay", F(50, "Bold"), GOLD, 4)
    ct(d, W / 2, 720, "Nếu là vua mới lên ngôi, bạn sẽ…", F(48, "Bold"), CREAM, 4)
    ct(d, W / 2, 810, "GIỮ CÔNG THẦN  hay  DỌN HẾT GAI?", F(62), GOLD, 6)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "CL_16", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Sử nhà Minh (Minh sử)",
                           "Ngô Sĩ Liên – Đại Việt sử ký toàn thư",
                           "Hồ sơ trước: Thỏ chết chó săn bị nấu"]):
        d.text((110, 220 + i * 60), "• " + s, font=F(36, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 540, 1800, 880], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 610, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 710, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 810, "Bạn chọn ai?", F(44, "Bold"), GOLD, 0)
    d.text((110, 660), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(doi_dau=g_doi_dau, so_lieu=g_so_lieu, chuoi=g_chuoi, trich_dan=g_trich_dan, quy_mo=g_quy_mo,
           binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
ST, TT = "ST", "TT"

PLAN = [
    (0, [S("CL_01")]),
    (1, [S("CL_01", 0.7, 0.45, 1.6)]),
    (2, [G("doi_dau")]),
    (3, [S("CL_01", 0.25, 0.75, 1.7)]),
    (4, [S("CL_01", 0.3, 0.38, 1.7, cap="Chu Nguyên Chương"), S("CL_01", 0.68, 0.42, 1.7, cap="Lê Lợi")]),
    (5, [S("CL_16", 0.5, 0.55, 1.2, mode="in")]),
    (6, [S("CL_02"), S("CL_02", 0.62, 0.45, 1.7, lab=ST, cap="Năm 1368 · lập nhà Minh")]),
    (7, [S("CL_02", 0.25, 0.7, 1.6)]),
    (8, [S("CL_04", 0.14, 0.65, 1.9, cap="Chu Trùng Bát")]),
    (9, [S("CL_03")]),
    (10, [S("CL_03", 0.75, 0.35, 1.7, cap="Sinh năm 1328 · nhà tá điền nghèo")]),
    (11, [S("CL_03", 0.42, 0.72, 1.7)]),
    (12, [S("CL_03", 0.22, 0.62, 1.8), S("CL_03", 0.6, 0.55, 1.7)]),
    (13, [S("CL_04", 0.15, 0.62, 1.6), S("CL_04")]),
    (14, [S("CL_04", 0.65, 0.6, 1.6, cap="Năm 1352 · nghĩa quân Khăn Đỏ")]),
    (15, [S("CL_02", 0.6, 0.45, 1.4, mode="out")]),
    (16, [S("CL_05")]),
    (17, [S("CL_05", 0.65, 0.65, 1.6)]),
    (18, [S("CL_05", 0.33, 0.25, 1.9, mode="in")]),
    (19, [S("CL_06"), S("CL_06", 0.47, 0.65, 1.7, lab=ST, cap="Năm 1380 · Tể tướng Hồ Duy Dung")]),
    (20, [S("CL_06", 0.15, 0.6, 1.8, lab=ST, cap="Bãi bỏ chức tể tướng")]),
    (21, [S("CL_06", 0.75, 0.55, 1.7)]),
    (22, [S("CL_06", 0.6, 0.6, 1.3, mode="pan_r")]),
    (23, [S("CL_07"), S("CL_07", 0.65, 0.55, 1.7, lab=ST, cap="Năm 1390 · Lý Thiện Trường")]),
    (24, [S("CL_07", 0.82, 0.62, 1.7)]),
    (25, [G("so_lieu")]),
    (26, [S("CL_08")]),
    (27, [S("CL_08", 0.15, 0.55, 1.8)]),
    (28, [S("CL_04", 0.12, 0.7, 1.7)]),
    (29, [S("CL_08", 0.42, 0.55, 1.6), S("CL_08", 0.75, 0.82, 1.8)]),
    (30, [S("CL_09"), S("CL_09", 0.15, 0.6, 1.7, lab=ST, cap="Năm 1392 · thái tử Chu Tiêu qua đời")]),
    (31, [S("CL_09", 0.42, 0.68, 1.8, cap="Hoàng tôn Chu Doãn Văn")]),
    (32, [S("CL_09", 0.77, 0.55, 1.7, lab=ST, cap="Năm 1393 · đại tướng Lam Ngọc")]),
    (33, [S("CL_09", 0.68, 0.5, 1.3, mode="in")]),
    (34, [S("CL_10", lab=TT, cap="Chuyện người sau kể · không rõ thật hư")]),
    (35, [S("CL_10", 0.35, 0.45, 1.7, lab=TT), S("CL_10", 0.32, 0.85, 1.9, lab=TT)]),
    (36, [S("CL_10", 0.55, 0.62, 1.7, lab=TT)]),
    (37, [S("CL_10", 0.37, 0.32, 2.0, lab=TT, mode="in")]),
    (38, [S("CL_08", 0.2, 0.5, 1.5)]),
    (39, [S("CL_08", 0.45, 0.55, 1.3, mode="pan_l")]),
    (40, [S("CL_11")]),
    (41, [S("CL_02", 0.62, 0.4, 1.8, cap="Năm 1398 · Chu Nguyên Chương mất")]),
    (42, [S("CL_11", 0.85, 0.22, 1.9, cap="Kiến Văn đế")]),
    (43, [S("CL_11", 0.27, 0.5, 1.7, cap="Yên vương Chu Đệ khởi binh"), S("CL_11", 0.35, 0.45, 1.3, mode="in")]),
    (44, [S("CL_11", 0.82, 0.35, 1.6), S("CL_09", 0.77, 0.55, 1.5)]),
    (45, [S("CL_11", 0.7, 0.55, 1.5, lab=ST, cap="Năm 1402 · Minh Thành Tổ Vĩnh Lạc")]),
    (46, [S("CL_12", 0.15, 0.5, 1.8), S("CL_16", 0.38, 0.5, 1.7, mode="in")]),
    (47, [S("CL_12"), S("CL_12", 0.5, 0.45, 1.7, lab=ST, cap="Năm 1406 · quân Minh đánh nhà Hồ")]),
    (48, [S("CL_12", 0.82, 0.72, 1.7, cap="Đại Việt · 20 năm thuộc Minh")]),
    (49, [G("chuoi")]),
    (51, [S("CL_13"), S("CL_13", 0.3, 0.45, 1.6, lab=ST, cap="Năm 1418 · Lam Sơn, Thanh Hóa")]),
    (52, [S("CL_13", 0.3, 0.35, 2.0, cap="Lê Lợi")]),
    (53, [S("CL_04", 0.14, 0.65, 1.6)]),
    (54, [S("CL_13", 0.68, 0.65, 1.6), S("CL_13", 0.85, 0.2, 1.9, lab=ST, cap="Năm 1428 · Lê Lợi lên ngôi")]),
    (55, [S("CL_01", 0.68, 0.45, 1.5, mode="in")]),
    (56, [S("CL_14"), S("CL_14", 0.18, 0.5, 1.7, lab=ST, cap="Năm 1429 · Trần Nguyên Hãn")]),
    (57, [S("CL_14", 0.75, 0.55, 1.7, lab=ST, cap="Năm 1430 · Phạm Văn Xảo")]),
    (58, [S("CL_14", 0.48, 0.78, 1.9, lab=ST, src="Đại Việt sử ký toàn thư")]),
    (59, [G("trich_dan")]),
    (60, [S("CL_14", 0.2, 0.45, 1.5, cap="Hồ sơ: Thỏ chết chó săn bị nấu")]),
    (61, [S("CL_01", 0.5, 0.5, 1.1, mode="out")]),
    (62, [S("CL_01", 0.3, 0.4, 1.5)]),
    (63, [S("CL_05", 0.33, 0.28, 1.7)]),
    (64, [G("quy_mo")]),
    (65, [S("CL_15"), S("CL_15", 0.25, 0.5, 1.7)]),
    (66, [S("CL_14", 0.18, 0.5, 1.4, mode="pan_r")]),
    (67, [S("CL_15", 0.78, 0.6, 1.7, cap="Nguyễn Trãi"), S("CL_15", 0.7, 0.5, 1.4, cap="Họa Lệ Chi Viên · 9 năm sau khi Lê Lợi mất")]),
    (68, [S("CL_04", 0.5, 0.5, 1.1, mode="in"), S("CL_11", 0.5, 0.5, 1.1)]),
    (69, [S("CL_13", 0.5, 0.5, 1.1), S("CL_14", 0.5, 0.5, 1.15, mode="out")]),
    (70, [S("CL_16"), G("binh_luan")]),
    (71, [S("CL_16", 0.47, 0.85, 1.8), G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    a = max(0.0, s[0]["start"] - 0.12)
    b = min(s[8]["end"] + 0.7, s[9]["start"] - 0.05)
    return {
        1: dict(a=round(a, 2), b=round(b, 2), head="HAI KẺ THÙ CÙNG LÀM\nMỘT VIỆC ĐÁNG SỢ?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="CHU NGUYÊN CHƯƠNG & LÊ LỢI\nAI TÀN NHẪN HƠN?", cta=False, vb="auto",
                suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {"CL_01": (0.28, 0.7), "CL_02": (0.3, 0.65), "CL_03": (0.22, 0.6), "CL_04": (0.12, 0.65), "CL_05": (0.33, 0.6),
         "CL_06": (0.15, 0.5), "CL_07": (0.2, 0.68), "CL_08": (0.15, 0.45), "CL_09": (0.15, 0.78), "CL_10": (0.35, 0.55),
         "CL_11": (0.27, 0.8), "CL_12": (0.15, 0.55), "CL_13": (0.3, 0.68), "CL_14": (0.18, 0.75), "CL_15": (0.25, 0.78),
         "CL_16": (0.38, 0.65), "CHAR_CHU_DE": (0.1, 0.3), "CHAR_TRAN_NGUYEN_HAN": (0.15, 0.35)}

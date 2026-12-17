"""Ke hoach dung: Tam Quoc dac biet - Quan Vu va Duc Thanh Tran."""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "QuanVu_DucThanhTran"
FPS = 30
HOOK = ("QUAN VŨ & ĐỨC THÁNH TRẦN", "AI MỚI LÀ VÕ THÁNH?")
KEYS = ["Quan Vân Trường", "Quan Vũ", "Quan Công", "Quan Bình", "Đức Thánh Trần", "Hưng Đạo Đại Vương", "Trần Quốc Tuấn",
        "Trần Liễu", "An Sinh Vương", "Lưu Bị", "Tào Tháo", "Tôn Kiên", "Tôn Quyền", "Lỗ Túc", "Lã Mông", "Trần Thọ",
        "Gia Cát Lượng", "Nhan Lương", "Hoa Hùng", "Bạch Mã", "Hán Thọ Đình hầu", "Tam Quốc Diễn Nghĩa", "Tam Quốc Chí",
        "đơn đao phó hội", "Phàn Thành", "Kinh Châu", "Long Trung", "Vạn Lịch", "Quan Thánh Đại Đế", "Võ Thánh", "Văn Thánh",
        "Khổng Tử", "Già Lam Bồ Tát", "Quan Thánh Đế Quân", "Hội An", "Biên Hòa", "Chợ Lớn", "Ngọc Tuyền", "Phổ Tịnh",
        "Nguyên Mông", "Bạch Đằng", "Ngô Quyền", "Hịch tướng sĩ", "Binh thư yếu lược", "sinh từ", "Vạn Kiếp", "Kiếp Bạc",
        "Cố Trạch", "hầu đồng", "Trần triều", "Thục Hán", "Đông Ngô", "Đại Việt", "chữ tín", "chữ nghĩa", "trung với nước",
        "hình tượng", "chiến công", "Thánh"]

import os as _os
FONT = _os.environ.get("HSLS_FONT", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "font", "Montserrat.ttf"))
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, GREEN = (255, 210, 58), (200, 50, 43), (40, 140, 80)


def g_ban_can(W, H, load):
    im = dark_bg(load, "QV_04", 0.3); d = ImageDraw.Draw(im)
    d.line([(W / 2, 220), (W / 2, 820)], fill=GOLD, width=10)
    d.line([(420, 330), (1500, 330)], fill=GOLD, width=10)
    d.polygon([(W / 2 - 120, 830), (W / 2 + 120, 830), (W / 2, 760)], fill=GOLD)
    for x, t1, t2, col in ((470, "QUAN VŨ", "Thục Hán · thế kỷ 3", GREEN), (1450, "ĐỨC THÁNH TRẦN", "Đại Việt · thế kỷ 13", RED)):
        d.line([(x, 330), (x - 150, 520)], fill=GOLD, width=5); d.line([(x, 330), (x + 150, 520)], fill=GOLD, width=5)
        d.rounded_rectangle([x - 260, 520, x + 260, 700], 24, fill=col + (235,), outline=(0, 0, 0), width=5)
        ct(d, x, 585, t1, F(58 if len(t1) < 10 else 50), (255, 255, 255), 4)
        ct(d, x, 655, t2, F(32, "Bold"), (255, 240, 210), 0)
    ct(d, W / 2, 140, "HỒ SƠ ĐỐI CHIẾU", F(60), GOLD, 6)
    return im


def g_phong_tuoc(W, H, load):
    im = dark_bg(load, "QV_11", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "QUAN VŨ ĐƯỢC PHONG TỪNG BƯỚC", F(66), GOLD, 6)
    y = 560; d.line([(200, y), (1720, y)], fill=(246, 231, 176), width=8)
    pts = [("219", "Tử trận", "tướng thua"), ("Thời Tống", "Công → Vương", ""), ("1614 · Minh", "ĐẾ", "Vạn Lịch"),
           ("Thời Thanh", "QUAN THÁNH", "ĐẠI ĐẾ")]
    for i, (a, b, c) in enumerate(pts):
        x = 280 + i * 450
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=GOLD if i else (150, 150, 150), outline=(0, 0, 0), width=4)
        ct(d, x, y - 90, a, F(46, "Bold"), (255, 255, 255), 4)
        ct(d, x, y + 90, b, F(56), GOLD if i else (220, 220, 220), 5)
        if c: ct(d, x, y + 160, c, F(40, "Bold"), (255, 255, 255), 4)
    return im


def g_tam_giao(W, H, load):
    im = dark_bg(load, "QV_12", 0.3); d = ImageDraw.Draw(im)
    ct(d, W / 2, 170, "MỘT NGƯỜI – BA DANH HIỆU", F(70), (255, 255, 255), 6)
    for i, (a, b, col) in enumerate((("NHO GIÁO", "Võ Thánh", (40, 110, 190)), ("PHẬT GIÁO", "Già Lam Bồ Tát", (210, 130, 40)),
                                     ("ĐẠO GIÁO", "Quan Thánh Đế Quân", (120, 70, 160)))):
        x = 380 + i * 580
        d.rounded_rectangle([x - 260, 380, x + 260, 720], 26, fill=(20, 14, 10, 220), outline=col, width=8)
        d.rectangle([x - 252, 388, x + 252, 480], fill=col)
        ct(d, x, 434, a, F(46), (255, 255, 255), 0)
        ct(d, x, 600, b, F(46 if len(b) < 15 else 38), GOLD, 4)
    return im


def g_giong(W, H, load):
    im = dark_bg(load, "QV_02", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "ĐIỂM GIỐNG NHAU", F(76), GOLD, 6)
    for i, t in enumerate(["Võ tướng, được phong thánh sau khi chết", "Biểu tượng trung nghĩa, trừ gian diệt ác",
                           "Thờ cả trong đền, nhà dân, cửa hàng", "Có ngày vía, lễ hội, chuyện hiển linh"]):
        y = 330 + i * 150
        d.rounded_rectangle([300, y - 55, 1620, y + 55], 20, fill=(20, 14, 10, 210))
        d.ellipse([350, y - 30, 410, y + 30], fill=(60, 170, 90)); d.line([(364, y), (377, y + 14), (398, y - 14)], fill=(255, 255, 255), width=8)
        d.text((450, y), t, font=F(50, "Bold"), fill=(255, 255, 255), anchor="lm")
    return im


def g_khac(W, H, load):
    im = dark_bg(load, "QV_23", 0.25); d = ImageDraw.Draw(im)
    ct(d, W / 2, 110, "ĐIỂM KHÁC NHAU", F(72), GOLD, 6)
    XA, XB = 960, 1500
    for x, t, c in ((XA, "QUAN VŨ", GREEN), (XB, "ĐỨC THÁNH TRẦN", RED)):
        d.rounded_rectangle([x - 260, 210, x + 260, 300], 20, fill=c)
        ct(d, x, 255, t, F(46), (255, 255, 255), 0)
    rows = [("Trận quyết định", "Thua, mất Kinh Châu", "Thắng 2 cuộc chiến"), ("Được thờ vì", "Hình tượng", "Chiến công"),
            ("Ai tôn lên", "Tiểu thuyết, triều đình", "Dân gian tự tôn"), ("Trung với", "Một người: Lưu Bị", "Đất nước")]
    for i, (k, a, b) in enumerate(rows):
        y = 410 + i * 150
        d.rounded_rectangle([140, y - 58, 1780, y + 58], 18, fill=(20, 14, 10, 215))
        d.text((180, y), k, font=F(40, "Bold"), fill=(200, 180, 140), anchor="lm")
        ct(d, XA, y, a, F(40, "Bold"), (255, 255, 255), 0)
        ct(d, XB, y, b, F(40, "Bold"), GOLD, 0)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "QV_27", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 200, W / 2 + 150, 270], 12, fill=RED)
    ct(d, W / 2, 235, "BÌNH LUẬN", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 400, "AI XỨNG LÀ VÕ THÁNH HƠN?", F(80), (255, 255, 255), 6)
    for x, t, c in ((560, "QUAN VŨ", GREEN), (1360, "ĐỨC THÁNH TRẦN", RED)):
        d.rounded_rectangle([x - 330, 540, x + 330, 680], 30, fill=c, outline=(0, 0, 0), width=5)
        ct(d, x, 610, t, F(58), (255, 255, 255), 0)
    ct(d, W / 2, 610, "hay", F(48, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "QV_27", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Trần Thọ – Tam Quốc Chí (Quan Vũ truyện, Lỗ Túc truyện, Ngô chủ truyện)",
                           "La Quán Trung – Tam Quốc Diễn Nghĩa (thế kỷ 14)", "Đại Việt sử ký toàn thư (kỷ nhà Trần)",
                           "Tư liệu về tín ngưỡng thờ Quan Công và Đức Thánh Trần"]):
        d.text((110, 220 + i * 56), "• " + s, font=F(32, "Bold"), fill=(246, 231, 176))
    d.rounded_rectangle([1160, 540, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1480, 590, "HỒ SƠ TIẾP THEO", F(30, "Bold"), (212, 169, 58), 0)
    ct(d, 1480, 690, "LƯU BỊ", F(72), (255, 255, 255), 0)
    ct(d, 1480, 790, "chỉ biết khóc?", F(48, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(52), fill=(246, 231, 176))
    return im


GFX = dict(ban_can=g_ban_can, phong_tuoc=g_phong_tuoc, tam_giao=g_tam_giao, giong=g_giong, khac=g_khac,
           binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
DN, ST = "DN", "ST"

PLAN = [
    (0, [S("QV_01"), S("QV_01", 0.47, 0.38, 1.7)]),
    (1, [S("QV_01", 0.86, 0.5, 1.8)]),
    (2, [S("QV_02", 0.3, 0.45, 1.7)]),
    (3, [S("QV_02")]),
    (4, [S("QV_02", 0.68, 0.45, 1.7)]),
    (5, [S("QV_02", 0.5, 0.75, 1.6)]),
    (6, [S("QV_03", 0.22, 0.45, 1.8)]),
    (7, [S("QV_03", 0.6, 0.45, 1.5)]),
    (8, [S("QV_03")]),
    (9, [G("ban_can")]),
    (10, [S("QV_04"), S("QV_04", 0.6, 0.4, 1.6)]),
    (11, [S("QV_05", cap="Quan Vũ trong sử thật")]),
    (12, [S("QV_05", 0.2, 0.5, 1.7, cap="Năm 200 · trận Bạch Mã"), S("QV_05", 0.85, 0.25, 1.8)]),
    (13, [S("QV_05", 0.6, 0.45, 1.5, lab=DN)]),
    (14, [S("QV_05", 0.25, 0.5, 1.4, mode="pan_r", lab=DN)]),
    (15, [S("QV_06", lab=ST), S("QV_06", 0.45, 0.5, 1.7, lab=ST, cap="Quân Tôn Kiên giết Hoa Hùng")]),
    (16, [S("QV_07", lab=DN)]),
    (17, [S("QV_07", 0.3, 0.45, 1.7, lab=ST, src="Tam Quốc Chí · Lỗ Túc truyện"), S("QV_07", 0.7, 0.5, 1.7, lab=ST)]),
    (18, [S("QV_09", mode="out")]),
    (19, [S("QV_08", 0.25, 0.5, 1.6, cap="Năm 219 · Phàn Thành"), S("QV_08", 0.78, 0.62, 1.7, cap="Lã Mông đánh úp Kinh Châu")]),
    (20, [S("QV_09", 0.4, 0.5, 1.6)]),
    (21, [S("QV_10", 0.3, 0.4, 1.6, cap="Trần Thọ: “cương cường mà tự phụ”")]),
    (22, [S("QV_10", 0.55, 0.62, 1.6)]),
    (23, [S("QV_08", mode="pan_l")]),
    (24, [G("phong_tuoc")]),
    (25, [S("QV_11")]),
    (26, [S("QV_11", 0.22, 0.4, 1.7, cap="Năm 1614 · vua Vạn Lịch phong đế")]),
    (27, [S("QV_11", 0.62, 0.4, 1.7)]),
    (28, [G("tam_giao")]),
    (29, [S("QV_12", 0.5, 0.72, 1.6)]),
    (30, [S("QV_12", 0.5, 0.32, 1.7)]),
    (31, [S("QV_13"), S("QV_13", 0.38, 0.4, 1.7, cap="Chùa Ông · Hội An · Biên Hòa · Chợ Lớn")]),
    (32, [S("QV_13", 0.8, 0.6, 1.7), S("QV_22", 0.3, 0.5, 1.6)]),
    (33, [S("QV_14")]),
    (34, [S("QV_14", 0.6, 0.32, 1.7, cap="Truyền thuyết · núi Ngọc Tuyền"), S("QV_14", 0.3, 0.72, 1.7)]),
    (35, [S("QV_15"), S("QV_15", 0.8, 0.45, 1.7)]),
    (36, [S("QV_12", mode="out")]),
    (37, [S("QV_11", 0.5, 0.5, 1.2, mode="pan_r")]),
    (38, [S("QV_02", 0.68, 0.45, 1.6, cap="Đức Thánh Trần")]),
    (39, [S("QV_16"), S("QV_16", 0.75, 0.5, 1.7, cap="An Sinh Vương Trần Liễu")]),
    (40, [S("QV_17"), S("QV_17", 0.5, 0.35, 1.6, cap="1285 · 1288 · kháng chiến chống Nguyên Mông"), S("QV_17", 0.75, 0.75, 1.7, cap="Cọc ngầm Bạch Đằng")]),
    (41, [S("QV_18"), S("QV_18", 0.3, 0.3, 1.7)]),
    (42, [S("QV_18", 0.6, 0.65, 1.5, cap="Sinh từ tại Vạn Kiếp")]),
    (43, [S("QV_19"), S("QV_19", 0.6, 0.65, 1.6)]),
    (44, [S("QV_16", 0.25, 0.5, 1.6, cap="Hưng Đạo Đại Vương")]),
    (45, [S("QV_04", 0.62, 0.38, 1.7)]),
    (46, [S("QV_20", 0.5, 0.45, 1.4)]),
    (47, [S("QV_20", cap="Giỗ Đức Thánh Trần · 20 tháng Tám âm lịch")]),
    (48, [S("QV_20", 0.2, 0.7, 1.6)]),
    (49, [S("QV_21"), S("QV_21", 0.5, 0.45, 1.7)]),
    (50, [S("QV_22", 0.8, 0.45, 1.7)]),
    (51, [G("giong")]),
    (55, [S("QV_22")]),
    (56, [S("QV_23")]),
    (57, [S("QV_23", 0.25, 0.55, 1.6), S("QV_09", 0.4, 0.5, 1.4)]),
    (58, [S("QV_23", 0.7, 0.5, 1.6), S("QV_17", 0.5, 0.4, 1.4)]),
    (59, [S("QV_11", 0.62, 0.4, 1.6)]),
    (60, [S("QV_20", 0.5, 0.45, 1.5)]),
    (61, [G("khac")]),
    (63, [S("QV_24")]),
    (64, [S("QV_24", 0.25, 0.55, 1.7)]),
    (66, [S("QV_24", 0.75, 0.5, 1.7)]),
    (67, [S("QV_16", 0.75, 0.5, 1.6)]),
    (68, [S("QV_24", 0.78, 0.45, 1.5, mode="pan_l")]),
    (69, [S("QV_02", 0.68, 0.45, 1.5)]),
    (71, [S("QV_25")]),
    (73, [S("QV_25", 0.35, 0.55, 1.7)]),
    (74, [S("QV_25", 0.75, 0.5, 1.7)]),
    (75, [S("QV_13", 0.8, 0.6, 1.5)]),
    (76, [S("QV_26", 0.4, 0.8, 1.6)]),
    (77, [S("QV_26")]),
    (78, [S("QV_26", 0.45, 0.3, 1.6)]),
    (79, [S("QV_01", 0.47, 0.38, 1.5)]),
    (80, [G("binh_luan")]),
    (83, [S("QV_27", 0.4, 0.25, 1.6)]),
    (85, [G("end", end=True)]),
]

CLIPS = {
    1: dict(a=0.9, b=40.0, head="QUAN CÔNG THUA TRẬN\nVẪN THÀNH THÁNH?"),
    2: dict(a=319.8, b=346.7, head="TRUNG VỚI CHỦ\nHAY TRUNG VỚI NƯỚC?"),
    3: dict(a=60.8, b=87.9, head="ĐƠN ĐAO PHÓ HỘI\nBỊ ĐẢO VAI?"),
}
FOCUS = {"QV_01": (0.42, 0.5), "QV_02": (0.3, 0.68), "QV_03": (0.22, 0.58), "QV_04": (0.4, 0.62), "QV_05": (0.18, 0.3),
         "QV_06": (0.4, 0.5), "QV_07": (0.3, 0.68), "QV_08": (0.25, 0.75), "QV_09": (0.35, 0.45), "QV_10": (0.25, 0.5),
         "QV_11": (0.2, 0.6), "QV_12": (0.45, 0.55), "QV_13": (0.15, 0.4), "QV_14": (0.55, 0.6), "QV_15": (0.5, 0.78),
         "QV_16": (0.25, 0.72), "QV_17": (0.15, 0.5), "QV_18": (0.3, 0.4), "QV_19": (0.25, 0.4), "QV_20": (0.45, 0.55),
         "QV_21": (0.45, 0.55), "QV_22": (0.3, 0.75), "QV_23": (0.25, 0.7), "QV_24": (0.25, 0.75), "QV_25": (0.35, 0.7),
         "QV_26": (0.4, 0.5), "QV_27": (0.3, 0.7)}

CLIPS[9] = dict(a=0.0, b=412.0,  # b = T trong sents.json + 2.3
    head="AI MỚI LÀ VÕ THÁNH?\nQUAN VŨ – ĐỨC THÁNH TRẦN", cta=False, vb="auto", suffix="TikTok_Doc")

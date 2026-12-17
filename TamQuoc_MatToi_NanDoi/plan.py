"""Ke hoach dung: Tam Quoc dac biet - Mat toi: nan doi thoi Tam Quoc."""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "TamQuoc_MatToi_NanDoi"
FPS = 30
HOOK = ("NĂM 194 · QUÂN TÀO THÁO CẠN LƯƠNG", "BA NGÀY LƯƠNG BÍ ẨN?")
KEYS = ["Duyện Châu", "Tam Quốc Chí", "Tam Quốc Diễn Nghĩa", "Tào Tháo", "Trình Dục", "người ăn người", "thịt người",
        "nạn đói", "Đông Hán", "sổ hộ tịch", "Ngụy", "Thục", "Ngô", "nhà Tấn", "chín phần mười", "tá điền",
        "hộ quân", "hộ đồn điền", "chiến tranh", "dịch bệnh", "Đổng Trác", "Lạc Dương", "Trường An", "Từ Châu",
        "Hậu Hán Thư", "sông Tứ", "gian hùng", "châu chấu", "hạn hán", "Viên Thiệu", "Hà Bắc", "dâu tằm",
        "Viên Thuật", "Giang Hoài", "Lã Bố", "Bộc Dương", "Nghiệp", "bá vương", "Thế Ngữ", "Bùi Tùng Chi",
        "Đông A", "Tam công", "Tào Phi", "Táo Chi", "Hàn Hạo", "đồn điền", "Hứa Hạ", "Tào Thực", "Kiến An",
        "Hao Lý Hành", "Hồ Sơ Lịch Sử", "ba ngày lương", "năm mươi vạn tiền", "một hộc thóc"]

import os as _os
FONT = _os.environ.get("HSLS_FONT", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "font", "Montserrat.ttf"))
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, GREEN, BLUE, CREAM = (255, 210, 58), (200, 50, 43), (40, 140, 80), (40, 110, 190), (246, 231, 176)
PANEL = (20, 14, 10, 215)


def g_ho_tich(W, H, load):
    im = dark_bg(load, "ND_05", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 120, "SỔ HỘ TỊCH GHI ĐƯỢC BAO NHIÊU NGƯỜI?", F(60), GOLD, 6)
    base = 780; top = 300; mx = 56.0
    bars = [("Năm 157", "Đông Hán", 56.0, "khoảng 56 triệu", GREEN),
            ("Năm 263", "Ngụy + Thục + Ngô", 7.6, "khoảng 7,6 triệu", RED),
            ("Năm 280", "Nhà Tấn", 16.0, "hơn 16 triệu", BLUE)]
    d.line([(260, base), (1660, base)], fill=CREAM, width=6)
    for i, (y, s, v, lab, col) in enumerate(bars):
        x = 500 + i * 460; h = (base - top) * v / mx
        d.rectangle([x - 120, base - h, x + 120, base], fill=col + (240,), outline=(0, 0, 0), width=4)
        ct(d, x, base - h - 50, lab, F(44, "Black"), (255, 255, 255), 5)
        ct(d, x, base + 50, y, F(44, "Black"), GOLD, 4)
        ct(d, x, base + 105, s, F(32, "Bold"), CREAM, 3)
    return im


def g_so_sach(W, H, load):
    im = dark_bg(load, "ND_06", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "SỔ SÁCH  ≠  NGƯỜI CHẾT", F(84), GOLD, 7)
    ct(d, W / 2, 245, "Sổ hộ tịch chỉ ghi những người phải nộp thuế", F(42, "Bold"), (255, 255, 255), 4)
    for i, t in enumerate(["Trốn vào rừng núi", "Làm tá điền cho các gia tộc giàu có",
                           "Hộ quân, hộ đồn điền không tính vào sổ"]):
        y = 380 + i * 140
        d.rounded_rectangle([330, y - 60, 1590, y + 60], 20, fill=PANEL)
        d.ellipse([370, y - 32, 434, y + 32], fill=RED + (255,))
        ct(d, 402, y, str(i + 1), F(40), (255, 255, 255), 0)
        d.text((480, y), t, font=F(50, "Bold"), fill=(255, 255, 255), anchor="lm")
    ct(d, W / 2, 800, "Biến mất khỏi sổ sách, chưa chắc biến mất khỏi cõi đời", F(40, "Bold"), CREAM, 4)
    return im


def g_ba_tai_hoa(W, H, load):
    im = dark_bg(load, "ND_07", 0.3); d = ImageDraw.Draw(im)
    ct(d, W / 2, 170, "KẺ GIẾT NGƯỜI NHIỀU NHẤT", F(72), (255, 255, 255), 6)
    for i, (t, col) in enumerate((("CHIẾN TRANH", RED), ("NẠN ĐÓI", (190, 130, 40)), ("DỊCH BỆNH", (110, 110, 120)))):
        x = 380 + i * 580
        d.rounded_rectangle([x - 250, 430, x + 250, 650], 28, fill=col + (235,), outline=(0, 0, 0), width=6)
        ct(d, x, 540, t, F(58), (255, 255, 255), 5)
        if i < 2: ct(d, x + 290, 540, "+", F(80), GOLD, 5)
    ct(d, W / 2, 800, "không phải gươm giáo", F(50, "Bold"), GOLD, 4)
    return im


def g_gia_thoc(W, H, load):
    im = dark_bg(load, "ND_01", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 170, "NĂM 194 · DUYỆN CHÂU", F(64), GOLD, 6)
    d.rounded_rectangle([360, 320, 1560, 700], 34, fill=PANEL, outline=GOLD, width=6)
    ct(d, W / 2, 420, "1 HỘC THÓC", F(96), (255, 255, 255), 6)
    ct(d, W / 2, 520, "=", F(70), GOLD, 5)
    ct(d, W / 2, 615, "HƠN 50 VẠN TIỀN", F(96), GOLD, 6)
    ct(d, W / 2, 800, "Tam Quốc Chí: “người ăn thịt người”", F(46, "Bold"), CREAM, 4)
    return im


def g_the_ngu(W, H, load):
    im = dark_bg(load, "ND_16", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 110, "THẾ NGỮ: BA NGÀY LƯƠNG", F(66), GOLD, 6)
    cols = ((500, "SÁCH CHÉP", GREEN, ["Ba ngày lương, không phải nhiều tháng", "Lấy ở huyện quê Đông A",
                                        "Vì thế không lên được Tam công"]),
            (1420, "SÁCH KHÔNG NÓI", RED, ["Giết bao nhiêu người", "Binh lính có biết hay không", "Tào Tháo nghĩ gì"]))
    for x, t, c, rows in cols:
        d.rounded_rectangle([x - 420, 220, x + 420, 310], 20, fill=c + (240,))
        ct(d, x, 265, t, F(46), (255, 255, 255), 0)
        for i, r in enumerate(rows):
            y = 390 + i * 120
            d.rounded_rectangle([x - 420, y - 52, x + 420, y + 52], 18, fill=PANEL)
            ct(d, x, y, r, F(38 if len(r) < 30 else 33, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 790, "Thế Ngữ: sách chép chuyện ngoài lề, kém tin cậy hơn chính sử", F(38, "Bold"), CREAM, 4)
    return im


def g_don_dien(W, H, load):
    im = dark_bg(load, "ND_19", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "BÀI HỌC TỪ NẠN ĐÓI", F(70), GOLD, 6)
    y = 470; d.line([(220, y), (1700, y)], fill=CREAM, width=8)
    pts = [("194", "Nạn đói", "quân cạn lương", (150, 150, 150)), ("196", "Đồn điền Hứa Hạ", "Táo Chi · Hàn Hạo", GOLD),
           ("Năm đầu", "Hàng trăm vạn", "hộc thóc", GOLD)]
    for i, (a, b, c, col) in enumerate(pts):
        x = 380 + i * 580
        d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=col, outline=(0, 0, 0), width=4)
        ct(d, x, y - 90, a, F(56), (255, 255, 255), 5)
        ct(d, x, y + 95, b, F(48), col, 5)
        ct(d, x, y + 165, c, F(38, "Bold"), (255, 255, 255), 4)
    ct(d, W / 2, 810, "Ai nuôi được quân, người đó mới đánh được trận", F(44, "Bold"), CREAM, 4)
    return im


def g_tho(W, H, load):
    im = dark_bg(load, "ND_23", 0.3); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "HAO LÝ HÀNH", F(76), GOLD, 6)
    ct(d, W / 2, 210, "Tào Tháo", F(40, "Bold"), CREAM, 3)
    d.rounded_rectangle([330, 290, 1590, 850], 30, fill=PANEL, outline=GOLD, width=4)
    for i, t in enumerate(["Áo giáp sinh rận, muôn họ chết dần", "Xương trắng phơi ngoài đồng",
                           "Nghìn dặm không nghe tiếng gà gáy", "Trăm người sống sót còn một",
                           "Nghĩ đến mà đứt ruột"]):
        ct(d, W / 2, 370 + i * 100, "“" + t + "”" if i in (0, 4) else t, F(46, "Bold"), (255, 255, 255), 0)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "ND_25", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 200, W / 2 + 150, 270], 12, fill=RED)
    ct(d, W / 2, 235, "BÌNH LUẬN", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 400, "TÀO THÁO THẮNG Ở PHƯƠNG BẮC NHỜ...", F(64), (255, 255, 255), 6)
    for x, t, c in ((540, "TÀI CẦM QUÂN", RED), (1380, "LO ĐƯỢC CÁI ĂN", GREEN)):
        d.rounded_rectangle([x - 340, 540, x + 340, 680], 30, fill=c, outline=(0, 0, 0), width=5)
        ct(d, x, 610, t, F(54), (255, 255, 255), 0)
    ct(d, W / 2, 610, "hay", F(48, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "ND_24", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Tam Quốc Chí (Võ Đế kỷ, Trình Dục truyện)",
                           "Bùi Tùng Chi chú thích Tam Quốc Chí, dẫn sách Thế Ngữ", "Hậu Hán Thư",
                           "Tào Tháo – Hao Lý Hành", "Tào Thực – văn tả trận dịch năm 217"]):
        d.text((110, 220 + i * 56), "• " + s, font=F(32, "Bold"), fill=CREAM)
    d.rounded_rectangle([1160, 540, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1480, 600, "HỒ SƠ TIẾP THEO", F(30, "Bold"), (212, 169, 58), 0)
    ct(d, 1480, 700, "ĐĂNG KÝ KÊNH", F(62), (255, 255, 255), 0)
    ct(d, 1480, 790, "để không bỏ lỡ", F(44, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(52), fill=CREAM)
    return im


GFX = dict(ho_tich=g_ho_tich, so_sach=g_so_sach, ba_tai_hoa=g_ba_tai_hoa, gia_thoc=g_gia_thoc, the_ngu=g_the_ngu,
           don_dien=g_don_dien, tho=g_tho, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
DN, ST = "DN", "ST"

PLAN = [
    (0, [S("ND_01"), S("ND_01", 0.45, 0.55, 1.7, cap="Năm 194 · Duyện Châu")]),
    (1, [S("ND_01", 0.72, 0.6, 1.7, src="Tam Quốc Chí")]),
    (3, [S("ND_02"), S("ND_02", 0.3, 0.62, 1.7)]),
    (4, [S("ND_02", 0.8, 0.45, 1.7)]),
    (5, [S("ND_03", 0.5, 0.45, 1.3)]),
    (6, [S("ND_03"), S("ND_03", 0.25, 0.62, 1.7, lab=DN)]),
    (7, [S("ND_03", 0.55, 0.55, 1.6, lab=ST)]),
    (9, [S("ND_04")]),
    (10, [S("ND_04", 0.22, 0.6, 1.7, cap="Năm 157 · khoảng 56 triệu người"), S("ND_04", 0.62, 0.6, 1.6)]),
    (11, [S("ND_05"), S("ND_05", 0.3, 0.6, 1.7, cap="Năm 263 · khoảng 7,6 triệu")]),
    (12, [G("ho_tich")]),
    (13, [S("ND_05", 0.7, 0.4, 1.7)]),
    (14, [S("ND_06")]),
    (15, [G("so_sach")]),
    (16, [S("ND_06", 0.2, 0.62, 1.7), S("ND_06", 0.78, 0.42, 1.7)]),
    (17, [S("ND_06", 0.45, 0.6, 1.7)]),
    (18, [S("ND_06", 0.5, 0.5, 1.15, mode="pan_l")]),
    (19, [S("ND_07")]),
    (20, [S("ND_07", 0.2, 0.42, 1.7)]),
    (21, [G("ba_tai_hoa")]),
    (22, [S("ND_07", 0.8, 0.5, 1.7)]),
    (23, [S("ND_08"), S("ND_08", 0.35, 0.28, 1.7, cap="Năm 190 · Đổng Trác đốt Lạc Dương")]),
    (24, [S("ND_08", 0.4, 0.68, 1.6)]),
    (25, [S("ND_09"), S("ND_09", 0.85, 0.28, 1.8, cap="Năm 193 · Tào Tháo đánh Từ Châu")]),
    (26, [S("ND_09", 0.35, 0.65, 1.6, src="Hậu Hán Thư", cap="Sông Tứ nghẽn dòng")]),
    (27, [S("ND_09", 0.55, 0.4, 1.4, mode="out")]),
    (28, [S("ND_10"), S("ND_10", 0.25, 0.45, 1.7)]),
    (29, [S("ND_07", 0.5, 0.45, 1.6)]),
    (30, [S("ND_10", 0.75, 0.5, 1.6)]),
    (31, [S("ND_11"), S("ND_11", 0.17, 0.42, 1.7, cap="Quân Viên Thiệu · Hà Bắc")]),
    (32, [S("ND_11", 0.65, 0.62, 1.7, cap="Quân Viên Thuật · Giang Hoài")]),
    (33, [S("ND_11", 0.5, 0.5, 1.15, mode="pan_r")]),
    (34, [S("ND_24", 0.45, 0.55, 1.6)]),
    (35, [S("ND_12")]),
    (36, [S("ND_12", 0.65, 0.25, 1.8, cap="Lã Bố đánh úp Duyện Châu")]),
    (37, [S("ND_12", 0.3, 0.6, 1.7, cap="Bộc Dương · hơn 100 ngày"), S("ND_12", 0.55, 0.75, 1.6)]),
    (38, [S("ND_13", 0.6, 0.45, 1.25)]),
    (39, [G("gia_thoc")]),
    (40, [S("ND_13", 0.35, 0.3, 1.6)]),
    (41, [S("ND_14"), S("ND_14", 0.45, 0.68, 1.6, cap="Thư mời của Viên Thiệu")]),
    (42, [S("ND_14", 0.25, 0.5, 1.7)]),
    (43, [S("ND_14", 0.8, 0.45, 1.7, cap="Mưu sĩ Trình Dục")]),
    (44, [S("CHAR_TRINH_DUC", 0.25, 0.4, 1.5), S("ND_14", 0.55, 0.5, 1.25, mode="pan_r")]),
    (45, [S("ND_14", 0.25, 0.45, 1.5)]),
    (46, [S("CHAR_TRINH_DUC", 0.72, 0.4, 1.7, lab=ST, src="Tam Quốc Chí · Trình Dục truyện")]),
    (48, [S("ND_16")]),
    (49, [S("ND_16", 0.65, 0.45, 1.7, cap="Sử gia Bùi Tùng Chi", src="Thế Ngữ")]),
    (50, [S("ND_15"), S("ND_15", 0.3, 0.45, 1.7, cap="Huyện Đông A · quê Trình Dục"), S("ND_02", 0.75, 0.42, 1.6)]),
    (51, [S("ND_15", 0.8, 0.62, 1.6)]),
    (53, [G("the_ngu")]),
    (55, [S("ND_16", 0.35, 0.4, 1.4, mode="out")]),
    (56, [S("ND_17"), S("ND_17", 0.5, 0.45, 1.6, cap="Tào Phi định phong Trình Dục làm Tam công", src="Tam Quốc Chí")]),
    (57, [S("ND_17", 0.45, 0.25, 1.7)]),
    (58, [S("ND_18"), S("ND_18", 0.38, 0.45, 1.7)]),
    (60, [S("ND_18", 0.65, 0.72, 1.6), S("ND_02", 0.3, 0.62, 1.5)]),
    (61, [S("ND_19")]),
    (62, [S("ND_19", 0.18, 0.5, 1.7, cap="Năm 196 · đồn điền Hứa Hạ"), S("ND_19", 0.55, 0.65, 1.6)]),
    (63, [G("don_dien")]),
    (64, [S("ND_20"), S("ND_20", 0.2, 0.6, 1.7)]),
    (65, [S("ND_20", 0.33, 0.42, 1.7)]),
    (66, [S("ND_20", 0.8, 0.6, 1.6)]),
    (67, [S("ND_21")]),
    (68, [S("ND_21", 0.5, 0.55, 1.6, cap="Năm 217 · đại dịch phương Bắc")]),
    (69, [S("ND_22"), S("ND_22", 0.75, 0.55, 1.7, cap="Tào Thực, con trai Tào Tháo"), S("ND_21", 0.2, 0.62, 1.6)]),
    (70, [S("ND_22", 0.55, 0.28, 1.7, cap="4 trong 7 văn nhân Kiến An qua đời")]),
    (71, [S("ND_21", 0.5, 0.5, 1.15, mode="pan_l")]),
    (72, [S("ND_23")]),
    (73, [S("ND_23", 0.7, 0.5, 1.6), S("ND_23", 0.3, 0.65, 1.7)]),
    (75, [G("tho")]),
    (77, [S("ND_09", 0.35, 0.6, 1.5)]),
    (78, [S("ND_23", 0.3, 0.6, 1.5)]),
    (79, [S("ND_23", 0.78, 0.3, 1.6)]),
    (80, [S("ND_03", 0.25, 0.6, 1.6, lab=DN)]),
    (81, [S("ND_24"), S("ND_24", 0.45, 0.5, 1.7, lab=ST)]),
    (82, [S("ND_08", 0.4, 0.65, 1.5), S("ND_09", 0.3, 0.68, 1.5), S("ND_01", 0.15, 0.5, 1.6), S("ND_24", 0.5, 0.8, 1.7)]),
    (83, [S("ND_24", 0.5, 0.5, 1.15, mode="out")]),
    (84, [G("binh_luan")]),
    (85, [S("ND_25", 0.72, 0.5, 1.6), G("end", end=True)]),
]

CLIPS = {
    1: dict(a=0.8, b=39.6, head="BA NGÀY LƯƠNG BÍ ẨN\nCỦA QUÂN TÀO THÁO"),
    2: dict(a=209.8, b=259.4, head="MƯU SĨ TÀO THÁO\nVÀ TRANG SỬ ĐEN TỐI"),
    3: dict(a=39.6, b=90.3, head="TAM QUỐC GIẾT\n9/10 DÂN SỐ?"),
}
FOCUS = {"ND_01": (0.4, 0.72), "ND_02": (0.3, 0.8), "ND_03": (0.25, 0.55), "ND_04": (0.2, 0.62), "ND_05": (0.3, 0.6),
         "ND_06": (0.2, 0.78), "ND_07": (0.2, 0.8), "ND_08": (0.4, 0.85), "ND_09": (0.35, 0.75), "ND_10": (0.25, 0.6),
         "ND_11": (0.17, 0.65), "ND_12": (0.3, 0.65), "ND_13": (0.4, 0.75), "ND_14": (0.25, 0.8), "ND_15": (0.3, 0.6),
         "ND_16": (0.5, 0.68), "ND_17": (0.45, 0.55), "ND_18": (0.38, 0.5), "ND_19": (0.18, 0.55), "ND_20": (0.3, 0.8),
         "ND_21": (0.2, 0.55), "ND_22": (0.6, 0.78), "ND_23": (0.3, 0.7), "ND_24": (0.45, 0.55), "ND_25": (0.25, 0.72),
         "CHAR_TRINH_DUC": (0.25, 0.72), "CHAR_TAO_THAO": (0.2, 0.45)}

CLIPS[9] = dict(a=0.0, b=406.8,  # b = T trong sents.json + 2.3
    head="MẶT TỐI THỜI TAM QUỐC\nNẠN ĐÓI MÀ TIỂU THUYẾT KHÔNG KỂ", cta=False, vb="auto", suffix="TikTok_Doc")

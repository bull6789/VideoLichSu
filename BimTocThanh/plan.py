"""Ke hoach dung: Bim toc day chay (khuon ngoi thu hai, format 1 video ngang duy nhat tu 02/01/2027)."""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "BimTocThanh"
FPS = 30
HOOK = None  # khung dau la bia 03_BIA_NGANG (da co chu to), khong phu them hook
KEYS = ["bím", "bím đuôi sam", "đuôi bím", "cái bím", "chấy", "chấy rận", "mất đầu", "giữ đầu", "giữ tóc", "cắt tóc",
        "người Mãn", "người Hán", "Trung Hoa", "triều đình", "thợ cạo", "cạo", "trán", "phản nghịch", "bất hiếu",
        "thần phục", "dấu", "hộ chiếu", "giấy thông hành", "cướp hồn", "linh hồn", "vệ sinh", "vũ khí chính trị",
        "cách mạng", "Quảng Đông", "Trường Sa", "Phổ Nghi", "thời Thanh", "phóng đại", "cái nhục", "cúi đầu",
        "tự do", "tang tóc", "mất gốc", "quên gốc", "nước máy", "xà phòng", "mùi hôi", "tiền và nước"]

import os as _os
FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.3, blur=8):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, GREY, WHITE, CREAM = (255, 210, 58), (200, 50, 43), (110, 110, 110), (255, 255, 255), (246, 231, 176)


def g_giu_toc(W, H, load):
    im = dark_bg(load, "canh02", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 200, "CÂU NÓI TRUYỀN KHẮP NƠI", F(50, "Bold"), CREAM, 4)
    d.rounded_rectangle([260, 320, 1660, 520], 26, fill=(20, 14, 10, 215), outline=GOLD, width=6)
    ct(d, W / 2, 420, "GIỮ TÓC THÌ MẤT ĐẦU", F(92), GOLD, 6)
    d.rounded_rectangle([260, 580, 1660, 780], 26, fill=(20, 14, 10, 215), outline=WHITE, width=6)
    ct(d, W / 2, 680, "GIỮ ĐẦU THÌ CẮT TÓC", F(92), WHITE, 6)
    return im


def g_dau_an(W, H, load):
    im = dark_bg(load, "canh02", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "CÁI BÍM LÀ DẤU ĐÓNG LÊN ĐẦU", F(70), GOLD, 6)
    for x, t1, lines, col in ((520, "BÚI TÓC", ["tóc da của cha mẹ", "mặt mũi, gốc rễ"], (90, 90, 90)),
                              (1400, "TRÁN CẠO + BÍM", ["bằng chứng đã cúi đầu", "nhìn từ xa là biết"], RED)):
        d.rounded_rectangle([x - 360, 260, x + 360, 680], 28, fill=(20, 14, 10, 220), outline=col, width=8)
        d.rectangle([x - 352, 268, x + 352, 380], fill=col)
        ct(d, x, 324, t1, F(62), WHITE, 0)
        for i, t in enumerate(lines): ct(d, x, 480 + i * 100, t, F(48, "Bold"), CREAM if col != RED else GOLD, 3)
    ct(d, W / 2, 480, "→", F(110), GOLD, 5)
    ct(d, W / 2, 760, "“Cái trán của bạn khai báo thay bạn.”", F(50, "Bold"), WHITE, 4)
    return im


def g_ho_chieu(W, H, load):
    im = dark_bg(load, "canh02", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 160, "CHỈ MỘT THẾ HỆ SAU", F(56, "Bold"), CREAM, 4)
    d.rounded_rectangle([200, 330, 860, 650], 28, fill=(20, 14, 10, 220), outline=(120, 120, 120), width=8)
    ct(d, 530, 430, "BỊ ÉP BẰNG DAO", F(56), WHITE, 4); ct(d, 530, 550, "dấu nhục", F(50, "Bold"), (200, 200, 200), 3)
    ct(d, W / 2, 490, "→", F(130), GOLD, 6)
    d.rounded_rectangle([1060, 330, 1720, 650], 28, fill=(20, 14, 10, 220), outline=GOLD, width=8)
    ct(d, 1390, 430, "HỘ CHIẾU", F(70), GOLD, 5); ct(d, 1390, 550, "giữ mạng", F(50, "Bold"), WHITE, 3)
    ct(d, W / 2, 750, "Không có bím = bị coi là phản nghịch", F(54, "Bold"), WHITE, 4)
    return im


def g_tin_don(W, H, load):
    im = dark_bg(load, "canh01", 0.25); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 200, 170, W / 2 + 200, 250], 14, fill=GREY + (240,))
    ct(d, W / 2, 210, "LỜI ĐỒN", F(44), WHITE, 0)
    for i, t in enumerate(["“Bím đầy chấy”", "“Mùi chua thối đến nửa phố”", "“Người Tây nhìn thấy đã nôn mửa”"]):
        y = 390 + i * 145
        d.rounded_rectangle([300, y - 65, 1620, y + 65], 22, fill=(20, 14, 10, 215))
        ct(d, W / 2, y, t, F(62, "Bold"), GOLD if i == 0 else WHITE, 4)
    ct(d, W / 2, 290, "Người đương thời đồn – có chuyện kể", F(42, "Bold"), (200, 200, 200), 3)
    return im


def g_giau_ngheo(W, H, load):
    im = dark_bg(load, "canh01", 0.25); d = ImageDraw.Draw(im)
    ct(d, W / 2, 110, "BẨN LÀ CHUYỆN TIỀN VÀ NƯỚC", F(72), GOLD, 6)
    for x, t1, lines, col in ((520, "NGƯỜI GIÀU", ["người hầu, dầu thơm", "bím bóng mượt", "thơm tho sạch sẽ"], (40, 110, 190)),
                              (1400, "NGƯỜI NGHÈO", ["mồ hôi, thiếu nước", "không có thời gian", "chấy rận, mùi hôi"], RED)):
        d.rounded_rectangle([x - 380, 200, x + 380, 740], 28, fill=(20, 14, 10, 220), outline=col, width=8)
        d.rectangle([x - 372, 208, x + 372, 320], fill=col)
        ct(d, x, 264, t1, F(62), WHITE, 0)
        for i, t in enumerate(lines): ct(d, x, 420 + i * 110, t, F(50, "Bold"), WHITE, 3)
    return im


def g_ly_do(W, H, load):
    im = dark_bg(load, "canh02", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 120, "CUỐI THỜI THANH: ĐỀ XUẤT CẮT BÍM", F(64), GOLD, 6)
    for i, t in enumerate(["Vướng víu", "Hại sức khỏe", "Mất vệ sinh", "Bị người nước ngoài cười"]):
        y = 260 + i * 122
        d.rounded_rectangle([420, y - 58, 1500, y + 58], 20, fill=(20, 14, 10, 215))
        d.ellipse([470, y - 30, 530, y + 30], fill=RED); ct(d, 500, y, str(i + 1), F(36), WHITE, 0)
        d.text((580, y), t, font=F(54, "Bold"), fill=WHITE, anchor="lm")
    ct(d, W / 2, 770, "Lần đầu tiên, vệ sinh thành vũ khí chính trị", F(48, "Bold"), GOLD, 4)
    return im


def g_tu_do(W, H, load):
    im = dark_bg(load, "canh01", 0.27); d = ImageDraw.Draw(im)
    ct(d, W / 2, 170, "CÙNG MỘT NHÁT KÉO", F(70), WHITE, 6)
    for x, t1, t2, col in ((560, "TỰ DO", "người trẻ: đầu nhẹ tênh", (40, 140, 80)), (1360, "TANG TÓC", "người già: mất gốc", (90, 90, 90))):
        d.rounded_rectangle([x - 340, 300, x + 340, 620], 30, fill=col + (235,), outline=(0, 0, 0), width=6)
        ct(d, x, 410, t1, F(92), WHITE, 5); ct(d, x, 540, t2, F(44, "Bold"), CREAM, 3)
    ct(d, W / 2, 740, "Bỏ dấu ấn cũng đau như lúc bị ép mang nó", F(50, "Bold"), GOLD, 4)
    return im


def g_phong_dai(W, H, load):
    im = dark_bg(load, "canh01", 0.22); d = ImageDraw.Draw(im)
    ct(d, W / 2, 190, "LỜI ĐỒN: chấy rận · mùi thối · nửa năm không gội", F(50, "Bold"), (210, 210, 210), 4)
    d.rounded_rectangle([W / 2 - 560, 280, W / 2 + 560, 420], 20, outline=RED, width=10)
    ct(d, W / 2, 350, "PHẦN NHIỀU LÀ PHÓNG ĐẠI", F(64), RED, 4)
    ct(d, W / 2, 580, "CÁI BẨN THẬT", F(70), WHITE, 6)
    ct(d, W / 2, 700, "bị ép cúi đầu hơn 260 năm", F(76), GOLD, 6)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "canh02", 0.28); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 170, W / 2 + 150, 240], 12, fill=RED)
    ct(d, W / 2, 205, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 360, "THỢ CẠO DÍ DAO VÀO TRÁN BẠN", F(74), WHITE, 6)
    for x, t, c in ((540, "CẠO ĐỂ GIỮ ĐẦU", RED), (1380, "GIỮ TÓC CHA MẸ", (40, 110, 190))):
        d.rounded_rectangle([x - 360, 520, x + 360, 670], 30, fill=c, outline=(0, 0, 0), width=5)
        ct(d, x, 595, t, F(56), WHITE, 0)
    ct(d, W / 2, 595, "hay", F(48, "Bold"), GOLD, 4)
    ct(d, W / 2, 760, "Bình luận thật lòng đi", F(50, "Bold"), CREAM, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "canh02", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 160), "HỒ SƠ LỊCH SỬ", font=F(60), fill=CREAM)
    d.text((110, 260), "Vai “bạn” trong video là hư cấu", font=F(34, "Bold"), fill=(200, 200, 200))
    d.rounded_rectangle([980, 480, 1800, 860], 22, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1390, 540, "HỒ SƠ TIẾP THEO", F(32, "Bold"), (212, 169, 58), 0)
    ct(d, 1390, 650, "THỨ TRÊN ĐẦU", F(70), WHITE, 0)
    ct(d, 1390, 760, "bị dùng để trị tội", F(52, "Bold"), GOLD, 0)
    return im


GFX = dict(giu_toc=g_giu_toc, dau_an=g_dau_an, ho_chieu=g_ho_chieu, tin_don=g_tin_don, giau_ngheo=g_giau_ngheo,
           ly_do=g_ly_do, tu_do=g_tu_do, phong_dai=g_phong_dai, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
A, B = "canh01", "canh02"   # A = pho cat bim (dau the ky 20), B = tho cao thoi Thanh
HC, ST, LD = "HC", "ST", "LD"

PLAN = [
    (0, [S("bia", mode="in")]),
    (1, [S(B, 0.8, 0.25, 1.8, mode="in")]),
    (2, [S(B, 0.62, 0.5, 1.15, lab=HC)]),
    (3, [S(B, 0.78, 0.38, 1.7, lab=HC)]),
    (5, [S(A, 0.5, 0.5, 1.05, mode="pan_r")]),
    (6, [S(B, 0.5, 0.3, 1.7)]),
    (8, [S(A, 0.2, 0.68, 1.6)]),
    (10, [S(B, 0.52, 0.38, 1.8, lab=ST, cap="Lệnh của triều đình Mãn")]),
    (12, [S(B, 0.8, 0.22, 1.9, mode="in")]),
    (14, [G("giu_toc")]),
    (16, [S(B, 0.74, 0.36, 1.6)]),
    (18, [G("dau_an")]),
    (21, [S(A, 0.55, 0.3, 1.5)]),
    (22, [S(B, 0.6, 0.5, 1.15, lab=HC, mode="out")]),
    (23, [S(A, 0.2, 0.65, 1.6)]),
    (25, [S(B, 0.6, 0.35, 1.4)]),
    (27, [S(A, 0.42, 0.5, 1.7, lab=HC)]),
    (28, [S(A, 0.48, 0.85, 2.0)]),
    (30, [G("ho_chieu")]),
    (32, [S(B, 0.5, 0.4, 1.7)]),
    (33, [S(B, 0.76, 0.4, 1.9, lab=HC)]),
    (34, [S(B, 0.6, 0.5, 1.1, lab=HC, mode="out"), S(A, 0.18, 0.66, 1.7)]),
    (37, [S(A, 0.55, 0.45, 1.9, lab=ST, cap="Chỉ đàn ông Hán phải mang dấu")]),
    (39, [S(A, 0.68, 0.42, 1.7)]),
    (41, [S(B, 0.76, 0.28, 1.8, cap="Khoảng mười ngày cạo một lần")]),
    (42, [S(B, 0.9, 0.6, 1.8)]),
    (44, [S(B, 0.88, 0.55, 1.6), S(B, 0.76, 0.78, 1.9)]),
    (46, [S(A, 0.28, 0.32, 1.6)]),
    (48, [S(A, 0.2, 0.4, 1.5)]),
    (49, [G("tin_don")]),
    (51, [S(A, 0.65, 0.4, 1.4, lab=HC)]),
    (52, [S(B, 0.74, 0.38, 1.7)]),
    (55, [G("giau_ngheo")]),
    (58, [S(A, 0.42, 0.55, 1.5)]),
    (59, [S(A, 0.45, 0.85, 1.8, lab=LD)]),
    (61, [S(A, 0.6, 0.35, 1.5)]),
    (63, [S(A, 0.8, 0.85, 2.0)]),
    (65, [S(B, 0.55, 0.5, 1.1, mode="out")]),
    (67, [S(A, 0.7, 0.4, 1.8)]),
    (69, [S(A, 0.9, 0.4, 1.6)]),
    (71, [S(B, 0.74, 0.4, 2.0)]),
    (72, [S(B, 0.5, 0.38, 1.6, lab=ST, cap="Cuối thời Thanh")]),
    (73, [G("ly_do")]),
    (75, [S(A, 0.5, 0.5, 1.1, mode="in")]),
    (76, [S(B, 0.6, 0.35, 1.3)]),
    (77, [S(A, 0.25, 0.3, 1.5)]),
    (79, [S(A, 0.32, 0.42, 1.8, lab=ST, cap="Quảng Đông · Trường Sa")]),
    (81, [S(A, 0.45, 0.85, 1.7, lab=HC)]),
    (83, [S(A, 0.68, 0.4, 1.7)]),
    (84, [S(A, 0.42, 0.5, 1.6, lab=ST, cap="Phổ Nghi – hoàng đế cuối cùng")]),
    (86, [S(A, 0.38, 0.5, 1.9)]),
    (88, [S(A, 0.18, 0.68, 1.6, mode="in")]),
    (89, [S(A, 0.88, 0.35, 1.7, mode="in")]),
    (90, [G("tu_do")]),
    (93, [G("phong_dai")]),
    (95, [S(B, 0.6, 0.5, 1.2, mode="in")]),
    (96, [S(B, 0.5, 0.38, 1.6), S(B, 0.76, 0.4, 1.8)]),
    (97, [S(A, 0.5, 0.85, 1.6)]),
    (99, [G("binh_luan")]),
    (101, [G("end", end=True)]),
]

# am thanh
PAUSE_PARA = 0.9
PAUSE = {}
NEN = "nen_toi"
NEN_DB = -27
SFX = [(1, 0.0, "impact", -16), (2, 1.2, "kim_loai", -20), (30, -0.1, "whoosh", -18), (52, -0.1, "whoosh", -18),
       (60, 0.0, "tim", -18), (77, 0.0, "trong", -16), (95, -0.1, "impact", -17), (98, 0.5, "chuong", -19)]

# Format tu 02/01/2027: 1 video ngang duy nhat, khong dung clip doc.
CLIPS = {}
FOCUS = {}

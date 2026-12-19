"""Ke hoach dung: Se ra sao neu ban la nguoi linh giu no than Co Loa (khuon ngoi thu hai)."""
import os as _os
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "NoThan_CoLoa"
FPS = 30
HOOK = ("SẼ RA SAO NẾU BẠN GIỮ NỎ THẦN", "VÀ NÓ BỖNG HẾT THIÊNG?")
KEYS = ["nỏ thần", "Cổ Loa", "Triệu Đà", "Trọng Thủy", "Mỵ Châu", "An Dương Vương", "Kim Quy", "Cao Lỗ",
        "chiếc lẫy", "lẫy", "lẫy giả", "hộp tên", "cỗ máy", "sợi chỉ", "kho nỏ", "Cầu Vực", "mũi tên đồng",
        "lông ngỗng", "mất thiêng", "im lặng", "hô lên", "Sử chép", "Truyền thuyết kể", "giếng", "biển",
        "bí mật", "tráo", "gián điệp", "phò mã", "biết nhiều thì chết sớm"]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, BLUE, GREY = (255, 210, 58), (200, 50, 43), (40, 110, 190), (120, 120, 120)


def g_khao_co(W, H, load):
    im = dark_bg(load, "NT_06", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 170, 190, W / 2 + 170, 260], 12, fill=BLUE)
    ct(d, W / 2, 225, "SỬ THẬT · KHẢO CỔ", F(34, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 400, "1959 · CẦU VỰC · CỔ LOA", F(70), (255, 255, 255), 6)
    ct(d, W / 2, 560, "HÀNG VẠN", F(150), GOLD, 8)
    ct(d, W / 2, 700, "mũi tên đồng trong một kho", F(54, "Bold"), (255, 255, 255), 4)
    return im


def g_lua_chon(W, H, load):
    im = dark_bg(load, "NT_11", 0.3); d = ImageDraw.Draw(im)
    ct(d, W / 2, 250, "NẾU LÀ BẠN?", F(84), (255, 255, 255), 6)
    for x, t, s, c in ((560, "HÔ LÊN", "cả thành biết nỏ mất thiêng", RED), (1360, "IM LẶNG", "sáng mai vẫn phải bắn", BLUE)):
        d.rounded_rectangle([x - 320, 420, x + 320, 640], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 500, t, F(80), (255, 255, 255), 0)
        ct(d, x, 590, s, F(34, "Bold"), (255, 240, 220), 0)
    ct(d, W / 2, 530, "hay", F(50, "Bold"), GOLD, 4)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "NT_14", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 200, W / 2 + 150, 270], 12, fill=RED)
    ct(d, W / 2, 235, "BÌNH LUẬN", F(36, "Bold"), (255, 255, 255), 0)
    ct(d, W / 2, 380, "BẠN SẼ CHỌN GÌ?", F(88), (255, 255, 255), 6)
    for x, t, c in ((560, "HÔ LÊN", RED), (1360, "IM LẶNG", BLUE)):
        d.rounded_rectangle([x - 300, 520, x + 300, 660], 30, fill=c, outline=(0, 0, 0), width=5)
        ct(d, x, 590, t, F(72), (255, 255, 255), 0)
    ct(d, W / 2, 590, "hay", F(48, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "NT_02", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Đại Việt sử ký toàn thư – Ngoại kỷ (chép theo truyền thuyết An Dương Vương)",
                           "Truyền thuyết Mỵ Châu – Trọng Thủy, nỏ thần Kim Quy",
                           "Khảo cổ học: kho mũi tên đồng Cầu Vực, Cổ Loa (1959)",
                           "Vai \"bạn\" – người lính giữ nỏ – là nhân vật hư cấu"]):
        d.text((110, 220 + i * 56), "• " + s, font=F(32, "Bold"), fill=(246, 231, 176))
    d.rounded_rectangle([1160, 560, 1800, 840], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1480, 620, "HỒ SƠ TIẾP THEO", F(30, "Bold"), (212, 169, 58), 0)
    ct(d, 1480, 720, "LẦN SAU", F(64), (255, 255, 255), 0)
    ct(d, 1480, 795, "ta đi tiếp…", F(44, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(52), fill=(246, 231, 176))
    return im


GFX = dict(khao_co=g_khao_co, lua_chon=g_lua_chon, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST, TT = "HC", "ST", "TT"

PLAN = [
    (0, [S("NT_01"), S("NT_01", 0.22, 0.5, 1.6)]),
    (1, [S("NT_02", lab=HC)]),
    (2, [S("NT_02", 0.6, 0.35, 1.6)]),
    (3, [S("NT_02", 0.82, 0.78, 1.8)]),
    (4, [S("NT_05", 0.35, 0.62, 1.7)]),
    (5, [S("NT_03", lab=ST, src="Đại Việt sử ký toàn thư"), S("NT_03", 0.45, 0.62, 1.8)]),
    (6, [S("NT_03", 0.25, 0.45, 1.8)]),
    (7, [S("NT_04", lab=TT), S("NT_04", 0.78, 0.5, 1.7)]),
    (8, [S("NT_01", 0.22, 0.45, 1.8, lab=HC)]),
    (9, [S("NT_05", 0.6, 0.5, 1.3)]),
    (10, [S("NT_05", 0.15, 0.42, 1.8)]),
    (11, [S("NT_05"), S("NT_05", 0.38, 0.65, 1.7)]),
    (12, [S("NT_05", 0.75, 0.22, 1.8)]),
    (13, [S("NT_02", 0.85, 0.8, 1.6)]),
    (14, [S("NT_05", 0.7, 0.3, 1.4)]),
    (15, [G("khao_co"), S("NT_06", 0.4, 0.7, 1.7, lab=ST, cap="1959 · Cầu Vực · Cổ Loa")]),
    (16, [S("NT_07", 0.55, 0.42, 1.8, lab=HC)]),
    (17, [S("NT_07")]),
    (18, [S("NT_07", 0.65, 0.45, 1.7, cap="Tướng Cao Lỗ")]),
    (19, [S("NT_07", 0.2, 0.5, 1.8)]),
    (20, [S("NT_07", 0.66, 0.4, 2.0)]),
    (21, [S("NT_10", 0.4, 0.45, 1.6)]),
    (22, [S("NT_11", 0.35, 0.5, 1.3)]),
    (23, [S("NT_11", 0.15, 0.4, 1.8)]),
    (24, [S("NT_08", lab=HC)]),
    (25, [S("NT_08", 0.42, 0.62, 1.8)]),
    (26, [S("NT_08", 0.55, 0.6, 1.4)]),
    (27, [S("NT_08", 0.8, 0.3, 1.8)]),
    (28, [S("NT_01", 0.25, 0.4, 1.9)]),
    (29, [S("NT_09"), S("NT_09", 0.3, 0.55, 1.7)]),
    (30, [S("NT_03", 0.75, 0.5, 1.7)]),
    (31, [S("NT_08", 0.82, 0.32, 1.9)]),
    (32, [S("NT_10", lab=HC)]),
    (33, [S("NT_10", 0.9, 0.42, 2.0, cap="Sợi chỉ ngang cửa kho")]),
    (34, [S("NT_10", 0.4, 0.4, 1.7)]),
    (35, [S("NT_10", 0.6, 0.5, 1.3)]),
    (36, [S("NT_10", 0.32, 0.65, 2.0)]),
    (37, [S("NT_07", 0.6, 0.38, 2.2)]),
    (38, [S("NT_10", 0.3, 0.62, 2.2)]),
    (39, [S("NT_10", 0.42, 0.42, 1.9)]),
    (40, [S("NT_11")]),
    (41, [G("lua_chon")]),
    (42, [S("NT_11", 0.3, 0.45, 1.8)]),
    (43, [S("NT_11", 0.15, 0.38, 2.0)]),
    (44, [S("NT_10", 0.42, 0.42, 1.6)]),
    (46, [S("NT_12", lab=HC)]),
    (47, [S("NT_12", 0.85, 0.82, 1.7), S("NT_02", 0.82, 0.75, 1.5)]),
    (48, [S("NT_05", 0.4, 0.6, 1.5)]),
    (49, [S("NT_12", 0.3, 0.7, 1.9)]),
    (50, [S("NT_12", 0.62, 0.45, 1.6)]),
    (51, [S("NT_12", 0.7, 0.3, 1.8)]),
    (52, [S("NT_12", 0.25, 0.25, 1.8)]),
    (53, [S("NT_12", 0.85, 0.85, 1.9)]),
    (54, [S("NT_12", 0.32, 0.7, 2.1)]),
    (56, [S("NT_03", 0.25, 0.42, 1.9), S("NT_09", 0.7, 0.4, 1.5)]),
    (57, [S("NT_13", 0.12, 0.55, 1.9)]),
    (58, [S("NT_13"), S("NT_13", 0.6, 0.4, 1.8)]),
    (59, [S("NT_10", 0.32, 0.65, 1.9)]),
    (60, [S("NT_13", 0.12, 0.6, 1.7)]),
    (61, [S("NT_13", 0.48, 0.75, 1.9, cap="Lông ngỗng trên đường")]),
    (62, [S("NT_13", 0.1, 0.5, 2.1)]),
    (63, [S("NT_10", 0.9, 0.42, 1.8)]),
    (64, [S("NT_09", 0.3, 0.55, 1.6)]),
    (65, [S("NT_13", 0.5, 0.7, 1.5)]),
    (66, [S("NT_14", 0.45, 0.62, 1.9, lab=TT), S("NT_04", 0.78, 0.5, 1.6, lab=TT)]),
    (67, [S("NT_14", 0.9, 0.5, 1.9, lab=TT)]),
    (68, [S("NT_14")]),
    (69, [S("NT_14", 0.25, 0.62, 1.8)]),
    (70, [S("NT_11", 0.2, 0.42, 1.5)]),
    (71, [G("binh_luan")]),
    (74, [G("end", end=True)]),
]

CLIPS = {
    1: dict(a=0.9, b=33.4, head="NỎ THẦN CỔ LOA\nBỖNG HẾT THIÊNG?"),
    9: dict(a=0.0, b=295.6, head="SẼ RA SAO NẾU BẠN\nGIỮ NỎ THẦN?", cta=False, vb="auto", suffix="TikTok_Doc"),
}
FOCUS = {"NT_01": (0.15, 0.3), "NT_02": (0.15, 0.85), "NT_03": (0.25, 0.75), "NT_04": (0.35, 0.8),
         "NT_05": (0.15, 0.75), "NT_06": (0.35, 0.75), "NT_07": (0.2, 0.66), "NT_08": (0.42, 0.8),
         "NT_09": (0.25, 0.35), "NT_10": (0.3, 0.9), "NT_11": (0.15, 0.32), "NT_12": (0.3, 0.85),
         "NT_13": (0.1, 0.6), "NT_14": (0.25, 0.9)}

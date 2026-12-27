"""Ke hoach dung: Se ra sao neu ban phai xieng mo Le Van Duyet? (khuon ngoi thu hai)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "MoLeVanDuyet"
FPS = 30
HOOK = ("SẼ RA SAO NẾU BẠN NHẬN LỆNH", "XIỀNG MỘ MỘT VỊ THÁNH?")
KEYS = ["Lê Văn Duyệt", "Tả quân", "Gia Định", "Minh Mạng", "Nguyễn Ánh", "Tây Sơn", "Tổng trấn", "Nam Bộ", "Nam Kỳ",
        "kênh Vĩnh Tế", "Vĩnh Tế", "Đức Thượng Công", "Huế", "Bạch Xuân Nguyên", "mật chỉ", "Lê Văn Khôi", "Phiên An",
        "quân Xiêm", "Xiêm", "Mả Ngụy", "phản nghịch", "rước giặc ngoài", "Đình thần", "bảy tội", "hai tội", "một tội",
        "sung quân", "thắt cổ", "quan quách", "cáo sắc", "Thiệu Trị", "Tự Đức", "Lăng Ông Bà Chiểu", "Sài Gòn",
        "Quyền yêm Lê Văn Duyệt phục pháp xứ", "yêm", "hoạn quan", "thái giám", "san bằng", "xiềng", "xiềng sắt",
        "xiềng xích", "xích", "bia", "bia sỉ nhục", "bia tội", "cây cuốc", "cuốc", "nhát cuốc", "nhang", "ba nén nhang",
        "bà cụ", "bí mật", "hư cấu", "Sử chép", "Người đời sau còn kể", "công thần", "quyền thần", "lòng người",
        "chôn một sự thật", "không quên", "trừng trị", "trả thù", "khóa", "chịu phép nước", "đòn đau nhất",
        "sáu tỉnh", "sáu năm", "tám chữ", "Tám chữ", "chần chừ", "quay mặt đi"]

NEN = "nen_toi"
NEN_DB = -27
PAUSE_PARA = 0.9
PAUSE = {}
SFX = [(20, -0.2, "whoosh", -18), (33, 0.0, "impact", -17), (37, 0.0, "tim", -19), (43, 0.3, "impact", -17),
       (65, -0.2, "whoosh", -18), (72, 1.5, "chuong", -19)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, BLUE, GREEN, GREY = (255, 210, 58), (200, 50, 43), (40, 110, 190), (40, 140, 80), (120, 120, 120)
CREAM = (246, 231, 176)
WHITE = (255, 255, 255)
STONE = (150, 145, 135)


def g_bia(W, H, load):
    im = dark_bg(load, "LVD_02", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 110, "TÁM CHỮ TRÊN BIA · NĂM 1835", F(54), GOLD, 6)
    d.rounded_rectangle([W / 2 - 520, 180, W / 2 + 520, 640], 30, fill=(70, 68, 64, 245), outline=(30, 30, 30), width=8)
    d.rounded_rectangle([W / 2 - 490, 205, W / 2 + 490, 615], 22, outline=STONE, width=4)
    ct(d, W / 2, 300, "QUYỀN YÊM", F(110), WHITE, 6)
    ct(d, W / 2, 415, "LÊ VĂN DUYỆT", F(110), WHITE, 6)
    ct(d, W / 2, 530, "PHỤC PHÁP XỨ", F(110), WHITE, 6)
    ct(d, W / 2, 710, "Nghĩa là: đây là chỗ tên hoạn quan lộng quyền", F(48, "Bold"), CREAM, 4)
    ct(d, W / 2, 780, "Lê Văn Duyệt chịu phép nước", F(48, "Bold"), CREAM, 4)
    return im


def g_ban_an(W, H, load):
    im = dark_bg(load, "LVD_11", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "ĐÌNH THẦN NGHỊ ÁN NGƯỜI ĐÃ CHẾT", F(62), GOLD, 6)
    for i, (n, t, col) in enumerate((("7", "TỘI PHẢI CHÉM", RED), ("2", "TỘI PHẢI THẮT CỔ", (170, 90, 30)),
                                     ("1", "TỘI SUNG QUÂN", GREY))):
        x = 400 + i * 560
        d.rounded_rectangle([x - 240, 260, x + 240, 640], 28, fill=(20, 14, 10, 225), outline=col, width=8)
        ct(d, x, 400, n, F(190), col, 6)
        ct(d, x, 570, t, F(42 if len(t) < 15 else 36), WHITE, 4)
    ct(d, W / 2, 760, "Xin phá quan quách · truy đoạt cáo sắc cả cha mẹ", F(46, "Bold"), CREAM, 4)
    ct(d, W / 2, 840, "Thân thuộc bị tước phẩm hàm, ruộng đất bị tịch thu", F(46, "Bold"), CREAM, 4)
    return im


def g_dong_thoi_gian(W, H, load):
    im = dark_bg(load, "LVD_15", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "TỪ CÔNG THẦN ĐẾN NGÔI MỘ BỊ XIỀNG", F(62), GOLD, 6)
    y = 500; d.line([(140, y), (1780, y)], fill=CREAM, width=8)
    pts = [("1832", "Ông mất", "bỏ chức Tổng trấn"), ("1833", "Lê Văn Khôi", "dấy binh"), ("1835", "Thành vỡ", "mộ bị xiềng"),
           ("1841", "Thiệu Trị", "tháo xiềng"), ("Tự Đức", "Phục hồi", "quan tước")]
    for i, (a, b, c) in enumerate(pts):
        x = 260 + i * 350
        col = RED if i == 2 else (GREEN if i >= 3 else GOLD)
        d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=col, outline=(0, 0, 0), width=4)
        ct(d, x, y - 95, a, F(62 if len(a) < 6 else 52), WHITE, 5)
        ct(d, x, y + 95, b, F(44 if len(b) < 10 else 38), col, 5)
        ct(d, x, y + 160, c, F(34, "Bold"), WHITE, 4)
    ct(d, W / 2, 810, "Sáu năm mộ bị xiềng", F(52), CREAM, 5)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "LVD_16", 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 120, W / 2 + 150, 190], 12, fill=RED)
    ct(d, W / 2, 155, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 275, "VUA MINH MẠNG XIỀNG MỘ LÀ…", F(62), WHITE, 6)
    for x, t, c in ((500, "TRỪNG TRỊ QUYỀN THẦN", BLUE), (1420, "TRẢ THÙ NGƯỜI CHẾT", RED)):
        d.rounded_rectangle([x - 400, 360, x + 400, 500], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 430, t, F(50 if len(t) < 19 else 44), WHITE, 0)
    ct(d, W / 2, 430, "hay", F(48, "Bold"), GOLD, 4)
    ct(d, W / 2, 640, "NẾU LÀ BẠN ĐÊM ẤY?", F(62), WHITE, 6)
    for x, t, c in ((620, "BẮT BÀ CỤ", GREY), (1300, "QUAY MẶT ĐI", (170, 110, 40))):
        d.rounded_rectangle([x - 290, 720, x + 290, 850], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 785, t, F(52), WHITE, 0)
    ct(d, W / 2 - 10, 785, "hay", F(44, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "LVD_15", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Sử triều Nguyễn về án Lê Văn Duyệt (1835) và việc tháo xiềng (1841)",
                           "Tư liệu về Lăng Ông Bà Chiểu, Gia Định – Sài Gòn",
                           "Vai \"bạn\", gia đình bạn và đêm canh mộ là chi tiết hư cấu"]):
        d.text((110, 220 + i * 60), "• " + s, font=F(34, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 520, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 590, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 690, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 790, "Bạn có bắt bà cụ không?", F(40, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(bia=g_bia, ban_an=g_ban_an, dong_thoi_gian=g_dong_thoi_gian, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST, TT = "HC", "ST", "TT"
CD, CM = "CHAR_LE_VAN_DUYET", "CHAR_MINH_MANG"

PLAN = [
    (0, [S("LVD_01"), S("LVD_01", 0.33, 0.42, 1.7), S("LVD_01", 0.62, 0.6, 1.7)]),
    (1, [S("LVD_02", lab=HC, cap="Năm 1835 · Gia Định"), S("LVD_02", 0.68, 0.62, 1.8)]),
    (2, [S("LVD_01", 0.6, 0.3, 1.8)]),
    (3, [S("LVD_01", 0.3, 0.55, 1.9, lab=HC)]),
    (4, [S("LVD_02", 0.4, 0.5, 1.8, cap="Xiềng sắt và bia đá")]),
    (5, [S("LVD_02", 0.86, 0.6, 1.9)]),
    (6, [S("LVD_02", 0.15, 0.7, 1.8)]),
    (7, [S("LVD_02", 0.68, 0.65, 2.0)]),
    (8, [G("bia")]),
    (11, [S("LVD_13", 0.35, 0.4, 1.8, lab=HC)]),
    (12, [S("LVD_03", lab=HC), S("LVD_03", 0.25, 0.65, 1.8, lab=HC)]),
    (13, [S("LVD_03", 0.55, 0.78, 1.8)]),
    (14, [S("LVD_03", 0.8, 0.45, 1.8, lab=HC, cap="Chi tiết hư cấu quanh vai bạn")]),
    (15, [S("LVD_05", 0.5, 0.45, 2.0, lab=ST, cap="Tả quân Lê Văn Duyệt"), S("LVD_04", 0.15, 0.5, 2.2, lab=ST)]),
    (16, [S("LVD_04", 0.5, 0.5, 2.2, lab=ST, cap="Hai lần làm Tổng trấn Gia Định")]),
    (17, [S("LVD_04", 0.45, 0.6, 2.6, lab=ST)]),
    (18, [S("LVD_04", 0.83, 0.5, 2.2, lab=ST, cap="Kênh Vĩnh Tế")]),
    (19, [S("LVD_05", cap="Đức Thượng Công")]),
    (20, [S("LVD_06")]),
    (21, [S("LVD_06", 0.18, 0.5, 1.9, lab=ST), S("LVD_06", 0.78, 0.45, 1.9, lab=ST)]),
    (22, [S("LVD_06", 0.5, 0.35, 1.7, lab=TT, cap="Người đời sau kể")]),
    (23, [S(CM, 0.75, 0.45, 1.8, cap="Vua Minh Mạng")]),
    (24, [S("LVD_07", lab=ST, cap="Năm 1832 · Lê Văn Duyệt qua đời")]),
    (25, [S("LVD_06", 0.2, 0.55, 1.6, lab=ST, cap="Nam Kỳ chia thành sáu tỉnh")]),
    (26, [S("LVD_07", 0.42, 0.4, 1.9, lab=ST, cap="Bố chánh Bạch Xuân Nguyên")]),
    (27, [S("LVD_07", 0.15, 0.5, 2.0, cap="Lê Văn Khôi · con nuôi")]),
    (28, [S("LVD_08", lab=ST, cap="Năm 1833 · thành Phiên An"), S("LVD_08", 0.5, 0.28, 1.8, lab=ST)]),
    (29, [S("LVD_08", 0.5, 0.7, 1.7)]),
    (30, [S("LVD_09", lab=ST, cap="Cầu viện quân Xiêm")]),
    (31, [S("LVD_09", 0.85, 0.45, 1.9, cap="Phản nghịch rước giặc ngoài")]),
    (32, [S("LVD_08", 0.85, 0.3, 1.7, lab=ST, cap="Năm 1834 · Lê Văn Khôi chết bệnh")]),
    (33, [S("LVD_10", 0.2, 0.55, 1.8, lab=ST, cap="Năm 1835 · thành bị phá")]),
    (34, [S("LVD_10", 0.68, 0.55, 1.7, lab=ST, cap="Mả Ngụy")]),
    (35, [S("LVD_10", 0.5, 0.5, 1.1, mode="out")]),
    (36, [S("LVD_01", 0.62, 0.35, 1.6)]),
    (37, [S("LVD_11", lab=ST)]),
    (38, [G("ban_an")]),
    (41, [S("LVD_11", 0.75, 0.45, 1.8, lab=ST, cap="Vua Minh Mạng phán")]),
    (42, [S("LVD_11", 0.55, 0.85, 2.0, lab=ST)]),
    (43, [S("LVD_13", lab=ST, cap="San bằng mộ · xiềng xích · bia sỉ nhục")]),
    (44, [S("LVD_12", 0.6, 0.8, 2.0, cap="Chữ “yêm” = hoạn quan")]),
    (46, [S("LVD_12", 0.2, 0.55, 1.8, lab=ST)]),
    (47, [S("LVD_06", 0.78, 0.45, 2.0)]),
    (48, [S("LVD_12", 0.55, 0.4, 1.8)]),
    (49, [S("LVD_13", 0.35, 0.35, 1.9, lab=HC)]),
    (50, [S("LVD_13", 0.75, 0.78, 1.9)]),
    (51, [S("LVD_13", 0.15, 0.42, 1.9, lab=HC)]),
    (53, [S("LVD_13", 0.2, 0.45, 1.6, cap="Xiềng để khóa người còn sống")]),
    (54, [S("LVD_01", 0.5, 0.5, 1.15, mode="in")]),
    (56, [S("LVD_14", lab=HC)]),
    (57, [S("LVD_14", 0.33, 0.68, 2.0, lab=HC, cap="Ba nén nhang dưới chân bia tội")]),
    (58, [S("LVD_14", 0.15, 0.5, 2.0)]),
    (59, [S("LVD_14", 0.3, 0.6, 2.4)]),
    (60, [S("LVD_14", 0.85, 0.45, 2.2, lab=HC)]),
    (61, [S("LVD_14", 0.5, 0.5, 1.1, mode="out", lab=HC, cap="Bí mật suốt sáu năm canh mộ")]),
    (62, [S("LVD_13", 0.12, 0.4, 2.0)]),
    (63, [S("LVD_15", 0.75, 0.8, 1.8)]),
    (64, [S("LVD_16", 0.65, 0.82, 2.0)]),
    (65, [G("dong_thoi_gian")]),
    (66, [S("LVD_15", 0.25, 0.55, 1.8, lab=ST, cap="Năm 1841 · vua Thiệu Trị tháo xiềng")]),
    (67, [S("LVD_15", 0.18, 0.7, 1.9, lab=ST, cap="Vua Tự Đức phục hồi quan tước")]),
    (68, [S("LVD_15", 0.75, 0.45, 1.8, lab=ST, cap="Lăng Ông Bà Chiểu · Sài Gòn")]),
    (69, [S("LVD_15", 0.75, 0.7, 1.9)]),
    (70, [S("LVD_16", lab=HC)]),
    (71, [S("LVD_16", 0.3, 0.6, 1.9, lab=HC)]),
    (72, [S("LVD_16", 0.55, 0.65, 1.9), S("LVD_16", 0.7, 0.3, 1.6)]),
    (73, [G("binh_luan")]),
    (74, [G("binh_luan", mode="out"), G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    a = max(0.0, s[0]["start"] - 0.15)
    b = min(s[11]["end"] + 0.5, s[12]["start"] - 0.1)
    return {
        1: dict(a=round(a, 2), b=round(b, 2), head="XIỀNG MỘ\nMỘT VỊ THÁNH?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="SẼ RA SAO NẾU BẠN\nPHẢI XIỀNG MỘ LÊ VĂN DUYỆT?", cta=False,
                vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {"LVD_01": (0.3, 0.42), "LVD_02": (0.4, 0.68), "LVD_03": (0.25, 0.8), "LVD_04": (0.15, 0.83),
         "LVD_05": (0.42, 0.55), "LVD_06": (0.18, 0.78), "LVD_07": (0.15, 0.45), "LVD_08": (0.45, 0.55),
         "LVD_09": (0.2, 0.5), "LVD_10": (0.2, 0.7), "LVD_11": (0.65, 0.78), "LVD_12": (0.2, 0.55),
         "LVD_13": (0.3, 0.4), "LVD_14": (0.3, 0.85), "LVD_15": (0.25, 0.75), "LVD_16": (0.28, 0.4),
         CD: (0.08, 0.12), CM: (0.7, 0.78)}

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

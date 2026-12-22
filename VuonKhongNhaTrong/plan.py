"""Ke hoach dung: Se ra sao neu nam 1285 ban tu dot nha minh? Vuon khong nha trong (khuon ngoi thu hai)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "VuonKhongNhaTrong"
FPS = 30
HOOK = ("SẼ RA SAO NẾU NĂM 1285 GIẶC CHIẾM THĂNG LONG", "VÀ ĐÓ LÀ ĐIỀU BẠN MONG MUỐN?")
KEYS = ["Thăng Long", "kinh đô", "kinh thành", "quân Nguyên", "kỵ binh Nguyên", "kỵ binh", "Đại Việt", "nhà Trần", "triều Trần",
        "quân Trần", "Diên Hồng", "Trần Quốc Tuấn", "Hịch tướng sĩ", "vườn không nhà trống", "kế thanh dã", "thanh dã",
        "Thoát Hoan", "Hàm Tử", "Chương Dương", "Tây Kết", "năm 1285", "1285", "bỏ kinh đô", "giữ nước", "ngược đời",
        "một hạt gạo", "một mái nhà", "tử thủ", "cắt lương", "chết đói", "thóc thừa", "phải phá, phải đốt", "phải đốt",
        "không nhà nào được ngoại lệ", "chum gạo", "giếng", "cây cau nghiêng", "hư cấu", "chủ trương thật", "hàng xóm",
        "kho thóc", "đào hầm", "nền bếp", "cái bẫy", "trị tội", "trái lệnh", "tính mạng", "im lặng", "bí mật", "báo lên",
        "đói", "bệnh tật", "phản công", "rút chạy", "bỏ đói", "nền đất đen", "đào tung", "là thật", "quyết sách anh hùng",
        "quá tàn nhẫn", "tàn nhẫn", "Sử chép", "Bạn chọn phe nào?"]

NEN = "nen_toi"
NEN_DB = -27
PAUSE_PARA = 0.9
SFX = [(15, -0.2, "whoosh", -18), (47, 0.0, "impact", -16), (52, -0.2, "whoosh", -18), (61, -0.2, "chuong", -19)]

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


def g_nghich_ly(W, H, load):
    im = dark_bg(load, "VK_02", 0.3, 5); d = ImageDraw.Draw(im)
    ct(d, W / 2, 220, "NGHỊCH LÝ NĂM 1285", F(48, "Bold"), CREAM, 4)
    ct(d, W / 2, 400, "“Muốn giữ nước,", F(92), WHITE, 7)
    ct(d, W / 2, 530, "trước hết phải BỎ KINH ĐÔ”", F(92), GOLD, 7)
    d.line([(W / 2 - 260, 640), (W / 2 + 260, 640)], fill=GOLD, width=5)
    ct(d, W / 2, 720, "Vườn không nhà trống · kế thanh dã", F(46, "Bold"), WHITE, 4)
    return im


def g_doi_chieu(W, H, load):
    im = dark_bg(load, "VK_08", 0.3); d = ImageDraw.Draw(im)
    ct(d, W / 2, 140, "ĐÂU LÀ SỬ, ĐÂU LÀ HƯ CẤU?", F(72), GOLD, 6)
    for x, t1, lines, col in ((510, "SỬ THẬT", ["Tản dân khỏi kinh thành", "Cất giấu lương thực", "Bỏ trống Thăng Long", "Chủ trương của triều Trần"], BLUE),
                              (1410, "HƯ CẤU · VAI CỦA BẠN", ["Người dân là “bạn”", "Chum gạo dưới giếng", "Cây cau nghiêng", "Nhà hàng xóm giấu thóc"], (190, 120, 30))):
        d.rounded_rectangle([x - 400, 260, x + 400, 790], 26, fill=(20, 14, 10, 225), outline=col, width=8)
        d.rectangle([x - 392, 268, x + 392, 360], fill=col)
        ct(d, x, 314, t1, F(48 if len(t1) < 12 else 42), WHITE, 0)
        for i, ln in enumerate(lines):
            ct(d, x, 445 + i * 95, ln, F(44, "Bold"), GOLD if i == 2 else WHITE, 4)
    return im


def g_dong_thoi_gian(W, H, load):
    im = dark_bg(load, "VK_14", 0.26); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "NĂM 1285: CHIẾM THÀNH MÀ KHÔNG GIỮ NỔI", F(62), GOLD, 6)
    y = 500; d.line([(200, y), (1720, y)], fill=CREAM, width=8)
    pts = [("Bỏ trống", "Thăng Long", "tản dân, giấu lương"), ("Quân Nguyên", "vào thành", "đói, mệt, bệnh"),
           ("Tháng 4–6 âm lịch", "Hàm Tử · Chương Dương", "Tây Kết"), ("Kết cục", "Thoát Hoan", "rút chạy")]
    for i, (a, b, c) in enumerate(pts):
        x = 330 + i * 420
        d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=GOLD if i != 1 else RED, outline=(0, 0, 0), width=4)
        ct(d, x, y - 95, a, F(44 if len(a) < 12 else 36, "Bold"), WHITE, 4)
        ct(d, x, y + 95, b, F(44 if len(b) < 14 else 32), GOLD if i != 1 else (255, 120, 110), 5)
        ct(d, x, y + 165, c, F(36, "Bold"), WHITE, 4)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "VK_16", 0.32); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 120, W / 2 + 150, 190], 12, fill=RED)
    ct(d, W / 2, 155, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 275, "BẮT DÂN TỰ ĐỐT NHÀ ĐỂ GIỮ NƯỚC LÀ…", F(58), WHITE, 6)
    for x, t, c in ((500, "QUYẾT SÁCH ANH HÙNG", BLUE), (1420, "CÁI GIÁ QUÁ TÀN NHẪN", (180, 100, 20))):
        d.rounded_rectangle([x - 400, 360, x + 400, 500], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 430, t, F(52), WHITE, 0)
    ct(d, W / 2, 430, "hay", F(48, "Bold"), GOLD, 4)
    ct(d, W / 2, 640, "NẾU LÀ BẠN ĐÊM ẤY?", F(62), WHITE, 6)
    for x, t, c in ((640, "BÁO LÊN", RED), (1280, "IM LẶNG", GREY)):
        d.rounded_rectangle([x - 260, 720, x + 260, 850], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 785, t, F(58), WHITE, 0)
    ct(d, W / 2, 785, "hay", F(48, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "VK_16", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Đại Việt sử ký toàn thư (kỷ nhà Trần, năm 1285)",
                           "Hội nghị Diên Hồng · Hịch tướng sĩ của Trần Quốc Tuấn",
                           "Vai \"bạn\", chum gạo và nhà hàng xóm là chi tiết hư cấu"]):
        d.text((110, 220 + i * 60), "• " + s, font=F(34, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 520, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 590, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 690, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 790, "Bạn chọn phe nào?", F(44, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(nghich_ly=g_nghich_ly, doi_chieu=g_doi_chieu, dong_thoi_gian=g_dong_thoi_gian, binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST = "HC", "ST"
TOAN = "Đại Việt sử ký toàn thư"

PLAN = [
    (0, [S("VK_01", 0.3), S("VK_01", 0.22, 0.4, 1.8), S("VK_01", 0.6, 0.6, 1.6)]),
    (1, [S("VK_02", 0.3, 0.25, 1.8, lab=HC)]),
    (2, [S("VK_02", 0.4, lab=HC)]),
    (3, [S("VK_03", 0.18, 0.6, 1.8, lab=HC), S("VK_03", 0.45, 0.5, 1.8), S("VK_03", 0.65, 0.62, 1.9)]),
    (4, [S("VK_02", 0.62, 0.62, 1.8, lab=HC, cap="Lệnh truyền về tận làng")]),
    (5, [S("VK_02", 0.85, 0.62, 1.8)]),
    (6, [S("CHAR_BAN", 0.86, 0.3, 1.9, lab=HC), S("VK_01", 0.12, 0.25, 2.0)]),
    (7, [S("VK_02", 0.2, 0.6, 1.9, lab=HC)]),
    (8, [G("nghich_ly")]),
    (9, [S("VK_05", lab=ST, cap="Năm 1285 · quân Nguyên sang lần thứ hai"), S("VK_05", 0.65, 0.55, 1.8, lab=ST)]),
    (10, [S("VK_04", 0.3, lab=ST, src=TOAN, cap="Hội nghị Diên Hồng"), S("VK_04", 0.22, 0.65, 1.8, lab=ST)]),
    (11, [S("VK_04", 0.6, 0.45, 1.8, lab=ST, cap="Trần Quốc Tuấn · tổng chỉ huy"), S("CHAR_TRAN_HUNG_DAO", 0.3, 0.45, 1.5, lab=ST, cap="Hịch tướng sĩ")]),
    (12, [S("VK_06", 0.25, 0.3, 1.8)]),
    (13, [S("VK_05", 0.7, 0.6, 2.0, cap="Mạnh · đông · quen đánh nhanh")]),
    (14, [S("VK_05", 0.15, 0.75, 1.9), S("VK_06", 0.25, 0.35, 1.5, cap="Tử thủ = bị vây, cắt lương")]),
    (15, [S("VK_06", 0.3, lab=ST, cap="Vườn không nhà trống · kế thanh dã")]),
    (16, [S("VK_06", 0.25, 0.7, 1.8, lab=ST, src=TOAN), S("VK_06", 0.7, 0.45, 1.7, lab=ST)]),
    (17, [S("VK_06", 0.85, 0.75, 1.9, lab=ST)]),
    (18, [S("VK_07", 0.35, lab=ST)]),
    (19, [S("VK_07", 0.3, 0.65, 1.8, lab=ST, cap="Thóc thừa nộp cho quân"), S("VK_07", 0.85, 0.3, 1.9, lab=ST, cap="Thứ giặc dùng được: phá, đốt")]),
    (20, [S("VK_07", 0.8, 0.7, 1.9)]),
    (21, [S("VK_14", 0.75, 0.5, 1.6, lab=ST), S("VK_06", 0.3, 0.35, 1.3, mode="out")]),
    (22, [S("VK_06", 0.25, 0.7, 2.0, lab=HC)]),
    (23, [S("CHAR_BAN", 0.55, 0.3, 1.8, lab=HC, cap="Đường xa · con nhỏ · mẹ già")]),
    (24, [S("VK_08", 0.4, lab=HC), S("VK_08", 0.3, 0.55, 1.8), S("VK_08", 0.75, 0.25, 1.9)]),
    (25, [S("VK_08", 0.62, 0.65, 1.9, lab=HC, cap="Chi tiết hư cấu quanh vai bạn")]),
    (26, [G("doi_chieu")]),
    (27, [S("VK_09", 0.3, lab=HC), S("VK_09", 0.15, 0.4, 2.0)]),
    (28, [S("VK_09", 0.45, 0.45, 1.6, lab=HC)]),
    (29, [S("VK_09", 0.75, 0.72, 1.8, lab=HC, cap="Lén đào hầm, chôn cả kho thóc"), S("VK_09", 0.62, 0.7, 2.0)]),
    (30, [S("VK_09", 0.15, 0.35, 2.2)]),
    (31, [S("VK_13", 0.6, 0.6, 1.6, cap="Thêm lương ăn cả tháng cho giặc")]),
    (32, [S("VK_09", 0.6, 0.6, 1.4, lab=HC)]),
    (33, [S("VK_11", 0.3, lab=HC), S("VK_11", 0.2, 0.5, 1.9)]),
    (34, [S("VK_10", 0.3, lab=HC), S("VK_10", 0.25, 0.75, 1.9)]),
    (35, [S("VK_10", 0.6, 0.5, 1.9), S("VK_14", 0.8, 0.5, 1.7)]),
    (36, [S("VK_11", 0.5, 0.5, 1.8, lab=HC)]),
    (37, [S("VK_11", 0.72, 0.6, 1.8)]),
    (38, [S("VK_11", 0.5, 0.5, 1.2, mode="out")]),
    (39, [S("VK_12", 0.5)]),
    (40, [S("VK_02", 0.3, 0.3, 1.6, cap="Bao năm tích cóp mất trong một buổi")]),
    (41, [S("VK_10", 0.85, 0.6, 1.8)]),
    (42, [S("VK_12", 0.18, 0.7, 1.8), S("VK_12", 0.4, 0.55, 1.6)]),
    (43, [S("VK_12", 0.7, 0.35, 1.8), S("VK_12", 0.62, 0.7, 1.9)]),
    (44, [S("VK_03", 0.85, 0.3, 1.6)]),
    (45, [S("VK_06", 0.3, 0.7, 1.4, cap="Dân thường trả giá trước")]),
    (46, [S("VK_13", 0.4, lab=ST)]),
    (47, [S("VK_13", 0.35, 0.65, 1.8, lab=ST, cap="Thoát Hoan chiếm kinh đô")]),
    (48, [S("VK_13", 0.72, 0.35, 1.8, lab=ST, cap="Không vua · không dân · không kho lương")]),
    (49, [S("VK_13", 0.12, 0.35, 1.9)]),
    (50, [S("VK_14", 0.25, lab=ST), S("VK_14", 0.2, 0.65, 1.9, lab=ST, cap="Đói · mệt · bệnh tật")]),
    (51, [S("VK_14", 0.75, 0.5, 1.6, lab=ST), S("VK_14", 0.85, 0.42, 2.0)]),
    (52, [G("dong_thoi_gian")]),
    (53, [S("VK_14", 0.6, 0.45, 1.3, lab=ST, cap="Thoát Hoan rút chạy về nước")]),
    (54, [S("VK_13", 0.5, 0.5, 1.2, mode="out")]),
    (55, [S("VK_15", 0.4, lab=HC)]),
    (56, [S("VK_15", 0.2, 0.3, 1.8, lab=HC), S("VK_15", 0.55, 0.6, 1.8)]),
    (57, [S("VK_15", 0.32, 0.6, 1.9, lab=HC)]),
    (58, [S("VK_15", 0.8, 0.8, 1.9, lab=HC)]),
    (59, [S("VK_15", 0.78, 0.72, 1.6)]),
    (60, [S("VK_11", 0.5, 0.45, 2.0)]),
    (61, [S("VK_16", 0.45, lab=HC)]),
    (62, [S("VK_16", 0.85, 0.35, 1.9)]),
    (63, [S("VK_16", 0.18, 0.8, 1.8), S("VK_16", 0.8, 0.82, 1.8)]),
    (64, [S("VK_16", 0.45, 0.55, 1.6), G("binh_luan")]),
    (65, [G("binh_luan", mode="out"), G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    a = max(0.0, s[0]["start"] - 0.15)
    b = min(s[8]["end"] + 0.45, s[9]["start"] - 0.1)
    return {
        1: dict(a=round(a, 2), b=round(b, 2), head="TỰ ĐỐT NHÀ MÌNH\nĐỂ GIỮ NƯỚC?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="SẼ RA SAO NẾU BẠN\nPHẢI TỰ ĐỐT NHÀ MÌNH?", cta=False, vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {"VK_01": (0.2, 0.3), "VK_02": (0.2, 0.65), "VK_03": (0.18, 0.65), "VK_04": (0.25, 0.65), "VK_05": (0.15, 0.7),
         "VK_06": (0.25, 0.75), "VK_07": (0.3, 0.6), "VK_08": (0.3, 0.65), "VK_09": (0.15, 0.75), "VK_10": (0.25, 0.6),
         "VK_11": (0.4, 0.6), "VK_12": (0.2, 0.65), "VK_13": (0.35, 0.6), "VK_14": (0.25, 0.8), "VK_15": (0.3, 0.6),
         "VK_16": (0.45, 0.85), "CHAR_BAN": (0.5, 0.88), "CHAR_HANG_XOM": (0.12, 0.5), "CHAR_TRAN_HUNG_DAO": (0.2, 0.45)}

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

"""Ke hoach dung: Tong Giang chieu an - cuu huynh de hay ban huynh de? (khuon ngoi thu hai, vai "ban" = dau linh nho, HC).
Ghi chu: TGA_05, TGA_08, TGA_16 cua Muse bi dinh nua tren la the nhan vat, nen dung ban cat lai trong thu muc lam viec:
TGA_05a/05b, TGA_08a/08b, TGA_16a/16b (chi cat phan canh phia duoi, phong len 1920x1080)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "ThuyHu_TongGiang_ChieuAn"
FPS = 30
HOOK = ("TỐNG GIANG CỨU HUYNH ĐỆ…", "HAY BÁN HUYNH ĐỆ?")
KEYS = ["Tống Giang", "Yến Thanh", "Lương Sơn", "Thế thiên hành đạo", "Thay trời hành đạo", "Tụ Nghĩa", "Trung Nghĩa",
        "chữ Trung", "trung với vua", "Lý Quỳ", "Trùng Dương", "Võ Tòng", "Liêu", "Điền Hổ", "Vương Khánh", "Phương Lạp",
        "Giang Nam", "Trương Thuận", "Hàng Châu", "Lỗ Trí Thâm", "Tiền Đường", "Lư Tuấn Nghĩa", "Lý Tuấn", "Cao Cầu",
        "Dương Tiễn", "Ngô Dụng", "Hoa Vinh", "Trương Thúc Dạ", "Sơn Đông", "chiêu an", "giặc cỏ", "phản bội",
        "Ở lại là chết", "lều đã trống", "một trăm linh tám", "hai mươi bảy", "ba mươi sáu người", "hơn một nửa",
        "rượu độc", "thủy ngân", "đầu hàng", "hư cấu", "tiểu thuyết", "Sử thật", "Sử nhà Tống", "đại ca",
        "chết", "sống", "huynh đệ", "chức quan", "một nghìn một trăm hai mươi mốt", "Hồ Sơ Lịch Sử"]

NEN = "nen_toi"
NEN_DB = -27
PAUSE_PARA = 0.9
PAUSE = {}
SFX = [(29, -0.1, "impact", -17), (34, 0.3, "kim_loai", -19), (51, -0.2, "whoosh", -18),
       (65, 0.0, "chuong", -19), (77, -0.2, "whoosh", -18)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, BLUE, GREEN, PURPLE = (255, 210, 58), (200, 50, 43), (40, 110, 190), (40, 140, 80), (150, 70, 170)
CREAM, OCHRE = (246, 231, 176), (212, 169, 58)


def tag(d, x, y, t, col, fs=36):
    w = d.textlength(t, font=F(fs, "Bold")) + 60
    d.rounded_rectangle([x - w / 2, y - 35, x + w / 2, y + 35], 12, fill=col)
    ct(d, x, y, t, F(fs, "Bold"), (255, 255, 255), 0)


def g_co(W, H, load):
    im = dark_bg(load, "TGA_04", 0.3); d = ImageDraw.Draw(im)
    tag(d, W / 2, 130, "TIỂU THUYẾT · THỦY HỬ", PURPLE)
    # la co vang
    d.polygon([(560, 230), (1360, 230), (1360, 740), (960, 830), (560, 740)], fill=(214, 160, 40, 240), outline=(90, 50, 10), width=8)
    d.rectangle([540, 210, 1380, 240], fill=(90, 50, 10))
    ct(d, W / 2, 400, "THẾ THIÊN", F(120), (120, 20, 15), 0)
    ct(d, W / 2, 560, "HÀNH ĐẠO", F(120), (120, 20, 15), 0)
    ct(d, W / 2, 700, "Thay trời hành đạo", F(48, "Bold"), (60, 30, 10), 0)
    ct(d, W / 2, 920, "108 đầu lĩnh · thề sống chết có nhau", F(50, "Bold"), CREAM, 4)
    return im


def g_bien(W, H, load):
    im = dark_bg(load, "TGA_04", 0.28); d = ImageDraw.Draw(im)
    tag(d, W / 2, 130, "TIỂU THUYẾT · THỦY HỬ", PURPLE)
    ct(d, W / 2, 250, "TẤM BIỂN ĐỔI TÊN", F(70), GOLD, 6)
    for x, a, b, col in ((520, "TỤ NGHĨA", "tụ lại vì nghĩa", (120, 70, 30)), (1400, "TRUNG NGHĨA", "trung với vua", (130, 25, 20))):
        d.rounded_rectangle([x - 330, 400, x + 330, 620], 18, fill=col + (240,), outline=OCHRE, width=10)
        ct(d, x, 510, a, F(92), GOLD, 4)
        ct(d, x, 690, b, F(48, "Bold"), CREAM, 4)
    ct(d, W / 2, 510, "→", F(120), (255, 255, 255), 5)
    ct(d, W / 2, 830, "Chỉ thêm một chữ TRUNG", F(64), (255, 255, 255), 5)
    return im


def g_chieu_an(W, H, load):
    im = dark_bg(load, "TGA_06", 0.26); d = ImageDraw.Draw(im)
    tag(d, W / 2, 150, "VÕ TÒNG · TIỆC TRÙNG DƯƠNG", PURPLE)
    ct(d, 260, 330, "“", F(240), GOLD, 0)
    ct(d, W / 2, 420, "HÔM NAY CŨNG CHIÊU AN,", F(84), (255, 255, 255), 6)
    ct(d, W / 2, 560, "NGÀY MAI CŨNG CHIÊU AN,", F(84), (255, 255, 255), 6)
    ct(d, W / 2, 720, "làm lạnh lòng anh em!", F(76), GOLD, 6)
    ct(d, W / 2, 840, "Tiểu thuyết Thủy Hử", F(40, "Bold"), CREAM, 3)
    return im


def _dem(W, H, load, final):
    im = dark_bg(load, "TGA_09" if not final else "TGA_13", 0.26); d = ImageDraw.Draw(im)
    tag(d, W / 2, 120, "TIỂU THUYẾT · BẢN 120 HỒI", PURPLE)
    ct(d, W / 2, 230, "SỐ ĐẦU LĨNH LƯƠNG SƠN", F(66), GOLD, 6)
    cols = [("ĐÁNH LIÊU", "108"), ("ĐIỀN HỔ", "108"), ("VƯƠNG KHÁNH", "108"), ("PHƯƠNG LẠP", "27" if final else "?")]
    for j, (a, n) in enumerate(cols):
        x = 300 + j * 440; last = j == 3
        c = RED if (last and final) else ((90, 90, 90) if last else GREEN)
        d.rounded_rectangle([x - 190, 330, x + 190, 690], 24, fill=(20, 14, 10, 225), outline=c, width=8)
        ct(d, x, 390, a, F(38, "Bold"), CREAM, 3)
        ct(d, x, 540, n, F(150), (255, 90, 70) if (last and final) else (255, 255, 255), 6)
        ct(d, x, 650, "về kinh" if (last and final) else ("không ai tử trận" if not last else "…"), F(30, "Bold"), CREAM, 3)
        if j < 3: ct(d, x + 220, 510, "›", F(90), OCHRE, 0)
    ct(d, W / 2, 800, "Từ 108 chỉ còn 27 người" if final else "Ba chiến dịch, không một ai tử trận",
       F(60), GOLD if final else (255, 255, 255), 5)
    return im


def g_dem_a(W, H, load): return _dem(W, H, load, False)
def g_dem_b(W, H, load): return _dem(W, H, load, True)


def g_cau_noi(W, H, load):
    im = dark_bg(load, "TGA_15", 0.27); d = ImageDraw.Draw(im)
    tag(d, W / 2, 170, "HƯ CẤU · VAI CỦA BẠN", (190, 120, 30))
    ct(d, W / 2, 400, "Người theo đại ca đến cùng", F(76), (255, 255, 255), 6)
    ct(d, W / 2, 510, "thì CHẾT.", F(100), (255, 90, 70), 6)
    ct(d, W / 2, 680, "Người dám bỏ đi", F(76), (255, 255, 255), 6)
    ct(d, W / 2, 790, "thì SỐNG.", F(100), GOLD, 6)
    return im


def g_su_that(W, H, load):
    im = dark_bg(load, "TGA_16a", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 130, "TIỂU THUYẾT · SỬ THẬT", F(64), GOLD, 6)
    for x, t, col, rows in ((520, "TIỂU THUYẾT · THỦY HỬ", PURPLE, ["108 đầu lĩnh", "Trung Nghĩa đường", "Chết vì rượu độc"]),
                            (1400, "SỬ THẬT", BLUE, ["36 người · Sơn Đông", "Năm 1121 bị phục kích", "Trương Thúc Dạ · đầu hàng"])):
        d.rounded_rectangle([x - 400, 230, x + 400, 740], 26, fill=(20, 14, 10, 225), outline=col, width=8)
        d.rectangle([x - 392, 238, x + 392, 320], fill=col)
        ct(d, x, 279, t, F(40, "Bold"), (255, 255, 255), 0)
        for j, s in enumerate(rows):
            ct(d, x, 420 + j * 115, s, F(50, "Bold"), CREAM if j < 2 else GOLD, 4)
    ct(d, W / 2, 830, "Rượu độc bi tráng không có trong sử", F(52, "Bold"), (255, 255, 255), 4)
    return im


def g_chon_phe(W, H, load):
    im = dark_bg(load, "TGA_02", 0.3); d = ImageDraw.Draw(im)
    tag(d, W / 2, 110, "CÂU HỎI CHO BẠN", RED)
    ct(d, W / 2, 220, "TỐNG GIANG NHẬN CHIÊU AN LÀ…", F(70), (255, 255, 255), 6)
    for x, t, c in ((560, "CỨU HUYNH ĐỆ", GREEN), (1360, "BÁN HUYNH ĐỆ", RED)):
        d.rounded_rectangle([x - 330, 300, x + 330, 450], 28, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 375, t, F(64), (255, 255, 255), 0)
    ct(d, W / 2, 375, "hay", F(46, "Bold"), GOLD, 4)
    ct(d, W / 2, 590, "ĐÊM ẤY, NẾU LÀ BẠN…", F(70), (255, 255, 255), 6)
    for x, t, c in ((560, "Ở LẠI", BLUE), (1360, "ĐI THEO YẾN THANH", (190, 120, 30))):
        d.rounded_rectangle([x - 330, 670, x + 330, 820], 28, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 745, t, F(56 if len(t) > 8 else 64), (255, 255, 255), 0)
    ct(d, W / 2, 745, "hay", F(46, "Bold"), GOLD, 4)
    ct(d, W / 2, 890, "Viết lựa chọn của bạn xuống phần bình luận", F(44, "Bold"), CREAM, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "TGA_15", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Tiểu thuyết Thủy Hử (bản 120 hồi)",
                           "Sử nhà Tống: Tống Giang và toán 36 người, năm 1121",
                           "Vai \"bạn\" là hư cấu – một đầu lĩnh nhỏ Lương Sơn"]):
        d.text((110, 220 + i * 56), "• " + s, font=F(32, "Bold"), fill=CREAM)
    d.rounded_rectangle([1160, 560, 1800, 840], 20, outline=OCHRE, width=6, fill=(30, 22, 16, 230))
    ct(d, 1480, 620, "HỒ SƠ TIẾP THEO", F(30, "Bold"), OCHRE, 0)
    ct(d, 1480, 720, "LẦN SAU", F(64), (255, 255, 255), 0)
    ct(d, 1480, 795, "ta mở tiếp…", F(44, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(52), fill=CREAM)
    return im


GFX = dict(co=g_co, bien=g_bien, chieu_an=g_chieu_an, dem_a=g_dem_a, dem_b=g_dem_b, cau_noi=g_cau_noi,
           su_that=g_su_that, chon_phe=g_chon_phe, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, TH, ST = "HC", "TH", "ST"

PLAN = [
    (0, [S("TGA_01"), S("TGA_01", 0.32, 0.4, 1.7)]),
    (1, [S("TGA_02", 0.5, 0.5, 1.1, lab=HC), S("TGA_02", 0.2, 0.52, 1.9, cap="Yến Thanh")]),
    (3, [S("CHAR_YEN_THANH", 0.72, 0.2, 1.9)]),
    (4, [S("TGA_02", 0.43, 0.45, 2.0), S("TGA_02", 0.2, 0.45, 2.1)]),
    (8, [S("TGA_03", 0.5, 0.5, 1.1, lab=HC), S("CHAR_BAN", 0.36, 0.2, 2.0, cap="Bạn – một đầu lĩnh nhỏ")]),
    (10, [S("TGA_01", 0.76, 0.6, 1.7)]),
    (11, [S("TGA_03", 0.17, 0.55, 1.9)]),
    (12, [S("TGA_03", 0.62, 0.5, 1.5)]),
    (13, [S("TGA_03", 0.5, 0.5, 1.15, mode="out")]),
    (14, [S("TGA_04", 0.65, 0.25, 1.6, lab=TH)]),
    (15, [G("co")]),
    (17, [S("TGA_04", 0.8, 0.62, 1.6, cap="108 đầu lĩnh")]),
    (18, [S("TGA_04", 0.5, 0.5, 1.15, cap="Sảnh Tụ Nghĩa")]),
    (19, [S("TGA_04", 0.15, 0.4, 1.9), S("TGA_04", 0.4, 0.5, 1.9)]),
    (20, [G("bien")]),
    (22, [S("TGA_04", 0.55, 0.68, 1.9, lab=HC)]),
    (23, [S("TGA_05b", 0.5, 0.5, 1.1, lab=TH, cap="Chiếu chiêu an")]),
    (24, [S("TGA_05a", 0.48, 0.4, 1.6)]),
    (25, [S("TGA_05a", 0.6, 0.45, 1.3)]),
    (26, [S("TGA_05a", 0.25, 0.6, 1.6)]),
    (27, [S("TGA_05b", 0.6, 0.45, 1.7, lab=HC)]),
    (29, [S("CHAR_TONG_GIANG", 0.55, 0.2, 2.0, mode="in")]),
    (31, [S("TGA_06", 0.5, 0.5, 1.1, lab=TH, cap="Tiệc Trùng Dương"), S("TGA_06", 0.33, 0.38, 1.9, cap="Võ Tòng")]),
    (33, [G("chieu_an"), S("TGA_06", 0.6, 0.5, 1.6)]),
    (34, [S("TGA_07", 0.62, 0.45, 1.4, lab=TH)]),
    (36, [S("TGA_07", 0.45, 0.35, 1.8)]),
    (37, [S("TGA_07", 0.5, 0.5, 1.15)]),
    (38, [S("CHAR_TONG_GIANG", 0.5, 0.5, 1.2)]),
    (39, [S("TGA_08b", 0.5, 0.5, 1.1, lab=TH)]),
    (40, [S("TGA_08a", 0.3, 0.55, 1.5, lab=HC)]),
    (42, [S("TGA_08b", 0.65, 0.3, 1.7)]),
    (43, [S("TGA_09", 0.5, 0.5, 1.1, lab=TH)]),
    (44, [S("TGA_09", 0.62, 0.5, 1.5, cap="Liêu · Điền Hổ · Vương Khánh")]),
    (47, [S("TGA_09", 0.3, 0.5, 1.35)]),
    (48, [G("dem_a")]),
    (49, [S("TGA_09", 0.14, 0.45, 1.9, lab=HC)]),
    (51, [S("TGA_10", 0.5, 0.5, 1.1, lab=TH, cap="Phương Lạp · Giang Nam")]),
    (52, [S("TGA_10", 0.4, 0.3, 1.6)]),
    (53, [S("TGA_10", 0.5, 0.75, 1.8, cap="Trương Thuận · Hàng Châu"), S("TGA_10", 0.55, 0.45, 1.5)]),
    (54, [S("TGA_11", 0.86, 0.6, 1.6, cap="Võ Tòng")]),
    (55, [S("TGA_11", 0.2, 0.55, 1.7, cap="Lỗ Trí Thâm · sông Tiền Đường"), S("TGA_11", 0.75, 0.42, 1.4)]),
    (56, [S("TGA_03", 0.65, 0.5, 1.8, lab=HC)]),
    (57, [S("TGA_03", 0.17, 0.55, 2.1)]),
    (58, [S("TGA_02", 0.3, 0.5, 1.4, lab=HC)]),
    (59, [S("TGA_12", 0.15, 0.45, 1.9)]),
    (61, [S("TGA_12", 0.5, 0.5, 1.1, lab=TH)]),
    (62, [S("TGA_12", 0.6, 0.5, 1.9, cap="Yến Thanh")]),
    (63, [S("TGA_12", 0.78, 0.62, 1.9, cap="Lý Tuấn")]),
    (64, [S("TGA_02", 0.3, 0.5, 1.2, lab=HC), S("CHAR_YEN_THANH", 0.5, 0.5, 1.05, lab=TH)]),
    (65, [S("TGA_13", 0.55, 0.55, 1.1, lab=TH), G("dem_b")]),
    (66, [S("TGA_14", 0.5, 0.5, 1.1, lab=TH)]),
    (67, [S("TGA_15", 0.9, 0.45, 2.2)]),
    (68, [S("TGA_14", 0.22, 0.4, 1.7, cap="Cao Cầu · Dương Tiễn")]),
    (69, [S("TGA_14", 0.75, 0.5, 1.6), S("TGA_14", 0.6, 0.6, 1.8)]),
    (70, [S("TGA_14", 0.58, 0.6, 2.1)]),
    (72, [S("TGA_15", 0.37, 0.55, 1.6, cap="Ngô Dụng · Hoa Vinh"), S("TGA_15", 0.6, 0.5, 1.7, lab=HC)]),
    (74, [G("cau_noi")]),
    (76, [S("TGA_15", 0.62, 0.62, 2.0)]),
    (77, [S("TGA_16b", 0.62, 0.4, 1.4, lab=TH)]),
    (79, [S("TGA_16a", 0.4, 0.7, 1.6, lab=ST, src="Sử nhà Tống")]),
    (80, [G("su_that")]),
    (81, [S("TGA_16a", 0.25, 0.35, 1.8, lab=ST, cap="Năm 1121 · Trương Thúc Dạ"), S("TGA_16a", 0.45, 0.85, 1.8, lab=ST)]),
    (82, [S("TGA_16a", 0.5, 0.5, 1.1, lab=ST)]),
    (83, [S("TGA_14", 0.75, 0.62, 2.0, lab=ST, cap="Không có trong sử")]),
    (84, [S("TGA_16b", 0.62, 0.45, 1.7), S("TGA_16b", 0.5, 0.5, 1.1)]),
    (85, [G("chon_phe")]),
    (86, [S("TGA_02", 0.3, 0.5, 1.4), G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    a = max(0.0, s[0]["start"] - 0.15)
    b = min(s[13]["end"] + 0.45, s[14]["start"] - 0.1)
    return {
        1: dict(a=round(a, 2), b=round(b, 2), head="Ở LẠI LÀ CHẾT\nBẠN ĐI HAY Ở?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="CỨU HUYNH ĐỆ\nHAY BÁN HUYNH ĐỆ?", cta=False, vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {"TGA_01": (0.25, 0.4), "TGA_02": (0.22, 0.45), "TGA_03": (0.17, 0.6), "TGA_04": (0.3, 0.6),
         "TGA_05a": (0.3, 0.65), "TGA_05b": (0.45, 0.62), "TGA_06": (0.3, 0.62), "TGA_07": (0.45, 0.7),
         "TGA_08a": (0.28, 0.35), "TGA_08b": (0.35, 0.6), "TGA_09": (0.15, 0.5), "TGA_10": (0.45, 0.55),
         "TGA_11": (0.2, 0.75), "TGA_12": (0.15, 0.65), "TGA_13": (0.5, 0.6), "TGA_14": (0.2, 0.75),
         "TGA_15": (0.3, 0.62), "TGA_16a": (0.25, 0.45), "TGA_16b": (0.15, 0.62),
         "CHAR_BAN": (0.15, 0.4), "CHAR_YEN_THANH": (0.15, 0.75), "CHAR_TONG_GIANG": (0.2, 0.55)}


def _calm_short():
    """Shot ngan duoi 2 giay: khong lia (chi zoom vao rat cham)."""
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    for k, (si, lst) in enumerate(PLAN):
        t0 = 0.0 if k == 0 else s[si]["start"]
        t1 = s[PLAN[k + 1][0]]["start"] if k + 1 < len(PLAN) else T
        if (t1 - t0) / len(lst) < 2.0:
            for sh in lst: sh.setdefault("mode", "in")


_calm_short()

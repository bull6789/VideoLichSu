"""Ke hoach dung: Se ra sao neu tien dong cua ban bi cam tieu? Tien giay Ho Quy Ly (khuon ngoi thu hai)."""
import os as _os, json as _json
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "TienGiay_HoQuyLy"
FPS = 30
HOOK = ("SẼ RA SAO NẾU TIỀN ĐỒNG CẢ ĐỜI BẠN BỊ CẤM TIÊU", "NGƯỜI NGHE LỆNH LẠI MẤT TRẮNG?")
KEYS = ["tiền đồng", "tiền giấy", "Thông bảo hội sao", "Hồ Quý Ly", "Hồ Hán Thương", "nhà Trần", "nhà Hồ", "nhà Minh",
        "quân Minh", "nhà Tống", "nhà Nguyên", "Trung Quốc", "Việt Nam", "cấm tiêu", "mất trắng", "cáo thị", "trị tội",
        "một quan", "hai tiền", "một quan hai tiền", "rau rong", "sóng nước", "mây", "rùa", "lân", "phượng", "rồng",
        "tháng tư", "quyền thần", "tiền giả", "tội chết", "tịch thu", "tiền giấy đầu tiên", "ai nhận nó?", "kim loại",
        "lời hứa", "hũ sành", "gầm giường", "hư cấu", "lòng tin", "thu về kho", "đường lui", "suy đoán", "đúc vũ khí",
        "kho tiền đồng", "cải cách", "in quá tay", "mất giá", "giả", "nhòe", "giấy vụn", "phạm luật", "đóng cửa hàng",
        "đáng sợ nhất", "dùng luật để ép", "Bảy năm rồi", "hạn điền", "hạn nô", "chữ Nôm", "đi trước thời đại",
        "quá gấp", "quyền từ chối", "lên ngôi", "sụp đổ", "tờ gốc", "trái lệnh", "nộp hết", "chôn lại một hũ",
        "Sử chép", "Sử còn chép", "chọn phe nào"]

NEN = "nen_toi"
NEN_DB = -27
PAUSE_PARA = 0.9
SFX = [(11, -0.2, "whoosh", -18), (20, 0.0, "tim", -18), (33, -0.2, "whoosh", -18), (56, 0.0, "impact", -16),
       (69, 0.0, "chuong", -19)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, BLUE, GREEN, GREY = (255, 210, 58), (200, 50, 43), (40, 110, 190), (40, 140, 80), (120, 120, 120)
BRONZE = (170, 110, 40)
CREAM = (246, 231, 176)
WHITE = (255, 255, 255)


def g_ty_le(W, H, load):
    im = dark_bg(load, "TG_05", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 120, "THÔNG BẢO HỘI SAO · THÁNG 4 NĂM 1396", F(58), GOLD, 6)
    d.rounded_rectangle([260, 200, 1660, 330], 26, fill=(20, 14, 10, 225), outline=GOLD, width=5)
    ct(d, W / 2, 265, "1 quan tiền đồng  =  1 quan 2 tiền giấy", F(56, "Bold"), WHITE, 4)
    rows = [("10 đồng", "rau rong"), ("30 đồng", "sóng nước"), ("1 tiền", "mây"), ("2 tiền", "rùa"),
            ("3 tiền", "lân"), ("5 tiền", "phượng"), ("1 quan", "rồng")]
    for i, (a, b) in enumerate(rows):
        x = 200 + i * 253
        big = i == 6
        d.rounded_rectangle([x - 110, 420, x + 110, 800], 18, fill=(235, 220, 170, 240) if not big else (250, 225, 140, 250),
                            outline=GOLD if big else (90, 70, 40), width=6 if big else 4)
        ct(d, x, 520, a, F(40), (60, 30, 10), 0)
        d.line([(x - 70, 590), (x + 70, 590)], fill=(120, 90, 50), width=3)
        ct(d, x, 670, b, F(36 if len(b) < 8 else 30, "Bold"), RED if big else (40, 60, 90), 0)
    ct(d, W / 2, 900, "Làm tiền giả: tội chết, tịch thu ruộng đất tài sản", F(44, "Bold"), CREAM, 4)
    return im


def g_doi_chieu(W, H, load):
    im = dark_bg(load, "TG_07", 0.28); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "MAI NÀY AI NHẬN NÓ?", F(78), GOLD, 6)
    for x, t1, lines, col in ((510, "TIỀN ĐỒNG", ["Bản thân là kim loại", "Nấu ra vẫn có giá", "Ướt vẫn là tiền"], BRONZE),
                              (1410, "TIỀN GIẤY", ["Giá trị là lời hứa", "Triều đình đổi ý thì sao?", "Ướt thành giấy vụn"], BLUE)):
        d.rounded_rectangle([x - 400, 270, x + 400, 760], 26, fill=(20, 14, 10, 225), outline=col, width=8)
        d.rectangle([x - 392, 278, x + 392, 380], fill=col)
        ct(d, x, 329, t1, F(56), WHITE, 0)
        for i, ln in enumerate(lines):
            ct(d, x, 480 + i * 100, ln, F(44 if len(ln) < 20 else 38, "Bold"), GOLD if i == 0 else WHITE, 4)
    ct(d, W / 2, 860, "KIM LOẠI  hay  LỜI HỨA?", F(56), WHITE, 5)
    return im


def g_dong_thoi_gian(W, H, load):
    im = dark_bg(load, "TG_14", 0.24); d = ImageDraw.Draw(im)
    ct(d, W / 2, 150, "TỜ TIỀN SỐNG ĐƯỢC BAO LÂU?", F(68), GOLD, 6)
    y = 500; d.line([(200, y), (1720, y)], fill=CREAM, width=8)
    pts = [("1396", "Phát hành", "Thông bảo hội sao"), ("1400", "Hồ Quý Ly", "lên ngôi, lập nhà Hồ"),
           ("1403", "Luật ép tiêu", "tiền giấy"), ("1407", "Quân Minh", "nhà Hồ sụp đổ")]
    for i, (a, b, c) in enumerate(pts):
        x = 330 + i * 420
        col = RED if i == 3 else GOLD
        d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=col, outline=(0, 0, 0), width=4)
        ct(d, x, y - 95, a, F(64), WHITE, 5)
        ct(d, x, y + 95, b, F(46 if len(b) < 12 else 40), col if i != 3 else (255, 120, 110), 5)
        ct(d, x, y + 165, c, F(34, "Bold"), WHITE, 4)
    return im


def g_trich(W, H, load):
    im = dark_bg(load, "TG_12", 0.28, 5); d = ImageDraw.Draw(im)
    ct(d, W / 2, 220, "NĂM 1403 · BẢY NĂM SAU", F(48, "Bold"), CREAM, 4)
    ct(d, W / 2, 380, "“Một đồng tiền phải dùng luật", F(80), WHITE, 7)
    ct(d, W / 2, 500, "để ép người ta nhận,", F(80), WHITE, 7)
    ct(d, W / 2, 640, "là đồng tiền đã THUA trong lòng người”", F(72), GOLD, 7)
    d.line([(W / 2 - 260, 750), (W / 2 + 260, 750)], fill=GOLD, width=5)
    ct(d, W / 2, 830, "trước khi thua ngoài chợ", F(46, "Bold"), WHITE, 4)
    return im


def g_binh_luan(W, H, load):
    im = dark_bg(load, "TG_16", 0.32); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 120, W / 2 + 150, 190], 12, fill=RED)
    ct(d, W / 2, 155, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 275, "TIỀN GIẤY HỒ QUÝ LY LÀ…", F(62), WHITE, 6)
    for x, t, c in ((500, "NHÀ CẢI CÁCH", BLUE), (1420, "LẤY CỦA DÂN BẰNG GIẤY", (180, 100, 20))):
        d.rounded_rectangle([x - 400, 360, x + 400, 500], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 430, t, F(52 if len(t) < 16 else 44), WHITE, 0)
    ct(d, W / 2, 430, "hay", F(48, "Bold"), GOLD, 4)
    ct(d, W / 2, 640, "NẾU LÀ BẠN SÁNG HÔM ẤY?", F(62), WHITE, 6)
    for x, t, c in ((620, "NỘP HẾT", GREY), (1300, "CHÔN LẠI MỘT HŨ", BRONZE)):
        d.rounded_rectangle([x - 290, 720, x + 290, 850], 30, fill=c, outline=(0, 0, 0), width=6)
        ct(d, x, 785, t, F(52 if len(t) < 12 else 44), WHITE, 0)
    ct(d, W / 2 - 10, 785, "hay", F(44, "Bold"), GOLD, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, "TG_16", 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 140), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Đại Việt sử ký toàn thư (kỷ nhà Trần, nhà Hồ: 1396, 1403)",
                           "Tư liệu về cải cách của Hồ Quý Ly",
                           "Vai \"bạn\" và hũ sành là chi tiết hư cấu"]):
        d.text((110, 220 + i * 60), "• " + s, font=F(34, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 520, 1800, 860], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 590, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 690, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 790, "Bạn nộp hết hay chôn lại?", F(40, "Bold"), GOLD, 0)
    d.text((110, 640), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(ty_le=g_ty_le, doi_chieu=g_doi_chieu, dong_thoi_gian=g_dong_thoi_gian, trich=g_trich,
           binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=img, c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST = "HC", "ST"
TOAN = "Đại Việt sử ký toàn thư"
SD = "Suy đoán của người sau"
CB, CH = "CHAR_BAN_TIEU_THUONG", "CHAR_HO_QUY_LY"

PLAN = [
    (0, [S("TG_01"), S("TG_01", 0.4, 0.4, 1.8), S("TG_01", 0.65, 0.7, 1.8)]),
    (1, [S("TG_03", 0.3, 0.5, 1.6, lab=HC), S("TG_03", 0.15, 0.65, 1.9)]),
    (2, [S("TG_02", 0.45, 0.3, 1.8, lab=HC, cap="Cáo thị dán giữa chợ")]),
    (3, [S("TG_02", 0.62, 0.3, 1.9)]),
    (4, [S("TG_02", 0.25, 0.5, 1.8, lab=HC)]),
    (5, [S("TG_02", 0.75, 0.6, 1.7, cap="Cất giấu, tiêu lén: đều bị trị tội")]),
    (6, [S("TG_04", lab=HC), S("TG_04", 0.75, 0.4, 1.8)]),
    (7, [S("TG_04", 0.2, 0.6, 1.8, lab=ST, src=TOAN)]),
    (8, [G("ty_le")]),
    (9, [S("TG_04", 0.55, 0.45, 1.8)]),
    (10, [S("TG_04", 0.3, 0.8, 1.9), S(CB, 0.88, 0.25, 2.2, lab=HC)]),
    (11, [S("TG_05", 0.25, 0.6, 2.0, lab=ST)]),
    (12, [S("TG_05", 0.4, 0.62, 2.0, lab=ST)]),
    (13, [S("TG_05", 0.55, 0.65, 1.8, lab=ST), S("TG_05", 0.85, 0.55, 2.0, cap="Tờ một quan vẽ rồng")]),
    (14, [S(CH, 0.2, 0.4, 1.8, lab=ST, cap="Hồ Quý Ly · quyền thần nhà Trần"), S("TG_06", 0.3, lab=ST, cap="Tháng 4 năm 1396")]),
    (15, [S("TG_06", 0.85, 0.75, 1.8, lab=ST, src=TOAN)]),
    (16, [S("TG_06", 0.85, 0.25, 1.8, lab=ST, cap="Làm tiền giả: tội chết")]),
    (17, [S("TG_06", 0.15, 0.45, 1.7, lab=ST, cap="Tiền giấy đầu tiên của Việt Nam")]),
    (18, [S("TG_07", 0.45, 0.4, 1.8, lab=HC)]),
    (20, [S("TG_07", 0.45, 0.3, 2.2)]),
    (21, [S("TG_07", 0.2, 0.55, 1.8)]),
    (22, [S("TG_07", 0.25, 0.6, 1.6, cap="Nấu ra vẫn là kim loại")]),
    (23, [G("doi_chieu")]),
    (25, [S("TG_07", 0.85, 0.5, 1.8), S("TG_07", 0.5, 0.5, 1.1, mode="out")]),
    (26, [S("TG_08", 0.4, lab=HC)]),
    (27, [S("TG_08", 0.35, 0.65, 1.8, lab=HC)]),
    (28, [S("TG_08", 0.45, 0.75, 2.0, lab=HC, cap="Hũ sành dưới gầm giường")]),
    (29, [S("TG_08", 0.5, 0.5, 1.2, lab=HC, cap="Chi tiết hư cấu quanh vai bạn")]),
    (30, [S("TG_08", 0.8, 0.45, 1.9)]),
    (31, [S("TG_08", 0.75, 0.5, 1.6)]),
    (32, [S("TG_08", 0.3, 0.6, 1.7, lab=HC)]),
    (33, [S("TG_09")]),
    (34, [S("TG_09", 0.65, 0.35, 1.8, lab=ST, src=TOAN, cap="Cấm hẳn tiền đồng, thu về kho")]),
    (35, [S("TG_09", 0.15, 0.65, 1.8)]),
    (37, [S("TG_09", 0.45, 0.6, 1.7)]),
    (38, [S("TG_09", 0.75, 0.75, 1.8, cap="Không đổi ngược ra tiền đồng được")]),
    (39, [S("TG_10", 0.3)]),
    (40, [S("TG_10", 0.25, 0.45, 1.8, cap=SD)]),
    (41, [S("TG_10", 0.65, 0.75, 1.8, cap="Thu đồng đúc vũ khí, phòng nhà Minh?"), S("TG_10", 0.85, 0.35, 1.9)]),
    (42, [S("TG_09", 0.65, 0.3, 2.0, cap="Kho tiền đồng đã cạn?")]),
    (43, [S("TG_13", 0.3, 0.45, 1.6, cap="Hay thật sự muốn cải cách?")]),
    (44, [S("TG_10", 0.75, 0.8, 2.0)]),
    (45, [S("TG_10", 0.45, 0.3, 1.8, cap="Nhà Tống, nhà Nguyên đã dùng tiền giấy")]),
    (46, [S("TG_09", 0.85, 0.7, 1.9)]),
    (47, [S("TG_14", 0.4, 0.85, 1.9, cap="Nhà Nguyên in quá tay")]),
    (48, [S("TG_10", 0.25, 0.5, 1.3, mode="out")]),
    (49, [S("TG_11", 0.3, lab=HC)]),
    (50, [S("TG_11", 0.4, 0.45, 1.9, lab=HC)]),
    (51, [S("TG_11", 0.55, 0.8, 1.9)]),
    (52, [S("TG_15", 0.3, 0.7, 2.0)]),
    (53, [S("TG_11", 0.45, 0.85, 2.2, cap="Ướt là thành giấy vụn")]),
    (54, [S("TG_11", 0.25, 0.4, 1.8, lab=HC)]),
    (55, [S("TG_11", 0.45, 0.75, 1.7), S("TG_11", 0.8, 0.5, 1.8)]),
    (56, [S("TG_12", 0.5)]),
    (57, [S("TG_12", 0.85, 0.3, 1.9, lab=ST, src=TOAN, cap="Năm 1403 · Hồ Hán Thương làm vua"),
          S("TG_12", 0.3, 0.35, 1.8, lab=ST), S("TG_12", 0.75, 0.65, 1.8, lab=ST, cap="Trị tội người không tiêu tiền giấy")]),
    (58, [S("TG_12", 0.6, 0.5, 1.3)]),
    (59, [G("trich")]),
    (61, [S(CH, 0.65, 0.3, 1.9)]),
    (62, [S("TG_13", 0.3)]),
    (63, [S("TG_13", 0.15, 0.3, 1.8, cap="Hạn điền · hạn nô · chữ Nôm"), S("TG_13", 0.6, 0.3, 1.8)]),
    (64, [S("TG_13", 0.25, 0.6, 1.8)]),
    (65, [S("TG_13", 0.75, 0.75, 1.9)]),
    (66, [S("TG_15", 0.8, 0.65, 1.8)]),
    (67, [S(CH, 0.2, 0.75, 1.8, lab=ST, cap="Năm 1400 · Hồ Quý Ly lên ngôi")]),
    (68, [S("TG_14", 0.4, lab=ST, cap="Năm 1407 · quân Minh tràn sang"), S("TG_14", 0.75, 0.3, 1.8, lab=ST)]),
    (69, [S("TG_14", 0.4, 0.85, 2.0)]),
    (70, [G("dong_thoi_gian")]),
    (71, [S("TG_15", 0.4, lab=HC)]),
    (72, [S("TG_15", 0.8, 0.65, 1.9, lab=HC)]),
    (73, [S("TG_15", 0.3, 0.65, 1.9, lab=HC), S("TG_15", 0.25, 0.35, 1.9)]),
    (74, [S("TG_15", 0.85, 0.75, 2.0, cap="Nộp hết: mất trắng")]),
    (75, [S("TG_15", 0.3, 0.75, 2.0, cap="Phạm luật: giữ được của")]),
    (76, [S("TG_16", 0.45)]),
    (77, [G("binh_luan")]),
    (78, [S("TG_16", 0.85, 0.5, 1.9), S("TG_16", 0.5, 0.7, 1.9)]),
    (79, [G("binh_luan", mode="out"), G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    a = max(0.0, s[0]["start"] - 0.15)
    b = min(s[10]["end"] + 0.45, s[11]["start"] - 0.1)
    return {
        1: dict(a=round(a, 2), b=round(b, 2), head="TIỀN ĐỒNG BỊ CẤM TIÊU\nĐỔI LẤY TỜ GIẤY?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="SẼ RA SAO NẾU TIỀN\nCỦA BẠN BỊ CẤM TIÊU?", cta=False, vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {"TG_01": (0.35, 0.45), "TG_02": (0.22, 0.32), "TG_03": (0.3, 0.4), "TG_04": (0.5, 0.6), "TG_05": (0.45, 0.6),
         "TG_06": (0.12, 0.22), "TG_07": (0.4, 0.5), "TG_08": (0.3, 0.4), "TG_09": (0.4, 0.5), "TG_10": (0.22, 0.32),
         "TG_11": (0.22, 0.32), "TG_12": (0.25, 0.35), "TG_13": (0.2, 0.3), "TG_14": (0.35, 0.45), "TG_15": (0.22, 0.32),
         "TG_16": (0.38, 0.48), CB: (0.15, 0.3), CH: (0.12, 0.25)}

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

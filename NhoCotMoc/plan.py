"""Ke hoach dung: NhoCotMoc - Dem nho moc, sang cam lai: Bien gioi chay (vai 'ban' hu cau, nhan SU THAT / HU CAU / TRUYEN THUYET)."""
import os as _os, json as _json, sys as _sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "NhoCotMoc"
FPS = 30
HOOK = ("BAN ĐÊM NHỔ MỐC, BAN NGÀY CẮM LẠI", "BIÊN GIỚI CHẠY TỪNG ĐÊM?")
KEYS = ["cột mốc", "nhổ mốc", "cắm lại", "cắm trả", "trả mốc", "dời mốc", "hàng trăm mét", "từng trăm mét", "mấy trăm mét",
        "giữ đất", "mất đất", "đất Việt", "Tổ quốc", "tổ quốc", "cái xẻng", "đại bác", "đường biên", "hiện trạng",
        "lính biên phòng", "Vị Xuyên", "Hà Giang", "Bát Xát", "Lào Cai", "Hà Nhì", "U Ní", "PetroTimes",
        "1887", "1895", "1979", "1989", "1999", "2008", "1.449,566 km", "gần 2.000 cột mốc", "pháo kích", "điểm cao",
        "cơ sở pháp lý", "công ước", "văn bản và hồ sơ", "hiệp ước", "đàm phán", "phân giới", "truyền thuyết",
        "không phải hồ sơ", "không được phép chờ", "bỏ cuộc", "mất thế", "lập trường", "cầm cự"]

NEN = "gio"
NEN_DB = -28
PAUSE_PARA = 0.0  # brief: audio nguyen file, mot mach, khong chen lang
PAUSE = {}
SFX_HOOK = False  # brief: khong hieu ung giat minh
SFX = [(2, -0.2, "whoosh", -20), (30, -0.2, "whoosh", -20), (38, -0.1, "tim", -20), (68, -0.2, "whoosh", -20),
       (81, -0.2, "whoosh", -20), (93, -0.1, "impact", -21), (97, 0.3, "chuong", -22)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, CREAM, WHITE = (255, 210, 58), (200, 50, 43), (246, 231, 176), (255, 255, 255)
N = {k: v for k, v in (("01", "SC01_dem_nho_moc"), ("02", "SC02_gianh_bang_xeng"), ("03", "SC03_sang_kiem_tra_moc"),
                       ("04", "SC04_dau_dao_moi"), ("05", "SC05_phao_kich_xa"), ("06", "SC06_diem_cao_hien_trang"),
                       ("07", "SC07_cong_uoc_1887_1895"), ("08", "SC08_so_do_dem_nho_sang_cam"), ("09", "SC09_sang_cam_lai"),
                       ("10", "SC10_hang_tram_met"), ("11", "SC11_khong_duoc_cho"), ("12", "SC12_tuan_tra_den_pin"),
                       ("13", "SC13_dong_thoi_gian_1979_1999_2008"), ("14", "SC14_the_so_1449km_2000_moc"),
                       ("15", "SC15_cot_moc_dung_yen"), ("16", "SC16_truyen_thuyet_ha_nhi"), ("17", "SC17_giu_dat_tung_tram_met"))}

_VERT = "vert" in _sys.argv


def card(code):
    """The do hoa co chu san: ban ngang thu nho dat phia tren de phu de khong de len chu; ban doc imgpack tu dat len nen mo."""
    def g(W, H, load):
        a = Image.fromarray(load(N[code])).convert("RGBA")
        if _VERT: return a
        bg = dark_bg(load, N[code], 0.35, 14)
        k = 0.70; w, h = int(W * k), int(H * k)
        bg.alpha_composite(a.resize((w, h), Image.LANCZOS), ((W - w) // 2, 24))
        return bg
    return g


def g_binh_luan(W, H, load):
    im = dark_bg(load, N["17"], 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 110, W / 2 + 150, 180], 12, fill=RED)
    ct(d, W / 2, 145, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 290, "BẠN NGHĨ SAO VỀ NHỮNG NGƯỜI LÍNH BIÊN PHÒNG", F(60), WHITE, 6)
    ct(d, W / 2, 390, "CẮM LẠI CỘT MỐC MỖI SÁNG?", F(84), GOLD, 6)
    ct(d, W / 2, 500, "Để lại bình luận cho mình biết", F(44, "Bold"), CREAM, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, N["15"], 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 120), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Báo PetroTimes (chuyện đêm nhổ, sáng cắm cột mốc)",
                           "Công ước Pháp – nhà Thanh 1887, 1895 · Hiệp ước biên giới 1999",
                           "Phân giới, cắm mốc hoàn thành cuối năm 2008",
                           "Vai “bạn” là hư cấu · truyện Hà Nhì là truyền thuyết"]):
        d.text((110, 200 + i * 60), "• " + s, font=F(32, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 460, 1800, 760], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 530, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 630, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 715, "Giữ đất từng trăm mét", F(36, "Bold"), GOLD, 0)
    d.text((110, 560), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(c07=card("07"), c08=card("08"), c13=card("13"), c14=card("14"), c16=card("16"),
           binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=N.get(img, img), c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST, TT = "HC", "ST", "TT"
PT = "Báo PetroTimes"

PLAN = [
    # SC01 - SC02: mo dau, khung dau la SC01 nguyen khung
    (0, [S("01", mode="in"), S("01", 0.68, 0.45, 1.3, mode="in")]),
    (2, [S("02", 0.55, 0.6, 1.15, mode="in")]),
    (3, [S("02", 0.6, 0.75, 1.4, mode="in")]),
    # SC03: ban la linh bien phong
    (4, [S("03", lab=HC, mode="pan_r"), S("03", 0.35, 0.35, 1.35, lab=HC, mode="in")]),
    (6, [S("03", 0.55, 0.5, 1.15, lab=HC, mode="pan_r")]),
    (7, [S("03", 0.75, 0.45, 1.35, lab=HC, mode="in")]),
    # SC04: dau dao moi
    (8, [S("04", 0.55, 0.65, 1.1, lab=HC, mode="in"), S("04", 0.6, 0.8, 1.45, lab=HC, mode="in")]),
    (9, [S("04", 0.35, 0.4, 1.35, mode="in")]),
    (11, [S("04", 0.5, 0.5, 1.0, mode="in")]),
    # SC05: sau 1979, Vi Xuyen
    (12, [S("05", mode="pan_l")]),
    (13, [S("05", 0.45, 0.45, 1.2, mode="pan_l", cap="Vị Xuyên, Hà Giang · tới khoảng năm 1989"), S("05", 0.75, 0.25, 1.4, mode="pan_l")]),
    (14, [S("05", 0.4, 0.5, 1.3, mode="in")]),
    (16, [S("05", 0.8, 0.2, 1.4, mode="in")]),
    (17, [S("05", 0.7, 0.55, 1.3, mode="in")]),
    # SC06: PetroTimes, diem cao, hien trang
    (18, [S("06", 0.5, 0.5, 1.25, mode="out", lab=ST, src=PT), S("06", 0.5, 0.5, 1.0, mode="out", lab=ST, src=PT)]),
    (20, [S("06", 0.3, 0.45, 1.3, mode="out")]),
    (22, [S("06", 0.5, 0.5, 1.15, mode="out")]),
    # SC07: cong uoc
    (24, [G("c07", mode="in")]),
    (26, [S("06", 0.35, 0.5, 1.3, mode="out")]),
    (27, [S("06", 0.6, 0.5, 1.2, mode="out")]),
    (29, [S("06", 0.5, 0.5, 1.05, mode="out")]),
    # SC08: so do dem nho sang cam
    (30, [G("c08", mode="in")]),
    # SC09: sang cam lai
    (32, [S("09", 0.3, 0.45, 1.2, mode="in")]),
    (33, [S("09", 0.55, 0.5, 1.1, mode="in")]),
    (35, [S("09", 0.2, 0.35, 1.35, mode="in")]),
    (36, [S("09", 0.5, 0.5, 1.0, mode="in")]),
    (37, [S("09", 0.25, 0.5, 1.25, mode="in")]),
    # SC10: hang tram met
    (38, [S("10", 0.3, 0.45, 1.25, mode="pan_r")]),
    (40, [S("10", mode="pan_r")]),
    (41, [S("10", 0.4, 0.4, 1.2, mode="pan_r")]),
    (42, [S("10", 0.7, 0.4, 1.25, mode="pan_r")]),
    (43, [S("10", 0.5, 0.5, 1.1, mode="pan_r")]),
    (45, [S("10", 0.6, 0.6, 1.3, mode="pan_r")]),
    # SC11: khong duoc cho
    (47, [S("11", 0.5, 0.5, 1.0, mode="in", lab=HC)]),
    (49, [S("11", 0.35, 0.45, 1.2, mode="in")]),
    (51, [S("11", 0.7, 0.45, 1.3, mode="in")]),
    (52, [S("11", 0.55, 0.5, 1.1, mode="in")]),
    (53, [S("11", 0.72, 0.4, 1.4, mode="in")]),
    (55, [S("11", 0.5, 0.5, 1.15, mode="in")]),
    # SC12: tuan tra den pin
    (56, [S("12", 0.5, 0.5, 1.0, mode="pan_l")]),
    (57, [S("12", 0.6, 0.45, 1.2, mode="pan_l", lab=HC)]),
    (58, [S("12", 0.7, 0.4, 1.3, mode="pan_l", lab=HC)]),
    (60, [S("12", 0.25, 0.55, 1.35, mode="in")]),
    (63, [S("12", 0.5, 0.5, 1.05, mode="pan_l")]),
    (64, [S("12", 0.45, 0.5, 1.2, mode="pan_l", lab=HC)]),
    (65, [S("12", 0.3, 0.5, 1.3, mode="in", lab=HC)]),
    # SC13: dong thoi gian; SC14: the so
    (68, [G("c13", mode="in")]),
    (74, [G("c14", mode="in")]),
    (76, [S("09", 0.3, 0.5, 1.15, mode="in")]),
    # SC15: cot moc dung yen
    (77, [S("15", 0.5, 0.5, 1.3, mode="out")]),
    (78, [S("15", 0.65, 0.45, 1.2, mode="out")]),
    (79, [S("15", 0.4, 0.45, 1.25, mode="out")]),
    (80, [S("15", 0.5, 0.5, 1.05, mode="out")]),
    # SC16: truyen thuyet Ha Nhi
    (81, [G("c16", mode="in")]),
    # SC17: ket
    (89, [S("17", 0.5, 0.5, 1.0, mode="in")]),
    (90, [S("17", 0.4, 0.5, 1.15, mode="in")]),
    (92, [S("17", 0.2, 0.35, 1.35, mode="in")]),
    (94, [S("17", 0.55, 0.45, 1.2, mode="in")]),
    (95, [S("17", 0.3, 0.5, 1.25, mode="in")]),
    (96, [S("17", 0.5, 0.5, 1.05, mode="in")]),
    (98, [G("binh_luan", mode="in"), G("end", end=True, mode="in")]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    b = min(s[11]["end"] + 0.45, s[12]["start"] - 0.05)
    return {
        1: dict(a=0.0, b=round(b, 2), head="ĐÊM NHỔ MỐC, SÁNG CẮM LẠI\nBIÊN GIỚI CHẠY?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="ĐÊM NHỔ MỐC, SÁNG CẮM LẠI\nGIỮ ĐẤT TỪNG TRĂM MÉT", cta=False, vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {N["01"]: (0.3, 0.7), N["02"]: (0.35, 0.7), N["03"]: (0.3, 0.7), N["04"]: (0.3, 0.7), N["05"]: (0.3, 0.55),
         N["06"]: (0.3, 0.6), N["09"]: (0.25, 0.55), N["10"]: (0.35, 0.65), N["11"]: (0.35, 0.7), N["12"]: (0.3, 0.7),
         N["15"]: (0.35, 0.7), N["17"]: (0.25, 0.55)}

# Shot ngan duoi 2 giay: khong lia (pan), chi zoom cham.
try:
    _sj = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))["sents"]
    for _k, (_si, _lst) in enumerate(PLAN):
        _t1 = _sj[PLAN[_k + 1][0]]["start"] if _k + 1 < len(PLAN) else _sj[-1]["start"] + 9
        _t0 = 0.0 if _k == 0 else _sj[_si]["start"]
        if (_t1 - _t0) / len(_lst) < 2.0:
            for _s in _lst:
                if _s.get("mode", "").startswith("pan"): _s["mode"] = "in"
except Exception:
    pass

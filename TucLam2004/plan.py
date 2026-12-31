"""Ke hoach dung: TucLam2004 - Dan Mong Cai loi song nem da giu bai Tuc Lam (vai 'ban' hu cau, nhan SU THAT / HU CAU)."""
import os as _os, json as _json, sys as _sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "TucLam2004"
FPS = 30
HOOK = ("TAY KHÔNG CHẶN MÁY XÚC", "NÉM ĐÁ GIỮ ĐẤT")
KEYS = ["Móng Cái", "Tục Lãm", "Ka Long", "Hải Hòa", "Đông Hưng", "Dậu Gót", "52 héc ta", "Năm mươi hai héc ta",
        "máy xúc", "đá sông", "đá hộc", "bãi bồi", "bờ kè", "cái kè", "hiện trạng", "nguyên trạng", "chuyện đã rồi",
        "sự đã rồi", "đàm phán", "phân giới", "cắm mốc", "hiệp ước biên giới đất liền", "cột mốc", "1999", "2004", "2008",
        "tháng 3", "tháng 4", "3/4–1/4", "4 năm sau", "bốn năm sau", "ba phần tư", "một phần tư", "một phần ba",
        "hai phần ba", "tiếng súng", "tay không", "lội xuống", "xuống nước", "hàng trăm người dân", "lập trường",
        "dòng chảy", "đổi hướng", "giữ nguyên trạng", "chặn thi công", "dừng thi công", "thắng lợi đầu tiên",
        "khoảng trống", "lợi thế", "đường biên", "Việt Nam", "Trung Quốc"]

NEN = "nen_toi"
NEN_DB = -29          # brief: nhac nen cang RAT NHO, tu ha them khi dang doc
PAUSE_PARA = 0.0      # audio mot file lien mach, khong chen lang
PAUSE = {}
SFX_HOOK = False      # brief: ha thap o hook mo dau
SFX = [(1, -0.2, "whoosh", -21), (24, -0.2, "whoosh", -21), (32, -0.1, "tim", -21), (47, -0.2, "whoosh", -21),
       (63, -0.2, "whoosh", -21), (68, -0.1, "impact", -22), (98, 0.2, "chuong", -23)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, CREAM, WHITE = (255, 210, 58), (200, 50, 43), (246, 231, 176), (255, 255, 255)
N = {k: v for k, v in (("01", "SC01_CHAR_DAN_MAYXUC_hook"), ("02", "SC02_may_xuc_xuong_bai"), ("03", "SC03_da_song_tay_khong"),
                       ("04", "SC04_CHAR_DAN_song_KaLong"), ("05", "SC05_the_52ha"), ("06", "SC06_ke_ep_dong_nuoc"),
                       ("07", "SC07_so_chuyen_da_roi"), ("08", "SC08_hang_tram_nguoi_nem_da"), ("09", "SC09_CHAR_DAN_hon_da_lanh"),
                       ("10", "SC10_khong_tieng_sung"), ("11", "SC11_giu_hien_trang"), ("12", "SC12_dong_thoi_gian_1999_2004_2008"),
                       ("13", "SC13_khoang_trong_nguy_hiem"), ("14", "SC14_may_xuc_rut"), ("15", "SC15_so_do_chia_bai"),
                       ("16", "SC16_nem_da_de_lam_gi"), ("17", "SC17_dung_ve_phia_dan"))}

_VERT = "vert" in _sys.argv


def card(code):
    """The do hoa co chu san: ban ngang thu nho dat phia tren de phu de khong de len chu; ban doc imgpack tu dat len nen mo."""
    def g(W, H, load):
        a = Image.fromarray(load(N[code])).convert("RGBA")
        if _VERT: return a
        bg = dark_bg(load, N["08"], 0.3, 14)
        k = 0.70; w, h = int(W * k), int(H * k)
        bg.alpha_composite(a.resize((w, h), Image.LANCZOS), ((W - w) // 2, 24))
        return bg
    return g


def g_binh_luan(W, H, load):
    im = dark_bg(load, N["17"], 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 110, W / 2 + 150, 180], 12, fill=RED)
    ct(d, W / 2, 145, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 290, "NẾU HÔM ẤY DÂN MÓNG CÁI KHÔNG LỘI XUỐNG SÔNG", F(58), WHITE, 6)
    ct(d, W / 2, 400, "TỤC LÃM CÒN 3/4 CHO VIỆT NAM?", F(84), GOLD, 6)
    ct(d, W / 2, 510, "Kênh đứng về phía những người đã xuống nước năm 2004", F(40, "Bold"), CREAM, 4)
    return im


def g_end(W, H, load):
    im = dark_bg(load, N["17"], 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 120), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["Tường thuật báo chí về vụ việc bãi Tục Lãm, tháng 3–4/2004",
                           "Hiệp ước biên giới đất liền Việt Nam – Trung Quốc 1999",
                           "Phân giới, cắm mốc hoàn thành cuối năm 2008",
                           "Vai “bạn” là hư cấu"]):
        d.text((110, 200 + i * 60), "• " + s, font=F(32, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 460, 1800, 760], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 530, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 630, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 715, "Ném đá giữ đất", F(36, "Bold"), GOLD, 0)
    d.text((110, 560), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(c05=card("05"), c12=card("12"), c15=card("15"), binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=N.get(img, img), c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST = "HC", "ST"
BC = "Tường thuật báo chí 2004"

PLAN = [
    # SC01: hook, khung dau SC01 nguyen khung, zoom in cham vao dam dong
    (0, [S("01", mode="in"), S("01", 0.35, 0.5, 1.25, mode="in")]),
    # SC02: may xuc xuong bai
    (1, [S("02", 0.4, 0.5, 1.0, mode="pan_r", cap="Cuối tháng 3/2004 · bãi Tục Lãm")]),
    (2, [S("02", 0.6, 0.55, 1.2, mode="pan_r")]),
    (3, [S("02", 0.3, 0.55, 1.35, mode="in")]),
    (4, [S("02", 0.5, 0.5, 1.05, mode="pan_r")]),
    (5, [S("02", 0.65, 0.6, 1.3, mode="in")]),
    # SC03: khong sung, chi da song
    (6, [S("03", 0.5, 0.75, 1.4, mode="in")]),
    (8, [S("03", 0.5, 0.5, 1.0, mode="in")]),
    # SC04: ban la nguoi dan Hai Hoa
    (9, [S("04", 0.45, 0.45, 1.15, lab=HC, mode="pan_r")]),
    (10, [S("04", 0.45, 0.35, 1.4, lab=HC, mode="in")]),
    (11, [S("04", 0.5, 0.5, 1.0, lab=HC, mode="pan_r")]),
    (12, [S("04", 0.3, 0.5, 1.3, mode="in", cap="Bên này · Móng Cái, Việt Nam")]),
    (13, [S("04", 0.75, 0.3, 1.35, mode="in", cap="Bên kia · Đông Hưng, Trung Quốc")]),
    # SC05: the 52 hec ta
    (14, [G("c05", mode="in")]),
    # SC06: ke ep dong nuoc
    (17, [S("06", 0.5, 0.5, 1.0, mode="pan_r"), S("06", 0.6, 0.7, 1.3, mode="pan_r")]),
    (18, [S("06", 0.3, 0.5, 1.3, mode="in")]),
    (19, [S("06", 0.55, 0.45, 1.15, mode="in")]),
    (20, [S("06", 0.75, 0.65, 1.35, mode="in")]),
    # SC07: so chuyen da roi
    (21, [S("07", 0.5, 0.5, 1.0, mode="in")]),
    (22, [S("07", 0.6, 0.45, 1.3, mode="in")]),
    (23, [S("07", 0.5, 0.3, 1.35, mode="in")]),
    # SC08: hang tram nguoi nem da
    (24, [S("08", 0.5, 0.5, 1.3, mode="out", lab=ST, src=BC), S("08", 0.5, 0.5, 1.0, mode="out", lab=ST, src=BC)]),
    (25, [S("08", 0.3, 0.3, 1.35, mode="in")]),
    (26, [S("08", 0.45, 0.6, 1.3, mode="in")]),
    (27, [S("08", 0.5, 0.5, 1.1, mode="out")]),
    (28, [S("08", 0.5, 0.82, 1.4, mode="in")]),
    (29, [S("08", 0.75, 0.4, 1.3, mode="in")]),
    (30, [S("02", 0.45, 0.5, 1.15, mode="in")]),
    (31, [S("08", 0.4, 0.5, 1.15, mode="out")]),
    # SC09: ban cung loi xuong
    (32, [S("09", 0.3, 0.45, 1.3, lab=HC, mode="in")]),
    (33, [S("09", 0.25, 0.25, 1.5, lab=HC, mode="in")]),
    (34, [S("09", 0.5, 0.5, 1.0, lab=HC, mode="in")]),
    (35, [S("09", 0.7, 0.45, 1.3, lab=HC, mode="in")]),
    (36, [S("09", 0.3, 0.5, 1.2, lab=HC, mode="in")]),
    (37, [S("09", 0.5, 0.5, 1.05, lab=HC, mode="in"), S("06", 0.5, 0.5, 1.15, mode="in")]),
    # SC10: khong tieng sung
    (38, [S("10", 0.5, 0.5, 1.0, mode="pan_r", lab=ST, src=BC), S("10", 0.4, 0.5, 1.2, mode="pan_r", lab=ST, src=BC)]),
    (39, [S("10", 0.6, 0.45, 1.3, mode="in")]),
    (41, [S("10", 0.3, 0.5, 1.3, mode="in")]),
    (42, [S("10", 0.5, 0.5, 1.1, mode="pan_r")]),
    # SC11: giu hien trang
    (43, [S("11", 0.5, 0.5, 1.0, mode="in")]),
    (45, [S("11", 0.7, 0.45, 1.3, mode="in"), S("11", 0.45, 0.5, 1.2, mode="in")]),
    (46, [S("11", 0.75, 0.35, 1.45, mode="in")]),
    # SC12: dong thoi gian 1999-2004-2008
    (47, [G("c12", mode="in")]),
    # SC13: khoang trong nguy hiem
    (52, [S("13", 0.5, 0.5, 1.0, mode="in")]),
    (53, [S("13", 0.3, 0.3, 1.35, mode="in")]),
    (55, [S("13", 0.5, 0.65, 1.25, mode="in")]),
    (56, [S("13", 0.25, 0.25, 1.5, mode="in")]),
    (57, [S("13", 0.6, 0.7, 1.35, mode="in")]),
    (58, [S("13", 0.5, 0.5, 1.1, mode="in")]),
    (59, [S("11", 0.5, 0.5, 1.15, mode="in")]),
    (61, [S("13", 0.35, 0.35, 1.3, mode="in")]),
    (62, [S("13", 0.5, 0.5, 1.05, mode="in")]),
    # SC14: may xuc rut
    (63, [S("14", 0.5, 0.5, 1.3, mode="out")]),
    (64, [S("14", 0.5, 0.5, 1.0, mode="out", lab=ST, src=BC)]),
    (65, [S("14", 0.7, 0.4, 1.3, mode="out")]),
    (66, [S("14", 0.4, 0.55, 1.2, mode="out")]),
    (67, [S("14", 0.5, 0.5, 1.05, mode="out")]),
    # SC15: so do chia bai
    (68, [G("c15", mode="in")]),
    # SC16: nem da de lam gi
    (73, [S("16", 0.5, 0.5, 1.0, mode="pan_r")]),
    (75, [S("16", 0.75, 0.45, 1.3, mode="in")]),
    (77, [S("16", 0.4, 0.5, 1.25, mode="in")]),
    (78, [S("16", 0.5, 0.5, 1.05, mode="pan_r"), S("02", 0.4, 0.5, 1.15, mode="in")]),
    (79, [S("16", 0.25, 0.45, 1.3, mode="in")]),
    (81, [S("16", 0.6, 0.5, 1.15, mode="in")]),
    # SC17: dung ve phia dan
    (82, [S("17", 0.5, 0.5, 1.0, mode="in")]),
    (84, [S("17", 0.35, 0.4, 1.3, mode="in")]),
    (85, [S("17", 0.6, 0.5, 1.2, mode="in")]),
    (87, [S("17", 0.5, 0.5, 1.05, mode="in")]),
    (88, [S("17", 0.3, 0.3, 1.45, mode="in")]),
    (89, [S("17", 0.55, 0.5, 1.15, mode="in")]),
    (91, [S("17", 0.4, 0.45, 1.25, mode="in")]),
    (93, [S("17", 0.5, 0.5, 1.0, mode="in")]),
    (94, [S("17", 0.65, 0.45, 1.3, mode="in")]),
    (96, [S("17", 0.35, 0.5, 1.2, mode="in")]),
    (98, [G("binh_luan", mode="in")]),
    (100, [S("17", 0.5, 0.5, 1.0, mode="in"), G("end", end=True, mode="in")]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    b = min(s[8]["end"] + 0.45, s[9]["start"] - 0.05)
    return {
        1: dict(a=0.0, b=round(b, 2), head="TAY KHÔNG NÉM ĐÁ\nCHẶN MÁY XÚC?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="DÂN MÓNG CÁI NÉM ĐÁ\nGIỮ BÃI TỤC LÃM", cta=False, vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {N["01"]: (0.2, 0.45), N["02"]: (0.3, 0.6), N["03"]: (0.3, 0.6), N["04"]: (0.4, 0.6), N["06"]: (0.3, 0.55),
         N["07"]: (0.45, 0.65), N["08"]: (0.35, 0.55), N["09"]: (0.25, 0.45), N["10"]: (0.4, 0.65), N["11"]: (0.6, 0.85),
         N["13"]: (0.3, 0.6), N["14"]: (0.3, 0.6), N["16"]: (0.5, 0.8), N["17"]: (0.25, 0.5)}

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

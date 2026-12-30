"""Ke hoach dung: ChimSe1958 - Ca nuoc go noi duoi chim, 2 trieu nguoi doi (vai 'ban' hu cau, tach SU THAT / HU CAU)."""
import os as _os, json as _json, sys as _sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

NAME = "ChimSe1958"
FPS = 30
HOOK = ("CẢ NƯỚC GÕ NỒI ĐUỔI CHIM SẺ", "2 TRIỆU NGƯỜI CHẾT ĐÓI?")
KEYS = ["chim sẻ", "chim sẻ non", "sâu bọ", "châu chấu", "rầy nâu", "bốn loài gây hại", "gõ nồi", "gõ chậu", "nạn đói",
        "chết đói", "chết thêm", "NBER", "bản thảo nghiên cứu", "nhà điểu học", "nhà khoa học", "khoa học", "cảnh báo",
        "phớt lờ", "khẩu hiệu", "Người phải thắng thiên nhiên", "thắng thiên nhiên", "Chống phái hữu", "phái hữu",
        "mệnh lệnh", "không ai dám cãi", "lòng trung thành", "chỉ tiêu", "chỉ tiêu thu mua", "thu mua", "người gác ruộng",
        "ăn trộm", "kẻ thù tự nhiên", "rệp giường", "Liên Xô", "giai thoại", "mắt xích", "chuỗi thảm họa", "tránh được",
        "kiệt sức", "chết như mưa", "yên tĩnh", "thổi phồng", "công xã nhân dân", "luyện thép", "cày sâu cấy dày",
        "tha tội", "gạch tên", "chiếc nồi", "đặt nó xuống", "Trung Quốc", "Bốn loài ấy phải bị diệt"]

NEN = "nen_toi"
NEN_DB = -28
PAUSE_PARA = 0.0  # brief: audio nguyen file, khong chen lang
PAUSE = {}
SFX_HOOK = False
# 5 giay dau: tieng go noi don dap (kim loai), nho dan xuong duoi loi ke
SFX = [(0, -0.1 + 0.42 * i, "kim_loai", g) for i, g in
       enumerate([-12, -13, -13, -14, -15, -16, -17, -18, -19, -20, -21])]
SFX += [(11, -0.2, "whoosh", -19), (51, -0.1, "impact", -17), (57, -0.2, "whoosh", -18), (65, 0.0, "impact", -18),
        (73, -0.2, "whoosh", -19), (92, -0.2, "whoosh", -19), (114, -0.3, "chuong", -20)]

FONT = _os.environ.get("HSLS_FONT", "/home/claude/videolichsu/_cong_cu/font/Montserrat.ttf")
def F(s, w="Black"):
    f = ImageFont.truetype(FONT, s); f.set_variation_by_name(w); return f


def dark_bg(load, name, k=0.32, blur=7):
    im = Image.fromarray(load(name)).filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(im).enhance(k).convert("RGBA")


def ct(d, x, y, t, f, col=(255, 255, 255), sw=5):
    d.text((x, y), t, font=f, fill=col, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))


GOLD, RED, CREAM, WHITE = (255, 210, 58), (200, 50, 43), (246, 231, 176), (255, 255, 255)
N = {k: v for k, v in (("01", "SC01_hook_go_noi"), ("02", "SC02_hai_trieu"), ("03", "SC03_ruong_lua_chin"),
                       ("04", "SC04_bon_loai_gay_hai"), ("05", "SC05_ca_lang_go_noi"), ("06", "SC06_chim_kiet_suc"),
                       ("07", "SC07_chi_tieu_bat_chim"), ("08", "SC08_so_hai_1957"), ("09", "SC09_chim_se_bat_sau"),
                       ("10", "SC10_canh_bao_bi_phot_lo"), ("11", "SC11_khau_hieu"), ("12", "SC12_dong_yen_tinh"),
                       ("13", "SC13_chau_chau_tran_ruong"), ("14", "SC14_nguoi_gac_ruong"), ("15", "SC15_bieu_do_19_6"),
                       ("16", "SC16_chuoi_tham_hoa"), ("17", "SC17_dong_thoi_gian"), ("18", "SC18_ket_canh_dong"))}

_VERT = "vert" in _sys.argv  # ban doc: imgpack tu dat bang do hoa len nen mo, khong thu nho them


def card(code, fit=True):
    """Anh the do hoa (co chu san) dung nhu G:, ban ngang thu nho dat phia tren de phu de khong de len chu."""
    def g(W, H, load):
        a = Image.fromarray(load(N[code])).convert("RGBA")
        if _VERT or not fit: return a
        bg = dark_bg(load, N[code], 0.35, 14)
        k = 0.68; w, h = int(W * k), int(H * k)
        bg.alpha_composite(a.resize((w, h), Image.LANCZOS), ((W - w) // 2, 26))
        return bg
    return g


def g_binh_luan(W, H, load):
    im = dark_bg(load, N["18"], 0.3); d = ImageDraw.Draw(im)
    d.rounded_rectangle([W / 2 - 150, 120, W / 2 + 150, 190], 12, fill=RED)
    ct(d, W / 2, 155, "BÌNH LUẬN", F(36, "Bold"), WHITE, 0)
    ct(d, W / 2, 300, "NĂM 1958, BẠN CẦM CHIẾC NỒI ẤY", F(66), WHITE, 6)
    ct(d, W / 2, 400, "BẠN CÓ DÁM ĐẶT NÓ XUỐNG?", F(80), GOLD, 6)
    for x, t, c in ((560, "DÁM", (40, 140, 80)), (1360, "KHÔNG DÁM", RED)):
        d.rounded_rectangle([x - 300, 520, x + 300, 650], 30, fill=c, outline=(0, 0, 0), width=5)
        ct(d, x, 585, t, F(60), WHITE, 0)
    return im


def g_end(W, H, load):
    im = dark_bg(load, N["14"], 0.22, 9); d = ImageDraw.Draw(im)
    d.text((110, 120), "NGUỒN THAM KHẢO", font=F(40), fill=RED)
    for i, s in enumerate(["NBER Working Paper 34087 (2025), Đại học Chicago",
                           "Chiến dịch Bốn loài gây hại, Trung Quốc 1958",
                           "Vai “bạn” là hư cấu, sự kiện và số liệu theo nguồn"]):
        d.text((110, 200 + i * 60), "• " + s, font=F(34, "Bold"), fill=CREAM)
    d.rounded_rectangle([1100, 420, 1800, 740], 20, outline=(212, 169, 58), width=6, fill=(30, 22, 16, 230))
    ct(d, 1450, 490, "ĐỪNG BỎ LỠ HỒ SƠ TIẾP THEO", F(34, "Bold"), (212, 169, 58), 0)
    ct(d, 1450, 590, "ĐĂNG KÝ KÊNH", F(70), WHITE, 0)
    ct(d, 1450, 680, "Bạn có dám đặt chiếc nồi xuống?", F(36, "Bold"), GOLD, 0)
    d.text((110, 520), "HỒ SƠ LỊCH SỬ", font=F(64), fill=CREAM)
    return im


GFX = dict(c02=card("02"), c04=card("04"), c07=card("07", False), c10=card("10", False), c11=card("11"),
           c15=card("15"), c16=card("16"), c17=card("17"), binh_luan=g_binh_luan, end=g_end)


def S(img, cx=0.5, cy=0.5, z=1.0, **kw):
    d = dict(img=N.get(img, img), c=(cx, cy, z)); d.update(kw); return d


G = lambda n, **kw: S("G:" + n, **kw)
HC, ST, TT = "HC", "ST", "TT"

PLAN = [
    (0, [S("01"), S("01", 0.3, 0.32, 1.5)]),
    (2, [G("c02")]),
    (4, [S("12", 0.62, 0.55, 1.4)]),
    (5, [S("05", 0.5, 0.4, 1.4)]),
    (6, [S("03", lab=HC, mode="pan_r"), S("03", 0.5, 0.7, 1.5, lab=HC)]),
    (8, [S("03", 0.3, 0.75, 1.7, lab=HC)]),
    (10, [S("06", 0.5, 0.4, 1.3, lab=HC)]),
    (11, [G("c04")]),
    (14, [S("01", 0.25, 0.3, 1.7)]),
    (15, [S("03", 0.7, 0.35, 1.6)]),
    (17, [S("06", 0.55, 0.65, 1.6), S("03", 0.5, 0.6, 1.2)]),
    (19, [S("05", lab=HC), S("05", 0.5, 0.35, 1.7, lab=HC)]),
    (22, [S("01", lab=HC, mode="pan_l"), S("05", 0.75, 0.6, 1.5, lab=HC)]),
    (24, [S("06", mode="out"), S("06", 0.3, 0.3, 1.5)]),
    (27, [S("05", 0.15, 0.35, 1.6), S("06", 0.55, 0.65, 1.8)]),
    (30, [G("c07")]),
    (32, [S("01", 0.6, 0.5, 1.3, mode="out")]),
    (34, [S("08", 0.5, 0.4, 1.2)]),
    (35, [S("08", 0.55, 0.25, 1.8, lab=HC)]),
    (38, [S("08", lab=HC, cap="Chống phái hữu · năm 1957")]),
    (39, [S("08", 0.55, 0.22, 2.0, lab=HC)]),
    (41, [S("09")]),
    (43, [S("09", 0.4, 0.45, 1.6)]),
    (44, [S("13", 0.5, 0.7, 1.4)]),
    (45, [G("c10")]),
    (47, [S("14", 0.4, 0.4, 1.3)]),
    (48, [G("c10")]),
    (50, [S("12", 0.6, 0.5, 1.3)]),
    (51, [G("c11")]),
    (52, [S("12")]),
    (53, [S("06", 0.5, 0.5, 1.15, mode="out", lab=ST, cap="Gần 2 tỷ chim sẻ · con số có thể bị thổi phồng")]),
    (54, [S("12", mode="pan_r")]),
    (56, [S("12", 0.65, 0.55, 1.5)]),
    (57, [S("13")]),
    (58, [S("13", 0.4, 0.75, 1.6), S("13", 0.7, 0.8, 1.6)]),
    (61, [S("13", 0.5, 0.6, 1.3, lab=HC)]),
    (63, [S("14", lab=HC, mode="out"), S("09", 0.45, 0.5, 1.4)]),
    (65, [S("14", 0.3, 0.3, 1.6), S("14", 0.6, 0.5, 1.05, mode="out")]),
    (68, [S("13", 0.5, 0.5, 1.15, mode="pan_l")]),
    (70, [S("12", 0.5, 0.6, 1.2), S("06", 0.5, 0.5, 1.0)]),
    (72, [S("14", 0.5, 0.6, 1.2, lab=ST, src="NBER Working Paper 34087 (2025)")]),
    (73, [G("c15")]),
    (75, [G("c02")]),
    (76, [G("c16")]),
    (78, [G("c16", mode="out")]),
    (79, [S("09", 0.4, 0.5, 1.3)]),
    (80, [G("c10")]),
    (82, [S("12", 0.4, 0.6, 1.3)]),
    (84, [S("13", 0.6, 0.7, 1.4)]),
    (85, [S("08", 0.55, 0.3, 1.5, lab=HC)]),
    (86, [G("c16")]),
    (88, [S("05", 0.3, 0.4, 1.4)]),
    (90, [S("09")]),
    (91, [S("01", 0.5, 0.5, 1.0, mode="out")]),
    (92, [G("c17")]),
    (94, [S("12", mode="pan_r")]),
    (96, [S("14", 0.4, 0.4, 1.3)]),
    (97, [S("06", 0.5, 0.5, 1.0, lab=TT, cap="Giai thoại · chứng cứ không vững")]),
    (99, [G("c04")]),
    (101, [S("03", mode="out")]),
    (102, [G("c17")]),
    (103, [S("03", 0.5, 0.7, 1.5)]),
    (104, [G("c02")]),
    (105, [S("18", lab=HC)]),
    (107, [S("18", 0.25, 0.4, 1.5, lab=HC), S("18", 0.7, 0.3, 1.6, lab=HC)]),
    (109, [S("14", 0.5, 0.5, 1.0, mode="out")]),
    (110, [G("c10")]),
    (112, [S("01", 0.3, 0.3, 1.4)]),
    (113, [S("18", 0.5, 0.5, 1.0, mode="out")]),
    (114, [G("binh_luan"), G("end", end=True)]),
]


def _clips():
    d = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "sents.json")))
    s, T = d["sents"], d["T"]
    b = min(s[10]["end"] + 0.45, s[11]["start"] - 0.05)
    return {
        1: dict(a=0.0, b=round(b, 2), head="GÕ NỒI ĐUỔI CHIM SẺ\n2 TRIỆU NGƯỜI CHẾT?"),
        9: dict(a=0.0, b=round(T + 2.3, 2), head="CẢ NƯỚC GÕ NỒI ĐUỔI CHIM\n2 TRIỆU NGƯỜI ĐÓI", cta=False, vb="auto", suffix="TikTok_Doc"),
    }


CLIPS = _clips()
FOCUS = {N["01"]: (0.2, 0.42), N["03"]: (0.3, 0.7), N["05"]: (0.15, 0.45), N["06"]: (0.45, 0.6), N["08"]: (0.5, 0.7),
         N["09"]: (0.35, 0.55), N["12"]: (0.5, 0.7), N["13"]: (0.4, 0.6), N["14"]: (0.3, 0.6), N["18"]: (0.4, 0.75)}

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

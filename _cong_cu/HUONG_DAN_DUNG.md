# Hướng dẫn cho Claude: dựng một tập Hồ Sơ Lịch Sử

Đọc `QUY_TRINH.md` ở gốc kho trước. Tập cần dựng là thư mục `<TenTap>/` có `SAN_SANG_DUNG.txt` nhưng chưa có `XONG.txt`.

## 0. Chuẩn bị máy
- Cần: python3, numpy, opencv-python, pillow, librosa, scipy, ffmpeg. Thiếu gì thì `pip install --break-system-packages <goi>`.
- Máy có 2 nhân CPU: dựng 2 phần song song, mọi bước nặng chạy nền với `nohup` và chờ bằng vòng `sleep` (mỗi lệnh chờ ≤ 10 phút).

## 1. Chuẩn bị dữ liệu
```
bash _cong_cu/chuan_bi.sh <TenTap> /home/claude/work/<TenTap>
```
Lệnh này chép ảnh, bài đọc và âm thanh vào thư mục làm việc, khớp thời gian từng câu (`sents.json`), in danh sách câu kèm số thứ tự và giây bắt đầu, rồi tạo ảnh tổng `anh_tong_*.jpg` có lưới 4x4 để xem bố cục. Hãy mở các ảnh tổng ra xem.
- Nếu căn câu báo nhiều câu lệch (outliers) hoặc tổng thời lượng sai lệch lớn, có thể Muse đã đọc khác bài. Khi đó ghi rõ trong `XONG.txt` và dừng lại, không đoán.

## 2. Viết plan.py
Lấy `_cong_cu/mau_plan_QuanVu.py` làm mẫu (đầy đủ đồ họa, CLIPS, FOCUS), viết `plan.py` mới trong thư mục làm việc:
- `NAME`, `FPS = 30`, `HOOK = (dòng vàng, DÒNG TRẮNG TO)`: hook là câu hỏi gây tò mò của tập.
- `KEYS`: tên người, địa danh, tên sách, từ khóa quan trọng, để phụ đề tô vàng.
- `GFX`: 5–7 bảng đồ họa tự vẽ bằng PIL cho các đoạn so sánh, dòng thời gian, số liệu, trích dẫn sử, câu hỏi bình luận và màn kết (`end`: nguồn tham khảo và tập tiếp theo). Nền bảng là ảnh của tập làm mờ và tối đi.
- `PLAN = [(chỉ_số_câu, [shot...])]`: shot là `S("XX_05", cx, cy, zoom, cap=..., lab="DN"|"ST", src=...)` hoặc `G("ten")`. Mỗi câu hoặc cụm câu một hai shot, mỗi ảnh cắt 2–3 khung khác nhau theo cột CẮT trong prompt; toàn tập khoảng 90–100 shot. Dùng nhãn `DN` (tiểu thuyết) hoặc `ST` (sử thật) cho các đoạn đối chiếu. Shot cuối là `G("end", end=True)`.
- `CLIPS`: chỉ cần **clip 1** (từ 19/12/2026 không dựng clip 2, 3): một clip dọc 30–45 giây, cắt đúng ranh giới câu, là đoạn hook mạnh nhất, câu đầu là nghịch lý/câu hỏi; thường là phần mở đầu. `head` là 2 dòng chữ IN HOA ngắn. Clip 9 là bản TikTok trọn tập: `dict(a=0.0, b=T+2.3, head=..., cta=False, vb="auto", suffix="TikTok_Doc")`, với T lấy trong sents.json.
- `FOCUS`: với mỗi ảnh, khoảng cx (trái, phải) mà khung dọc lia qua, sao cho nhân vật chính luôn nằm trong khung.
- Giữ hình tượng trang nghiêm cho nhân vật được thờ cúng. Không viết thêm nội dung lịch sử ngoài bài đọc vào chữ trên hình, trừ tên, năm và nguồn đã có trong bài.

## 3. Kiểm tra trước khi dựng
```
HSLS_FONT=$PWD/_cong_cu/font/Montserrat.ttf python3 _cong_cu/imgpack.py /home/claude/work/<TenTap> sheet
```
Mở các file `prev/sheet_*.jpg`. Kiểm tra: khung cắt có đúng nhân vật không, chữ trên hình có tràn hoặc đè nhau không, ký tự có hiện đúng không (font không có ký tự ✓ hay emoji). Sai thì sửa plan rồi xem lại.

## 4. Dựng và đẩy lên kho
```
bash _cong_cu/dung.sh <TenTap> /home/claude/work/<TenTap> <TenTap>
```
Mất khoảng 20–25 phút. Xong thì kiểm tra:
- Bản ngang và bản TikTok mỗi file dưới 95MB.
- Trích vài khung hình bằng `ffmpeg -ss` để xem.

Viết `<TenTap>/XONG.txt`, ghi danh sách file, thời lượng, dung lượng, câu `head` của từng clip Shorts và thời điểm cắt. Sau đó commit và đẩy lên `main` (dùng `git -c push.negotiate=true push`). Trong kho chỉ thêm file, không xóa file nào.

## Quy cách (bắt buộc)
- Bản ngang: 1920x1080, H.264, 30 fps, nén 2 lượt, cỡ file khoảng 85–90MB, tối đa 95MB. AAC 128k.
- Clip dọc Shorts/Reels: 1080x1920, 2 Mbps. Bản TikTok trọn tập: 1080x1920, bitrate tự tính để dưới khoảng 85MB.
- Có hình mờ "HỒ SƠ LỊCH SỬ" chạy trên màn hình, phụ đề to, câu hook hiện trong 4 giây đầu (imgpack tự làm).

## KHUÔN NGÔI THỨ HAI (Thưởng chốt 19/12/2026, áp dụng cho các tập viết từ sau ngày này)
Nhận biết: bài đọc mở đầu bằng "Sẽ ra sao nếu bạn…", giọng đọc khoảng 4–5 phút, khoảng 15–18 ảnh. Các tập viết trước đó (khuôn cũ 6–8 phút) vẫn dựng theo hướng dẫn ở trên, không dựng lại tập đã xong.

Khi dựng tập khuôn mới:
- `HOOK`: chính câu nghịch lý mở bài, rút gọn còn 2 dòng (dòng vàng nhỏ + DÒNG TRẮNG TO), ví dụ ("SẼ RA SAO NẾU BẠN LÀ…", "CÂU HỎI GÂY SỐC?"). Shot đầu tiên dùng ảnh số 01 (nhân vật "bạn" ở tiền cảnh), để nguyên khung, không đặt `cap`.
- Nhịp nhanh: tổng khoảng 60–75 shot cho 4–5 phút. Mỗi ảnh cắt 3–4 khung khác nhau (cận mặt, cận đồ vật, toàn cảnh) để không ảnh nào đứng yên lâu. Mỗi cú lật trong bài (khoảng 30–45 giây một lần) đổi sang ảnh mới hoặc một bảng đồ họa.
- Nhãn trên hình: `lab="HC"` (HƯ CẤU · VAI CỦA BẠN) cho các đoạn kể về "bạn"; `lab="ST"` (SỬ THẬT) cho các câu "Sử chép…", "Hồ sơ ghi…", có thể kèm `src=` tên sách; `lab="TT"` (TRUYỀN THUYẾT) cho chuyện tương truyền; `lab="DN"` cho chi tiết tiểu thuyết. Phải tách bạch, không gắn nhãn SỬ THẬT cho đoạn hư cấu.
- Đồ họa: 3–4 bảng là đủ (một mốc thời gian hoặc số liệu, một trích dẫn sử, thẻ câu hỏi chọn phe, màn kết hẹn tập sau nếu bài có hẹn).
- `KEYS`: thêm các từ khóa nguy cơ/bí mật của tập để phụ đề tô vàng.
- 1 clip Shorts duy nhất (clip 1), **30–45 giây**: câu đầu là nghịch lý hoặc nguy cơ, có một bằng chứng lạ, kết ở một câu hỏi chưa giải; `head` 2 dòng IN HOA ngắn; thường là phần mở đầu "Sẽ ra sao nếu bạn…". Clip 9 (TikTok trọn tập) giữ như cũ.
- Bitrate bản ngang do dung.sh tự tính (tập 4–5 phút ra khoảng 2,2–2,5 Mbps, file dưới 95MB). Clip dọc 2 Mbps.
- `XONG.txt`: thêm tiêu đề gợi ý dạng "Sẽ ra sao nếu bạn…? + tên sự kiện/nhân vật" cho bản đầy đủ và cho clip Shorts_1, và ghi nhắc: "Vai 'bạn' là hư cấu – cần ghi rõ trong mô tả khi đăng."

## CHUẨN TỪ 19/12/2026 (áp dụng mọi tập, kể cả khuôn cũ)
- Thư mục `video/` gồm **đúng 3 file**: `<TenTap>.mp4` (ngang), `<TenTap>_TikTok_Doc.mp4` (dọc trọn tập), `<TenTap>_Shorts_1.mp4` (1 clip hook 30–45 giây). dung.sh đã chỉ dựng clip 1 và 9.
- Chuyển động chậm rãi, không lia nhanh gây chóng mặt: imgpack đã giảm zoom/pan (bản ngang zoom 5%/shot, pan 4%; bản dọc mỗi shot chỉ trôi tối đa 5% bề ngang quanh vị trí chủ thể trong FOCUS). Không đặt mode pan cho các shot ngắn dưới 2 giây.
- Phụ đề chữ lớn, viền đen, từ khóa tô vàng (KEYS) như cũ.
- Lịch đăng: mỗi ngày 1 video dài 20:00 và Shorts_1 lúc 11:30.

- Nhãn `lab="TH"` (TIỂU THUYẾT · THỦY HỬ) dùng cho các tập Thủy Hử: đoạn lấy từ tiểu thuyết gắn TH, đoạn "Sử chép" gắn ST. Tập Lý Quỳ: vai "bạn" là chính Lý Quỳ (nhân vật tiểu thuyết) theo ý Thưởng, nên các đoạn kể về bạn gắn TH thay cho HC.

## NGẮT NGHỈ VÀ HIỆU ỨNG ÂM THANH (Thưởng yêu cầu 19/12/2026, áp dụng mọi tập từ nay)
dung.sh tự chạy `ngat_nghi.py` rồi `tron_am.py` trước khi dựng hình. Khi viết plan.py, thêm:
- Ít khoảng nghỉ thôi (Thưởng chốt 19/12): chỉ nghỉ ở **chỗ chuyển đoạn** và **vài chỗ gay cấn**. Muse đã tự ngừng theo `03_HUONG_DAN_GIONG_DOC.txt` (dòng trống = chuyển đoạn, dấu "…" = ngừng gay cấn). Công cụ chỉ **bù cho đủ**, không cộng dồn: khoảng lặng thực tế = max(khoảng lặng sẵn có, mục tiêu).
- `PAUSE_PARA = 0.9`: mục tiêu khoảng lặng khi chuyển đoạn (mặc định 0,9 giây).
- `PAUSE = {chỉ_số_câu: giây}`: chỉ dùng cho **tối đa 2–3 chỗ** gay cấn nhất nếu nghe thấy Muse ngừng chưa đủ, mục tiêu 1,0–1,2 giây. Thường để trống.
- `NEN`: nền âm thanh rất nhỏ chạy suốt bài, tự hạ thêm khi đang đọc. Chọn theo bối cảnh: "nen_toi" (u ám, mặc định), "gio" (núi, đồng hoang), "chien" (chiến trường), "song" (biển, sông). `NEN_DB = -27` (đừng to hơn -24).
- `SFX = [(chỉ_số_câu, lệch_giây, "tên", dB)]`: 5–8 điểm nhấn cho cả tập, đặt đúng khoảnh khắc trong lời đọc. Có sẵn: whoosh (chuyển cảnh, lật), impact (cú sốc), trong / trong_tran (trống trận), tim (hồi hộp), sam (sấm, giông bão), kim_loai (binh khí chạm nhau), chuong (chuông chùa, kết buồn). Âm lượng -14 đến -20 dB (nhỏ, dưới giọng đọc). Tự động có thêm một "impact" -12 dB ở giây 0 cho hook (`SFX_HOOK = False` để tắt).
- Chỉ số câu dùng theo danh sách mà chuan_bi.sh in ra (số thứ tự KHÔNG đổi sau khi ngắt nghỉ).
- Nếu cần dựng lại, các bước đều tính từ bản gốc `sents_goc.json` / `audio_goc.mp3`, không bị cộng dồn khoảng lặng.

## GHI CHÚ NGOẶC VUÔNG TRONG BÀI ĐỌC (cùng quy ước kênh truyện ma, từ 19/12/2026)
- Bài đọc có thể chứa ghi chú như `[Im lặng 1 giây]`, `[Tiếng trống trận]`, `[Tiếng tim đập]`. Muse KHÔNG đọc các ghi chú này.
- chuan_bi.sh tự chạy `tach_ghi_chu.py`: bỏ ghi chú khỏi script.txt (để căn phụ đề đúng) và ghi `ghi_chu.json` (ghi chú gắn với câu đứng ngay sau nó).
- ngat_nghi.py tự lấy `[Im lặng N giây]` làm khoảng lặng trước câu đó; tron_am.py tự đặt tiếng động ([Tiếng trống…], [Tiếng sấm…], [Tiếng tim…], [Tiếng búa/đao/kiếm…], [Tiếng chuông…], [Tiếng gió…], [Tiếng ầm/đổ…]) ở đầu câu đó, nhỏ dưới giọng đọc. Có ghi chú rồi thì không cần đặt thêm PAUSE/SFX trong plan.py, chỉ chọn `NEN`.
- Nếu `tach_ghi_chu.py` báo có ghi chú "không nhận ra", xem `ghi_chu.json` và tự thêm vào `SFX` trong plan.py cho đúng.

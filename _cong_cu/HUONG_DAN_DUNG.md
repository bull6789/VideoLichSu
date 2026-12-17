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
- `CLIPS`: 1, 2, 3 là ba clip dọc 25–60 giây, cắt đúng ranh giới câu, chọn đoạn gây tò mò nhất; clip 1 thường là phần mở đầu. `head` là 2 dòng chữ IN HOA ngắn. Clip 9 là bản TikTok trọn tập: `dict(a=0.0, b=T+2.3, head=..., cta=False, vb="auto", suffix="TikTok_Doc")`, với T lấy trong sents.json.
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

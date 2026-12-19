# Quy trình kho VideoLichSu – kênh Hồ Sơ Lịch Sử

Kho này chỉ dùng cho kênh **Hồ Sơ Lịch Sử**. Video truyện ma (Tạp Hóa Âm Phủ) để ở kho **VideoMa**, không bao giờ để lẫn.

## Thứ tự công việc

1. **Thưởng** đưa ý tưởng, **Muse** viết truyện.
2. **Thưởng** mang truyện sang **Claude** để sửa và soát sử, rồi duyệt bản cuối.
3. **Claude** tạo thư mục tập `<TenTap>/` và đẩy lên:
   - `01_BAN_DOC.txt`: bài đọc đã duyệt. Muse đọc thành âm thanh theo đúng bài này, không thêm bớt câu.
   - `02_PROMPT_ANH.txt`: thẻ nhân vật và prompt ảnh cảnh. Ảnh bìa do Muse tự làm.
   - `03_HUONG_DAN_GIONG_DOC.txt` (nếu có): cách ngắt nghỉ khi đọc. Dòng trống giữa hai đoạn = nghỉ khoảng 1 giây; dấu "…" = ngừng gay cấn 0,6–0,8 giây. Không đọc ký hiệu "…".
4. **Muse** tạo ảnh và âm thanh, rồi đẩy vào **cùng thư mục tập**:
   - `anh/`: mọi ảnh, đặt tên đúng mã trong prompt (ví dụ `LB_01.jpg` … `LB_27.jpg`, `CHAR_*.jpg`). Khung 16:9, nên dùng cỡ 1920x1080, không có chữ.
   - `am_thanh.mp3`: giọng đọc trọn tập.
   - **Đẩy cuối cùng** một file rỗng `SAN_SANG_DUNG.txt`, nghĩa là đã đủ ảnh và âm thanh, Claude có thể dựng.
5. **Claude** tự kiểm tra kho 4 tiếng một lần, vào 1:54, 5:54, 9:54, 13:54, 17:54 và 21:54 (giờ Việt Nam). Muốn đăng 20:00 cùng ngày thì đẩy đủ đồ trước 17:50. Thấy tập nào có `SAN_SANG_DUNG.txt` mà chưa có `XONG.txt` thì dựng video và đẩy vào `<TenTap>/video/` **đúng 3 file**:
   - `<TenTap>.mp4`: bản ngang 1920x1080 cho YouTube và Facebook, dưới 95MB.
   - `<TenTap>_Shorts_1.mp4`: **1 clip dọc duy nhất** 1080x1920, 30–45 giây, là đoạn hook mạnh nhất, mở đầu bằng nghịch lý/câu hỏi để dẫn người xem vào bản đầy đủ (YouTube Shorts, Facebook Reels).
   - `<TenTap>_TikTok_Doc.mp4`: bản dọc trọn tập cho TikTok, dưới 95MB.
   - Cuối cùng đẩy `XONG.txt` (tiêu đề gợi ý cho bản đầy đủ và clip Shorts_1). Không dựng Shorts_2, Shorts_3 nữa (từ 19/12/2026).
6. **Muse** lấy video trong `video/` về, tự viết tiêu đề, nội dung đăng, hashtag, bình luận ghim và đăng lên các nền tảng. **Lịch đăng từ 19/12/2026: mỗi ngày 1 video dài lúc 20:00 và 1 video ngắn mồi dẫn (Shorts_1) lúc 11:30.** Đăng xong thì **Muse tự xóa video** khỏi kho. Claude không xóa gì trong kho.

## Khuôn ngôi thứ hai (từ các tập viết sau 19/12/2026)
- Tập chính dài khoảng 4–5 phút (khoảng 800–1.000 từ), mở đầu "Sẽ ra sao nếu bạn là…". Vai "bạn" là **hư cấu**, phải ghi rõ trong mô tả khi đăng; chi tiết sử thật được đánh dấu "Sử chép…", và trên hình có nhãn SỬ THẬT / HƯ CẤU / TRUYỀN THUYẾT.
- Mỗi tập khoảng **15–18 ảnh**. Ảnh số 01 luôn là nhân vật "bạn" ở tiền cảnh, vẻ mặt lo lắng, bối cảnh sự kiện phía sau, để làm khung mở đầu và bìa.
- Giọng đọc vẫn giọng 3, tốc độ 95, đọc nguyên văn `01_BAN_DOC.txt`.
- Bìa do Muse làm: phong cách ảnh thật/điện ảnh, thêm 2 chữ mệnh lệnh/cảnh báo thật lớn (kiểu "ĐỪNG NUỐT!").
- Clip Shorts_1 dài 30–45 giây. `XONG.txt` có tiêu đề gợi ý dạng "Sẽ ra sao nếu bạn…?".
- Các tập viết trước ngày này giữ nguyên khuôn cũ.

## Lưu ý
- Mọi thứ nằm trên nhánh `main`, mỗi tập một thư mục.
- Không bao giờ đưa mật khẩu, mã truy cập hay file riêng tư lên kho.
- Công cụ dựng video nằm trong `_cong_cu/`. Đừng sửa hay xóa thư mục này.

Cập nhật tối 02/01/2027 theo chốt format mới của Thưởng: clip short đoạn hay nhất đăng trưa 11:30, bản đầy đủ đăng tối 20:00 cùng ngày.

# Quy trình kho VideoLichSu – kênh Hồ Sơ Lịch Sử

Kho này chỉ dùng cho kênh **Hồ Sơ Lịch Sử**. Video truyện ma (Tạp Hóa Âm Phủ) để ở kho **VideoMa**, không bao giờ để lẫn.

## Thứ tự công việc

1. **Thưởng** đưa ý tưởng, **Muse** viết truyện.
2. **Thưởng** mang truyện sang **Claude** để sửa và soát sử, rồi duyệt bản cuối.
3. **Claude** tạo thư mục tập `<TenTap>/` và đẩy lên:
   - `01_BAN_DOC.txt`: bài đọc đã duyệt. Muse đọc thành âm thanh theo đúng bài này, không thêm bớt câu.
   - `02_PROMPT_ANH.txt`: thẻ nhân vật và prompt ảnh cảnh. Ảnh bìa do Muse tự làm.
   - `03_HUONG_DAN_GIONG_DOC.txt` (nếu có): cách ngắt nghỉ khi đọc. Dòng trống giữa hai đoạn = nghỉ khoảng 1 giây; dấu "." = ngừng gay cấn 0,6–0,8 giây. Không đọc ký hiệu ".".
4. **Muse** tạo ảnh và âm thanh, rồi đẩy vào **cùng thư mục tập**:
   - `anh/`: mọi ảnh, đặt tên đúng mã trong prompt (ví dụ `LB_01.jpg` … `LB_27.jpg`, `CHAR_*.jpg`). Khung 16:9, nên dùng cỡ 1920x1080, không có chữ.
   - `am_thanh.mp3`: giọng đọc trọn tập, giọng 3 tốc độ 95, một audio liền mạch, đầu lặng 0,5–1 giây.
   - **Đẩy cuối cùng** một file rỗng `SAN_SANG_DUNG.txt`, nghĩa là đã đủ ảnh và âm thanh, Claude có thể dựng.
5. **Claude** tự kiểm tra kho 4 tiếng một lần, vào 1:54, 5:54, 9:54, 13:54, 17:54 và 21:54 (giờ Việt Nam). Muốn đăng 20:00 ngày đăng thì đẩy đủ đồ trước 17:50. Thấy tập nào có `SAN_SANG_DUNG.txt` mà chưa có `XONG.txt` thì dựng video và đẩy vào `<TenTap>/video/`, **2 file video**:
   - `<TenTap>.mp4`: bản đầy đủ ngang 16:9 (1920x1080), dài 6–8 phút, dưới 95MB.
   - `<TenTap>_clip.mp4`: đúng 1 clip short 30–45 giây dọc 9:16, lấy đoạn hay nhất thành MỘT đoạn liền mạch từ audio đã duyệt, tuyệt đối không cắt ghép câu/cảnh rời rạc. Không có đoạn liền mạch đủ hook thì báo Muse viết kịch bản clip riêng đọc riêng, không ghép rời. Clip mở bằng nghịch lý, bằng chứng lạ, câu hỏi chưa giải, mời xem bản đầy đủ tối nay; không đọc tên tập.
   - Cuối cùng đẩy `XONG.txt` (tiêu đề gợi ý cho bản đầy đủ và clip, ghi rõ đoạn audio clip lấy từ giây nào tới giây nào). Nếu không dựng được thì đẩy `LOI_DUNG.txt` thay cho `XONG.txt`.
6. **Muse** lấy video trong `video/` về, tự viết tiêu đề, nội dung đăng, hashtag, bình luận ghim và đăng lên các nền tảng. **Lịch đăng thứ Hai/Tư/Sáu: clip short 11:30 đăng trước, bản đầy đủ ngang 20:00 cùng ngày đăng YouTube + Facebook + TikTok.** Tập đã hẹn 03–08/01/2027 giữ nguyên lịch; chỉ thêm clip khi cắt được đoạn liền mạch từ audio sẵn mà không trễ slot. Đăng xong thì **Muse tự xóa video** khỏi kho. Claude không xóa gì trong kho.

## Khuôn ngôi thứ hai (từ các tập viết sau 19/12/2026)

- Tập chính dài 6–8 phút, mở đầu "Sẽ ra sao nếu bạn là…". Vai "bạn" là **hư cấu**, phải ghi rõ trong mô tả khi đăng; chi tiết sử thật được đánh dấu "Sử chép…", và trên hình có nhãn SỬ THẬT / HƯ CẤU / TRUYỀN THUYẾT.
- Mỗi tập khoảng **15–18 ảnh**. Ảnh số 01 luôn là nhân vật "bạn" ở tiền cảnh, vẻ mặt lo lắng, bối cảnh sự kiện phía sau, để làm khung mở đầu và bìa.
- Giọng đọc vẫn giọng 3, tốc độ 95, một audio liền mạch, đầu lặng 0,5–1 giây, đọc nguyên văn `01_BAN_DOC.txt`.
- Bìa nằm trong khung đầu của chính video: khung đầu tiên là bìa đẹp, chữ to đọc được trên lưới điện thoại, không đen, không dải đỏ trên/dưới. Lưới Reels điện thoại lấy khung video, không trông vào hình thu nhỏ tùy chỉnh. Bìa do Muse làm: phong cách ảnh thật/điện ảnh, thêm 2 chữ mệnh lệnh/cảnh báo thật lớn (kiểu "ĐỪNG NUỐT!").
- Nhạc nền căng thật nhỏ dưới lời, đang thử 14 ngày; hạ nhạc ở hook/cú lật; không nhạc bản quyền.
- `XONG.txt` có tiêu đề gợi ý dạng "Sẽ ra sao nếu bạn…?".
- Các tập viết trước ngày này giữ nguyên khuôn cũ.

## Lưu ý

- Mọi thứ nằm trên nhánh `main`, mỗi tập một thư mục.
- Không bao giờ đưa mật khẩu, mã truy cập hay file riêng tư lên kho.
- Công cụ dựng video nằm trong `_cong_cu/`. Đừng sửa hay xóa thư mục này.

# Quy trình kho VideoLichSu – kênh Hồ Sơ Lịch Sử

Kho này chỉ dùng cho kênh **Hồ Sơ Lịch Sử**. Video truyện ma (Tạp Hóa Âm Phủ) để ở kho **VideoMa**, không bao giờ để lẫn.

## Thứ tự công việc

1. **Thưởng** đưa ý tưởng, **Muse** viết truyện.
2. **Thưởng** mang truyện sang **Claude** để sửa và soát sử, rồi duyệt bản cuối.
3. **Claude** tạo thư mục tập `<TenTap>/` và đẩy lên:
   - `01_BAN_DOC.txt`: bài đọc đã duyệt. Muse đọc thành âm thanh theo đúng bài này, không thêm bớt câu.
   - `02_PROMPT_ANH.txt`: thẻ nhân vật và prompt ảnh cảnh. Ảnh bìa do Muse tự làm.
4. **Muse** tạo ảnh và âm thanh, rồi đẩy vào **cùng thư mục tập**:
   - `anh/`: mọi ảnh, đặt tên đúng mã trong prompt (ví dụ `LB_01.jpg` … `LB_27.jpg`, `CHAR_*.jpg`). Khung 16:9, nên dùng cỡ 1920x1080, không có chữ.
   - `am_thanh.mp3`: giọng đọc trọn tập.
   - **Đẩy cuối cùng** một file rỗng `SAN_SANG_DUNG.txt`, nghĩa là đã đủ ảnh và âm thanh, Claude có thể dựng.
5. **Claude** tự kiểm tra kho 3 lần mỗi ngày, khoảng 8h sáng, 14h chiều và 20h tối (giờ Việt Nam). Muốn đăng 20:00 cùng ngày thì đẩy đủ đồ trước 13h50. Thấy tập nào có `SAN_SANG_DUNG.txt` mà chưa có `XONG.txt` thì dựng video và đẩy vào `<TenTap>/video/`:
   - `<TenTap>.mp4`: bản ngang 1920x1080 cho YouTube và Facebook, dưới 95MB.
   - `<TenTap>_Shorts_1.mp4`, `_Shorts_2.mp4`, `_Shorts_3.mp4`: 3 clip dọc 1080x1920 cho YouTube Shorts và Facebook Reels.
   - `<TenTap>_TikTok_Doc.mp4`: bản dọc trọn tập cho TikTok, dưới 95MB.
   - Cuối cùng đẩy `XONG.txt` (có ghi nội dung từng clip).
6. **Muse** lấy video trong `video/` về, tự viết tiêu đề, nội dung đăng, hashtag, bình luận ghim và đăng lên các nền tảng. Đăng xong thì **Muse tự xóa video** khỏi kho. Claude không xóa gì trong kho.

## Lưu ý
- Mọi thứ nằm trên nhánh `main`, mỗi tập một thư mục.
- Không bao giờ đưa mật khẩu, mã truy cập hay file riêng tư lên kho.
- Công cụ dựng video nằm trong `_cong_cu/`. Đừng sửa hay xóa thư mục này.

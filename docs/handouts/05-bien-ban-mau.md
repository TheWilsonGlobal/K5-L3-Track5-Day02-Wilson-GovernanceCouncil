# Handout 05 · Biên bản mẫu: bản tốt và bản yếu

Hai biên bản dưới đây ghi **cùng một quyết định**, nhỏ hơn MKT-07, để bạn thấy một biên bản đạt trông thế nào trước khi vào phiên. Mẫu điền cho nhóm: [`capstone/quyet-dinh/_mau.md`](../../capstone/quyet-dinh/_mau.md).

## Bản tốt

- Hồ sơ: Chuẩn hoá số điện thoại sai định dạng về E.164
- Tầng: Steward
- Kết quả: Chấp thuận có điều kiện
- Quyết định: Chuẩn hoá các số điện thoại sai định dạng trong bảng dữ liệu chuyến đi về E.164.
- A (người ký, một chức danh): Steward dữ liệu chuyến đi
- C: Trưởng Data Engineering
- I: Trưởng khối Vận hành, văn phòng governance
- Ngày xem lại: 15/1/2027

**Vì sao ở tầng này.** Việc này làm theo một quy tắc định dạng đã được ban hành; chỉ một owner liên quan; dữ liệu không rời công ty; không cần ngân sách; không tạo rủi ro pháp lý mới. Không có tín hiệu leo thang nào.

**Điều kiện.**
1. Sao lưu trước khi sửa; khôi phục được trong 7 ngày.
2. Số không chuẩn hoá được thì gắn cờ, không xoá.
3. Tỷ lệ số sai định dạng dưới 1% sau 2 tuần; steward báo con số trong họp hội đồng tháng.

## Bản yếu

- Hồ sơ: Chuẩn hoá số điện thoại sai định dạng về E.164
- Tầng: Hội đồng
- Kết quả: Chấp thuận có điều kiện
- A: Hội đồng dữ liệu
- C: DPO
- Điều kiện: theo dõi sát, đảm bảo chất lượng
- Ngày xem lại: khi cần

## Việc của nhóm (2 phút)

So bản yếu với bản tốt, với [trang tự kiểm](../lab/lab-ngay-2.html) và với [Rubric](../../RUBRIC.md). Gạch dưới từng chỗ bản yếu không đạt và ghi một dòng vì sao. Giảng viên chữa trên lớp.

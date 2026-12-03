# Chính sách sử dụng và bảo vệ dữ liệu chuyến đi (`chuyen_di`)

> Ví dụ hư cấu ở CaseCo (Bài về nhà trước Ngày 3 — `capstone/chinh-sach/`).

- **Tầng quy tắc:** Chính sách (*điều gì phải đúng, ai chịu trách nhiệm*)
- **Ai soạn thảo:** Hội đồng dữ liệu CaseCo (Chủ tịch hội đồng điều phối cùng DPO và Trưởng khối Vận hành)
- **Ai phê duyệt (ban hành):** Tổng giám đốc (Ban chỉ đạo dữ liệu)
- **Ai thi hành:**
  - **Trưởng khối Vận hành** (Owner bảng `chuyen_di`): chịu trách nhiệm giải trình về mục đích sử dụng và quyền truy cập.
  - **Data Steward Khối Vận hành:** kiểm tra yêu cầu cấp quyền hằng tuần, rà soát ngoại lệ và nhật ký tuân thủ.
  - **Data Engineering** (Custodian): thiết lập view dẫn xuất tối thiểu, chặn truy cập bảng thô và lưu nhật ký truy vấn.
  - **DPO (nhân sự bảo vệ dữ liệu cá nhân):** giám sát tuân thủ Luật 91/2025/QH15 và thẩm định DPIA.

## 1. Phạm vi áp dụng

Áp dụng cho toàn bộ dữ liệu trong bảng `chuyen_di` (mã chuyến, thông tin hành khách, tài xế, số điện thoại, điểm đón/trả, thời gian, giá cước) và mọi bảng/view dẫn xuất có chứa dữ liệu cá nhân của hành khách hoặc tài xế tại CaseCo.

## 2. Quy định bắt buộc

1. **Truy cập theo mục đích và tối thiểu hóa dữ liệu:** Nhân sự nội bộ (CSKH, Marketing, Phân tích kinh doanh) chỉ được xem trường dữ liệu tối thiểu phục vụ công việc đã phê duyệt, qua view dẫn xuất do Data Engineering cấp; mọi lượt xem bản ghi chi tiết có SĐT hoặc vị trí phải gắn mã phiếu hỗ trợ/khiếu nại hoặc mã quyết định hợp lệ.
2. **Dùng dữ liệu cho truyền thông nội bộ (SMS/khuyến mãi):** Phải có sự đồng ý tự nguyện (opt-in) và tùy chọn từ chối (opt-out) theo Điều 9 khoản 2 và Điều 31 khoản 3 điểm b Luật 91/2025/QH15; thực hiện DPIA trước khi triển khai theo Điều 21 khoản 1.
3. **Nghiêm cấm mua bán và chia sẻ trái phép ra bên ngoài:** Cấm tuyệt đối mọi hành vi trích xuất, trao đổi, bán danh sách hành khách/tài xế cho bên thứ ba dưới mọi hình thức trả phí theo đầu người (Điều 7 khoản 6 Luật 91/2025/QH15). Mọi chia sẻ ra ngoài phải có quyết định chấp thuận của Hội đồng dữ liệu, hợp đồng pháp lý, DPIA hoàn tất và sự đồng ý tách riêng của chủ thể dữ liệu (Điều 15 khoản 2 điểm b).
4. **Không tự ý sửa dữ liệu gốc khi phát hiện sai:** Lỗi dữ liệu phải được ghi nhận, khoanh vùng và xử lý tại nguồn theo quy trình; không chỉnh sửa thủ công bảng nguồn để làm đẹp báo cáo.

## 3. Đo tuân thủ bằng gì

| Chỉ số đo tuân thủ | Ngưỡng đạt | Tần suất & Người đọc | Hành động khi vượt ngưỡng |
|---|---|---|---|
| Tỷ lệ lượt xem bảng `chuyen_di` chi tiết không gắn mã phiếu/quyết định hợp lệ | `0%` mỗi tháng | Hằng tháng (ngày 05) · Trưởng khối Vận hành & DPO | Data Engineering khóa quyền tài khoản vi phạm trong 2 giờ; DPO trích xuất nhật ký 30 ngày báo cáo Trưởng khối Vận hành |
| Tỷ lệ SĐT dùng trong chiến dịch SMS nội bộ có bản ghi opt-in hợp lệ | `100%` trước mỗi lần gửi | Trước mỗi chiến dịch & rà soát hằng tuần · Steward & DPO | Tạm dừng luồng gửi ngay lập tức; lọc bỏ 100% SĐT chưa có opt-in trước khi mở lại |
| Số bản ghi dữ liệu cá nhân truyền ra bên thứ ba khi thiếu mã đồng ý tách riêng và DPIA | `0` bản ghi | Hằng ngày (tự động) · DPO & Chủ tịch hội đồng dữ liệu | Chặn luồng xuất dữ liệu và mở sự cố mức 1 báo Tổng giám đốc trong vòng 4 giờ |

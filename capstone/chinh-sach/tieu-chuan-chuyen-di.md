# Tiêu chuẩn kỹ thuật dữ liệu chuyến đi (`chuyen_di`)

> Ví dụ hư cấu ở CaseCo (Bài về nhà trước Ngày 3 — `capstone/chinh-sach/`).

- **Tầng quy tắc:** Tiêu chuẩn (*cụ thể, đo được*)
- **Ai phê duyệt:** Chủ tịch hội đồng dữ liệu (thay mặt Hội đồng dữ liệu)
- **Ai thi hành:**
  - **Data Steward Khối Vận hành:** giữ tiêu chuẩn, theo dõi tỷ lệ lỗi hằng ngày và đề xuất điều chỉnh ngưỡng trình Owner/Hội đồng.
  - **Data Engineering** (Custodian): cài đặt kiểm tra tự động trong pipeline lúc `06:00` hằng ngày, cách ly/cảnh báo các dòng vi phạm.
  - **Đội Ứng dụng đặt xe** (bên sinh dữ liệu): thực thi kiểm tra định dạng tại tầng ứng dụng trước khi ghi vào kho.

## 1. Quy chuẩn định dạng và miền giá trị

| Trường | Tiêu chuẩn bắt buộc | Quy tắc cụ thể |
|---|---|---|
| `chuyen_id` | Duy nhất, không trống | Mỗi mã chuyến xuất hiện đúng 1 lần trong bảng `chuyen_di` (`COUNT(DISTINCT chuyen_id) = COUNT(*)`). |
| `dat_luc`, `ket_thuc_luc` | Thời gian `UTC+7`, ISO 8601 | Lưu định dạng `YYYY-MM-DD HH:MM` theo giờ Việt Nam; `ket_thuc_luc` không nhỏ hơn `dat_luc` và không lớn hơn thời điểm trích dữ liệu. |
| `kenh` | Danh sách cố định | Chỉ nhận một trong ba giá trị chuẩn: `ung_dung`, `doi_tac`, `doanh_nghiep`. |
| `trang_thai` | Danh sách cố định | Chỉ nhận `hoan_thanh` hoặc `huy` (không dùng khoảng trắng hay biến thể viết hoa/thường). |
| `gia_cuoc_vnd` | Số nguyên bằng `VND` | Đơn vị luôn là đồng Việt Nam (`VND`), giá trị `>= 0` (chuyến `hoan_thanh` có `gia_cuoc_vnd >= 5.000`, trừ giá `0` có mã khuyến mãi hợp lệ như `FREE100`). |
| `tai_xe_id` | Chuẩn mã định danh | Dạng `TX` + 4 chữ số (`TX[0-9]{4}`); không phát sinh mã trùng hậu tố `-B`; bắt buộc có khi `trang_thai = 'hoan_thanh'`. |
| `sdt` (hành khách/tài xế) | Chuẩn quốc tế E.164 | Bắt đầu bằng `+84` (Việt Nam), đủ độ dài hợp lệ, không chứa khoảng trắng hoặc ký tự đặc biệt khi chuẩn hóa gửi SMS. |

## 2. Đo tuân thủ bằng gì

| Chỉ số đo tuân thủ | Ngưỡng đạt | Tần suất & Người đọc | Hành động khi vi phạm |
|---|---|---|---|
| Tỷ lệ bản ghi có `gia_cuoc_vnd < 0` hoặc trùng `chuyen_id` | `0%` mỗi ngày | Hằng ngày lúc `06:00` · Data Steward Khối Vận hành & Trưởng khối Tài chính | Chặn bước tổng hợp doanh thu, mở sự cố mức 1 và báo Owner trong vòng 4 giờ |
| Tỷ lệ bản ghi `chuyen_di` đạt chuẩn `kenh`, `trang_thai`, `dat_luc`/`ket_thuc_luc` và `tai_xe_id` | `≥ 99,5%` mỗi ngày | Hằng ngày lúc `06:00` · Data Steward Khối Vận hành | Cách ly dòng sai định dạng để không lọt vào bảng staging, mở sự cố mức 2 (SLA 24 giờ) |
| Tỷ lệ bản ghi SĐT đạt chuẩn E.164 (`+84`) trước khi xuất danh sách truyền thông | `≥ 99,0%` mỗi lô | Trước mỗi chiến dịch · Data Steward Khối Vận hành & Marketing | Lọc bỏ SĐT sai định dạng khỏi lô gửi và chuyển Đội Ứng dụng bổ sung kiểm tra tại form nhập |

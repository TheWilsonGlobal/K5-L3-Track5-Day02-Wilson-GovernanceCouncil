# Ma trận RACI · CaseCo (Nhóm Wilson)

> **Quy tắc:** `R` Người thực hiện · `A` Người chịu trách nhiệm cuối cùng và ký (**đúng một chức danh trên mỗi dòng**, không ghi "Hội đồng") · `C` Hỏi ý kiến trước · `I` Báo sau · để trống nếu không liên quan.
>
> Gồm **5 quyết định cố định của Lab 2** và **3 quyết định nhóm tự xác định** cho CaseCo.

| # | Quyết định | TGĐ | CT HĐ | TK VH | TK TC | MKT | Steward | DPO | DE |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | Đổi hệ số cước theo tuyến *(Lab 2)* | | I | **A** | C | I | C | | R |
| 2 | Đổi đơn vị tiền hoặc cách tổng hợp doanh thu theo kênh *(Lab 2)* | I | **A** | C | C | C | R | | C |
| 3 | Dùng số điện thoại hành khách cho SMS khuyến mãi *(Lab 2)* | | I | **A** | | R | C | C | C |
| 4 | Chia sẻ dữ liệu chuyến đi cho đối tác ngoài *(Lab 2)* | I | **A** | C | | R | C | C | C |
| 5 | Mua công cụ catalog 2 tỷ đồng/năm *(Lab 2)* | **A** | R | I | C | I | C | C | C |
| 6 | Ban hành tiêu chuẩn chất lượng dữ liệu cấp công ty (ngưỡng lỗi, SLA làm sạch) *(Nhóm tự tìm)* | I | **A** | C | C | I | R | C | C |
| 7 | Cấp quyền xem dữ liệu hành trình chi tiết cho đội CSKH xử lý khiếu nại nội bộ *(Nhóm tự tìm)* | | I | **A** | | | C | C | R |
| 8 | Phê duyệt phân loại dữ liệu nhạy cảm và hồ sơ DPIA cho tính năng mới *(Nhóm tự tìm)* | I | **A** | C | | C | C | R | C |

## Giải nghĩa các quyết định nhóm tự tìm (6–8)

- **Quyết định 6 (Tầng Hội đồng dữ liệu · `A = Chủ tịch hội đồng dữ liệu`):** Tiêu chuẩn chất lượng dữ liệu cấp công ty áp dụng cho nhiều khối (chạm nhiều Owner) nên Hội đồng ban hành; Steward tổng hợp và soạn thảo (`R`), các Owner, DPO và Data Engineering góp ý (`C`).
- **Quyết định 7 (Tầng Owner · `A = Trưởng khối Vận hành`):** Chỉ sử dụng dữ liệu chuyến đi trong nội bộ để CSKH xử lý khiếu nại (không rời công ty, chạm 1 Owner), nên Trưởng khối Vận hành ký duyệt điều kiện gắn mã phiếu khiếu nại; Data Engineering thiết lập phân quyền và nhật ký (`R`), Steward và DPO rà soát (`C`).
- **Quyết định 8 (Tầng Hội đồng dữ liệu · `A = Chủ tịch hội đồng dữ liệu`):** Phân loại dữ liệu nhạy cảm và DPIA theo Luật 91/2025/QH15 & Nghị định 356/2025/NĐ-CP mang rủi ro pháp lý cao và tạo chuẩn chung toàn công ty; DPO trực tiếp lập hồ sơ (`R`), các khối liên quan và Data Engineering phối hợp (`C`).

**Chú thích chức danh:** `TGĐ` Tổng giám đốc · `CT HĐ` Chủ tịch hội đồng dữ liệu · `TK VH` Trưởng khối Vận hành · `TK TC` Trưởng khối Tài chính · `MKT` Trưởng Marketing · `Steward` Steward dữ liệu · `DPO` Nhân sự bảo vệ dữ liệu cá nhân · `DE` Trưởng Data Engineering.

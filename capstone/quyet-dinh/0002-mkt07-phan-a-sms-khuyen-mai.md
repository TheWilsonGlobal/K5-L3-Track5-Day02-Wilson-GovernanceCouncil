# Quyết định 0002 · MKT-07 Phần A · Gửi SMS khuyến mãi tuyến lặp lại

- Hồ sơ: MKT-07 · Phần A (dùng trong công ty)
- Ngày họp: 01/12/2026
- Tầng: owner
- Kết quả: Chấp thuận có điều kiện
- Quyết định: Cho phép khối Marketing sử dụng dữ liệu chuyến đi (điểm đón, điểm trả, giờ đi, số điện thoại) ở mức tối thiểu cần thiết để gửi SMS khuyến mãi cho hành khách đi tuyến lặp lại trong phạm vi nội bộ CaseCo từ 15/12/2026.
- A (người ký, một chức danh): Trưởng khối Vận hành
- C: DPO, Steward dữ liệu chuyến đi, Trưởng Data Engineering
- I: Trưởng khối Marketing, Chủ tịch hội đồng
- Căn cứ pháp lý: Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 — Điều 9 khoản 2 (sự đồng ý của chủ thể dữ liệu cá nhân chỉ có hiệu lực khi tự nguyện và biết rõ loại dữ liệu, mục đích xử lý, bên kiểm soát/xử lý, quyền và nghĩa vụ) và Điều 31 khoản 3 điểm b (tổ chức cung cấp nền tảng ứng dụng di động phải thông báo việc sử dụng dữ liệu vị trí cá nhân và cung cấp tùy chọn theo dõi cho người sử dụng). Lý do áp dụng: Marketing sử dụng số điện thoại và lịch sử điểm đón/điểm trả lặp lại của hành khách để thực hiện chiến dịch tiếp thị nội bộ.
- Ngày xem lại: 15/1/2027

## Vì sao ở tầng này

Quyết định này thuộc **tầng Owner** và do **Trưởng khối Vận hành** (Owner của bảng dữ liệu chuyến đi) ký duyệt dựa trên đối chiếu 4 tín hiệu leo thang:

1. **Chạm hơn một owner:** Không. Toàn bộ dữ liệu nguồn nằm trong bảng dữ liệu chuyến đi do một mình Trưởng khối Vận hành làm owner; khối Marketing chỉ đóng vai trò consumer xin cấp quyền sử dụng có giới hạn.
2. **Dữ liệu rời công ty:** Không. Dữ liệu chỉ được xử lý trong nội bộ CaseCo để phân nhóm tuyến lặp lại và gửi SMS khuyến mãi cho chính hành khách của CaseCo (không chuyển giao dữ liệu kinh doanh cho bên thứ ba độc lập).
3. **Rủi ro pháp lý:** Có yêu cầu tuân thủ về sự đồng ý và dữ liệu vị trí (Điều 9, Điều 31 Luật 91/2025/QH15), nhưng không thuộc hành vi bị nghiêm cấm (không mua bán dữ liệu) và có thể kiểm soát triệt để bằng điều kiện kỹ thuật – pháp lý của DPO trong phạm vi phê duyệt của Owner.
4. **Cần ngân sách hoặc đổi ưu tiên:** Không. Không phát sinh ngân sách mua công cụ mới và không làm thay đổi ưu tiên chiến lược của công ty.

Vì không có tín hiệu leo thang bắt buộc lên Hội đồng hoặc Ban chỉ đạo, Owner trực tiếp quyết định và ghi sổ quyết định để tránh dồn việc lên tầng trên.

## Điều kiện

1. **Cơ chế đồng ý (opt-in/opt-out):** Trước ngày **12/12/2026**, **DPO** phối hợp **Trưởng khối Marketing** rà soát thông báo và kích hoạt cơ chế đồng ý nhận tin khuyến mãi (opt-in) kèm cú pháp từ chối (opt-out) trong mọi SMS; **100%** số điện thoại trong danh sách gửi phải có bản ghi đồng ý hợp lệ (0 tin nhắn gửi tới khách chưa đồng ý hoặc đã từ chối).
2. **Giới hạn dữ liệu và tần suất:** Trước ngày **13/12/2026**, **Trưởng Data Engineering** tạo bảng/view dẫn xuất chỉ gồm mã khách, tuyến lặp lại và số điện thoại đã lọc opt-out (không cấp quyền truy cập bảng chuyến đi thô cho Marketing). **Steward dữ liệu chuyến đi** kiểm tra hằng tuần để đảm bảo tần suất **<= 2 SMS/khách/tháng** và tỷ lệ khiếu nại hoặc hủy nhận tin **< 1%** mỗi tuần; nếu vượt ngưỡng 1%, quyền truy cập bảng dẫn xuất tự động tạm dừng.
3. **Đánh giá tuân thủ trước vận hành:** Trước ngày **14/12/2026**, **DPO** xác nhận bằng văn bản phạm vi dữ liệu vị trí/tuyến lặp lại đáp ứng Điều 31 khoản 3 điểm b và hoàn tất hồ sơ đánh giá tác động xử lý dữ liệu cá nhân (DPIA) theo Điều 21 khoản 1 (CaseCo có khoảng 350 nhân sự và xử lý dữ liệu của số lượng lớn chủ thể qua ứng dụng đặt xe nên không thuộc ngoại lệ doanh nghiệp nhỏ theo Điều 38 khoản 2–3), báo cáo kết quả tổng hợp vào kỳ xem lại **15/1/2027**.

## Bối cảnh

- **Người đề xuất:** Trưởng khối Marketing đề xuất MKT-07 Phần A nhằm tăng 10% chuyến đi lặp lại trong quý I/2027, mong muốn triển khai từ 15/12/2026.
- **Ý kiến trong phiên:**
  - **Trưởng khối Marketing:** Nhấn mạnh nhu cầu tiếp cận nhóm khách đi tuyến cố định (nhà – công ty) bằng ưu đãi SMS để giữ chân khách hàng.
  - **Trưởng khối Vận hành (Owner):** Sẵn sàng chia sẻ dữ liệu chuyến đi nội bộ nếu không làm lộ dữ liệu chi tiết hành trình thô và có ngưỡng chặn làm phiền khách hàng.
  - **DPO:** Lưu ý số điện thoại và điểm đón/điểm trả lặp lại gắn với dữ liệu vị trí cá nhân theo Điều 31 Luật 91/2025/QH15, bắt buộc phải có sự đồng ý tự nguyện, rõ mục đích theo Điều 9 khoản 2 và cơ chế rút lại đồng ý tức thời.
  - **Steward dữ liệu chuyến đi & Trưởng Data Engineering:** Đề xuất tách view dữ liệu tổng hợp theo tuyến thay vì mở toàn bộ bảng gốc để giảm bề mặt rủi ro.
  - **Chủ tịch hội đồng:** Xác nhận đề xuất không chạm tín hiệu leo thang ra ngoài hay đa owner, trả quyền ký về đúng tầng Owner là Trưởng khối Vận hành.

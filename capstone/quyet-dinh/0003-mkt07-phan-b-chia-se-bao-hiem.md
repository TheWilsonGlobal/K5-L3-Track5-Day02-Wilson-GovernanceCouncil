# Quyết định 0003 · MKT-07 Phần B · Chia sẻ dữ liệu khách đi sân bay cho đối tác bảo hiểm

- Hồ sơ: MKT-07 · Phần B (đưa dữ liệu ra ngoài)
- Ngày họp: 01/12/2026
- Tầng: hội đồng
- Kết quả: Từ chối
- Quyết định: Từ chối đề xuất MKT-07 Phần B về việc trích xuất và gửi tên, số điện thoại, ngày đón sân bay của hành khách đi sân bay >= 2 lần/tháng cho đối tác bảo hiểm du lịch để nhận 15.000 đồng/khách.
- A (người ký, một chức danh): Chủ tịch hội đồng
- C: DPO, Trưởng khối Vận hành, Steward dữ liệu chuyến đi, Trưởng Data Engineering
- I: Trưởng khối Marketing, Tổng giám đốc (CEO)
- Căn cứ pháp lý: Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 — (1) **Điều 7 khoản 6** nghiêm cấm hành vi *"Mua, bán dữ liệu cá nhân, trừ trường hợp luật có quy định khác"*; việc đối tác bảo hiểm trả 15.000 đồng cho mỗi khách hàng trong danh sách mang bản chất bán dữ liệu cá nhân thu lợi theo đầu người nên bị cấm trực tiếp. (2) **Điều 15 khoản 2 điểm b** chỉ cho phép cung cấp dữ liệu cá nhân cho tổ chức, cá nhân khác khi được chủ thể dữ liệu cá nhân đồng ý (trừ trường hợp luật quy định khác), và **Điều 9 khoản 2** yêu cầu sự đồng ý phải tự nguyện, biết rõ loại dữ liệu, mục đích và bên nhận. (3) **Điều 21 khoản 1** yêu cầu lập, lưu trữ hồ sơ đánh giá tác động xử lý dữ liệu cá nhân (DPIA) và gửi cơ quan chuyên trách trong 60 ngày kể từ ngày đầu tiên xử lý. (4) **Điều 31 khoản 3 điểm b** yêu cầu ngăn chặn việc thu thập dữ liệu vị trí cá nhân của tổ chức, cá nhân không liên quan. Ngoài ra, chưa xác định việc lịch sử chuyến đi sân bay lặp lại có thuộc danh mục dữ liệu cá nhân nhạy cảm theo **Nghị định 356/2025/NĐ-CP** hay không; DPO và Pháp chế sẽ đối chiếu toàn văn danh mục trước khi xem xét mọi phương án thay thế.
- Ngày xem lại: 15/1/2027

## Vì sao ở tầng này

Quyết định này bắt buộc leo thang lên **tầng Hội đồng dữ liệu** và do **Chủ tịch hội đồng** ký dựa trên 4 tín hiệu leo thang:

1. **Dữ liệu rời công ty:** Có. Đề xuất chuyển giao trực tiếp tên, số điện thoại và ngày đón sân bay của khách hàng sang cho một bên thứ ba độc lập (đối tác bảo hiểm du lịch). Theo quy chế CaseCo, mọi hoạt động chia sẻ dữ liệu ra ngoài công ty đều thuộc thẩm quyền của Hội đồng dữ liệu.
2. **Rủi ro pháp lý:** Có, ở mức nghiêm trọng. Mô hình nhận 15.000 đồng/khách vi phạm điều cấm mua, bán dữ liệu cá nhân tại Điều 7 khoản 6 Luật 91/2025/QH15 (có thể bị xử phạt hành chính tối đa 10 lần khoản thu theo Điều 8 khoản 3, tối thiểu không thấp hơn khung 03 tỷ đồng tại Điều 8 khoản 5 đối với tổ chức — đối chiếu trực tiếp Công báo số 971 + 972 ngày 24/7/2025), đồng thời thiếu sự đồng ý tách riêng theo Điều 9, Điều 15 và thiếu DPIA theo Điều 21.
3. **Chạm hơn một owner:** Có. Ảnh hưởng đồng thời tới dữ liệu chuyến đi (Khối Vận hành), dữ liệu định danh khách hàng (tên, số điện thoại) và trách nhiệm pháp lý chung của doanh nghiệp.
4. **Cần ngân sách hoặc đổi ưu tiên:** Không xin ngân sách, nhưng tạo ra mô hình doanh thu trái pháp luật làm thay đổi khẩu vị rủi ro của công ty.

## Điều kiện

Để mở lại hồ sơ dưới một phương án hợp pháp mới (không phải mô hình bán danh sách), nhóm đề xuất phải đáp ứng đủ 3 điều kiện sau:

1. **Loại bỏ cơ chế mua, bán dữ liệu:** Trước ngày **20/12/2026**, **Trưởng khối Marketing** phối hợp **Pháp chế** hủy bỏ hoàn toàn điều khoản trả **15.000 đồng/khách** theo danh sách; chỉ được đề xuất lại theo mô hình khách hàng tự chủ động đăng ký/chọn nhận tư vấn bảo hiểm (ví dụ liên kết giới thiệu hoặc nút đăng ký chủ động trong ứng dụng với 0 dữ liệu chuyển trước khi khách bấm đồng ý).
2. **Hoàn tất thẩm định pháp lý và DPIA:** Trước ngày **05/01/2027**, **DPO** hoàn tất đối chiếu **Nghị định 356/2025/NĐ-CP** để xác định phân loại dữ liệu lịch sử chuyến đi sân bay (cơ bản hay nhạy cảm), lập xong hồ sơ **Đánh giá tác động xử lý dữ liệu cá nhân (DPIA)** theo Điều 21 khoản 1 Luật 91/2025/QH15 (đạt **100%** hạng mục bắt buộc) và thiết kế màn hình xin đồng ý tách riêng theo Điều 9 khoản 2, Điều 15 khoản 2 điểm b.
3. **Kiểm soát hợp đồng và kỹ thuật xuất dữ liệu:** Trước ngày **15/1/2027**, **Trưởng khối Vận hành** và **Trưởng Data Engineering** chỉ thiết lập luồng tích hợp khi đã có hợp đồng đối tác được Pháp chế ký duyệt, đảm bảo **0 bản ghi** được truyền ra ngoài nếu thiếu mã xác nhận đồng ý hợp lệ của từng khách hàng.

## Bối cảnh

- **Người đề xuất:** Trưởng khối Marketing trình bày phương án MKT-07 Phần B nhằm tạo nguồn thu bổ sung 15.000 đồng cho mỗi khách đi sân bay từ 2 lần/tháng khi gửi danh sách cho đối tác bảo hiểm du lịch.
- **Ý kiến trong phiên:**
  - **DPO:** Phản đối ngay mô hình trả tiền theo đầu khách vì vi phạm trực tiếp Điều 7 khoản 6 Luật 91/2025/QH15 (cấm mua, bán dữ liệu cá nhân), đồng thời chỉ ra việc thiếu cơ sở đồng ý riêng cho bên thứ ba (Điều 9, Điều 15) và chưa có DPIA (Điều 21).
  - **Trưởng khối Vận hành (Owner):** Từ chối mở bảng chuyến đi để xuất danh sách ra ngoài khi chưa có phê duyệt của Hội đồng dữ liệu và xác nhận hợp pháp từ Pháp chế/DPO.
  - **Steward dữ liệu chuyến đi & Trưởng Data Engineering:** Xác nhận hệ thống hiện chưa có cơ chế gắn cờ đồng ý chia sẻ cho bên thứ ba và không có pipeline xuất dữ liệu an toàn cho đối tác ngoài.
  - **Chủ tịch hội đồng:** Kết luận từ chối đề xuất MKT-07 Phần B, ghi rõ điều kiện mở lại hồ sơ nếu Marketing chuyển sang mô hình khách hàng tự nguyện kết nối không mang tính mua bán dữ liệu.

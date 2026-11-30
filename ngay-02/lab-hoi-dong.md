# Lab Ngày 2 · Phiên hội đồng · Nhóm Wilson

- Ngày họp: 01/12/2026
- Hồ sơ: MKT-07

## Phân vai

> Ghi chú: Thực hiện theo hình thức nhóm cá nhân (solo) — học viên Phạm Ngọc Sơn (`TheWilsonGlobal`) đóng toàn bộ vai mô phỏng phiên hội đồng và đối chiếu lập luận theo từng thẻ vai trong hồ sơ CaseCo.

| Vai | Người giữ vai (tên GitHub) |
|---|---|
| Chủ tịch hội đồng | TheWilsonGlobal (Phạm Ngọc Sơn - mô phỏng) |
| Trưởng Marketing | TheWilsonGlobal (Phạm Ngọc Sơn - mô phỏng) |
| Trưởng khối Vận hành | TheWilsonGlobal (Phạm Ngọc Sơn - mô phỏng) |
| Steward dữ liệu chuyến đi | TheWilsonGlobal (Phạm Ngọc Sơn - mô phỏng) |
| DPO | TheWilsonGlobal (Phạm Ngọc Sơn - mô phỏng) |
| Trưởng Data Engineering | TheWilsonGlobal (Phạm Ngọc Sơn - mô phỏng) |
| Quan sát viên | TheWilsonGlobal (Phạm Ngọc Sơn - mô phỏng) |

## RACI

R người làm · A người ký, **đúng một** mỗi dòng · C hỏi ý kiến trước · I báo sau · để trống nếu không liên quan.

| Quyết định | TGĐ | CT HĐ | TK VH | TK TC | MKT | Steward | DPO | DE |
|---|---|---|---|---|---|---|---|---|
| Đổi hệ số cước theo tuyến | | I | A | C | I | C | | R |
| Đổi đơn vị tiền hoặc cách tổng hợp doanh thu | I | A | C | C | C | R | | C |
| Dùng số điện thoại hành khách cho SMS khuyến mãi | | I | A | | R | C | C | C |
| Chia sẻ dữ liệu chuyến đi cho đối tác ngoài | I | A | C | | R | C | C | C |
| Mua công cụ catalog 2 tỷ đồng/năm | A | R | I | C | I | C | C | C |

## Ghi chép của quan sát viên

Theo [phiếu quan sát](../docs/handouts/06-phieu-quan-sat.md) *(ghi chú: bài làm theo hình thức cá nhân tự mô phỏng các vai, không phải biên bản họp nhóm nhiều người trực tiếp)*.

- Tín hiệu leo thang được nêu (ai, phút thứ mấy): Trong quá trình tự mô phỏng đối chiếu 4 tín hiệu leo thang ở Handout 04: ở Phần A không phát sinh tín hiệu leo thang (chỉ 1 owner là Khối Vận hành, sử dụng nội bộ); ở Phần B vai DPO chỉ ra 2 tín hiệu leo thang là dữ liệu rời công ty cho bên thứ ba và rủi ro pháp lý nghiêm trọng (Điều 7 khoản 6 Luật 91/2025/QH15).
- Lúc hội đồng đổi hướng, và lý lẽ khiến đổi: Điểm rẽ trong mô phỏng là quyết định không gộp chung MKT-07 để duyệt nhanh mà tách thành 2 quyết định ở 2 tầng khác nhau — trả Phần A về đúng tầng Owner (Trưởng khối Vận hành ký Chấp thuận có điều kiện) và nâng Phần B lên tầng Hội đồng (Chủ tịch hội đồng ký Từ chối) do cơ chế trả 15.000 đồng/khách mang bản chất mua bán dữ liệu cá nhân bị cấm.
- Điểm nháp trên trang lab (/10, chỉ để nhóm tự xem): 10/10 (tự soát đối chiếu theo Phiếu quan sát Handout 06, chưa phải điểm chấm chính thức của giảng viên).

## Chữa bài

Một điều nhóm sửa sau phần chữa, và vì sao: Tự rà soát đối chiếu với Handout 05 (Bản tốt/Bản yếu) và `Rubric.md` trước khi mở PR (chưa qua phiên chữa bài tập thể trên lớp): tách bạch rõ Phần A (tầng Owner, Trưởng khối Vận hành ký) và Phần B (tầng Hội đồng, Chủ tịch hội đồng ký Từ chối), đối chiếu nguyên văn Công báo số 971 + 972 (24/7/2025) cho Điều 7 khoản 6 và Điều 8 khoản 3 Luật 91/2025/QH15, làm rõ CaseCo không áp dụng ngoại lệ Điều 38 khoản 2–3 ở Phần A, đồng thời chuẩn hóa điều kiện kiểm tra định lượng và định dạng ngày xem lại `15/1/2027`.

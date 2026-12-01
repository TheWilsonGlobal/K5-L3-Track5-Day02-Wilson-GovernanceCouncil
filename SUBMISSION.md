# Nộp bài · Track 5 · Day 02

## Bài nhóm

Trưởng nhóm mở **một pull request** vào nhánh `main` của [repo đề bài](https://github.com/VinUni-AI20k/K5-L3-Track5-Day02-GovernanceCouncil), đặt tiêu đề `Ngày 2 · Nhóm <số>`. Hạn nộp là **23:59 cùng ngày, giờ Việt Nam (UTC+7)**.

1. Trên GitHub, bấm **Fork** để tạo bản sao có thể gửi PR về repo đề bài. Đặt tên fork theo mẫu `K5-L3-Track5-DAY02-TenNhom-GovernanceCouncil`, ví dụ `K5-L3-Track5-DAY02-NhomSaoMai-GovernanceCouncil`. Tên nhóm viết liền, không dấu, không khoảng trắng. [Quy ước chung về repo và bài nộp](https://docs.google.com/document/d/1B8_fm3z2rF3puF3ehDucY5ZThoDqWEu2QV7tPaaq13g/edit).
2. Clone **fork của nhóm** về máy. Nếu đã clone repo đề bài, đổi remote để nhánh bài làm được đẩy lên fork. Mở `docs/lab/lab-ngay-2.html` bằng trình duyệt trên máy. Trang cho tải ba tệp Markdown. Lưu chúng đúng đường dẫn bên dưới và điền thêm bảng mức trưởng thành trong repo.
3. Điền [mẫu phân công](TEAM.md) cho nhóm. Trong PR công khai, dùng tên GitHub để ghi vai trò và phần việc. Nếu lớp thu họ tên và MSSV, gửi phần đó qua kênh riêng do giảng viên chỉ định.
4. Chạy lệnh tự kiểm ở gốc repo. Khi thấy `Sẵn sàng nộp`, commit bài, đẩy nhánh lên fork và mở PR. Trên GitHub, kiểm tra đủ bốn tệp trong **Files changed**.

| Tệp | Nội dung |
|---|---|
| `capstone/quyet-dinh/0002-<ten-ngan>.md` | Biên bản Phần A |
| `capstone/quyet-dinh/0003-<ten-ngan>.md` | Biên bản Phần B |
| `ngay-02/lab-hoi-dong.md` | Phân vai, ghi chép phiên họp, RACI của 5 quyết định và phiếu tự chấm |
| `capstone/van-hanh/muc-truong-thanh.md` | Tự chấm 6 chiều có bằng chứng theo [handout 07](docs/handouts/07-tu-cham-capstone.md) |

```bash
python -c "import labkit as L; raise SystemExit(0 if L.check_submission('.') else 1)"
```

Lệnh dùng Python, không cần cài thêm thư viện. Kết quả tự kiểm phản ánh hình thức bài. Giảng viên chấm nội dung theo [Rubric](RUBRIC.md).

Biên bản chép bằng nút "Chép Markdown" hoặc "Tải file .md" của trang lab (bản trong repo hoặc bản trên LMS) đều đọc được, không cần chép lại sang `_mau.md`. Ngày xem lại phải là một ngày có thật, ví dụ `15/3/2027` hoặc `2027-03-15`, không ghi "sau 3 tháng".

Mỗi thành viên tự gửi **cùng link repo nhóm** từ tài khoản LMS của mình ở mục nộp bài do giảng viên hoặc Key Coach thông báo. PR là nơi nhóm gửi bốn tệp chung. [Quy ước nộp bài nhóm](https://docs.google.com/document/d/1B8_fm3z2rF3puF3ehDucY5ZThoDqWEu2QV7tPaaq13g/edit).

## Bài cá nhân

- **Phiếu ra lớp:** trả lời hai câu trên LMS. [Tiêu chí chấm](RUBRIC.md#phiếu-ra-lớp-cá-nhân--5-phút--trên-lms).
- **Reflection Ngày 2:** tự viết tối đa 300 chữ và nộp lên LMS trước khi rời lớp. Đề bài và mốc hỗ trợ tiếp cận có trong [handout 09](docs/handouts/09-reflection-ca-nhan.md).

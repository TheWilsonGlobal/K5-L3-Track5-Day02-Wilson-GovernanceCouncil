<p align="center">
  <img src="docs/assets/hero.svg" alt="Hội đồng dữ liệu · Track 5 · Ngày 2" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.10%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-4%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%202-667085?style=flat-square">
</p>

<h3 align="center">Chính sách là một lời hứa.<br>Không người ký, không chỉ số thì <em>lời hứa thành rủi ro</em>.</h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe) và mọi số liệu về CaseCo là giả lập. Ba ca trong [`docs/ho-so-ca/`](docs/ho-so-ca/) là sự kiện có thật, có ghi nguồn.

Ngày 1 hỏi *ai* quyết định. Ngày 2 hỏi quyết định đó **ra ở tầng nào**, **ai ký**, và **khi nào phải leo thang**. Buổi sáng 4 giờ: 2 giờ học qua ba ca thật (Uber, Equifax, Facebook), 2 giờ lab nhóm họp một **phiên hội đồng dữ liệu** cho đề xuất MKT-07 của CaseCo, rồi mỗi người viết reflection.

**Hình thức:** lab hội đồng làm theo nhóm. Reflection và phiếu ra lớp làm cá nhân.

**Dành cho ai:** học viên không cần nền kỹ thuật. Phiên họp làm bằng lời và trên trang lab. Tải hoặc clone repo, rồi mở `docs/lab/lab-ngay-2.html` bằng trình duyệt trên máy. [Xem các bước và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- đặt một quyết định dữ liệu vào đúng một trong bốn tầng, dựa trên bốn tín hiệu leo thang;
- ghi biên bản có **đúng một người ký** là một chức danh, có căn cứ pháp lý và điều kiện kiểm tra được;
- lập RACI mỗi dòng đúng một A, phân biệt chính sách / tiêu chuẩn / quy trình;
- chấm mức trưởng thành governance bằng bằng chứng, không bằng cảm giác.

## Luồng của buổi học

```mermaid
flowchart LR
    O["0:00 Mở đầu<br/>bỏ phiếu"] --> U["Ca Uber<br/>tầng và người ký"]
    U --> E["Ca Equifax<br/>tầng quy tắc"]
    E --> F["Ca Facebook<br/>đưa dữ liệu ra ngoài"]
    F --> H["2:00 Lab<br/>phiên hội đồng MKT-07"]
    H --> B["Biên bản<br/>+ RACI"]
    B --> T["3:15 Tự chấm<br/>capstone"]
    T --> R["3:30 Reflection<br/>nộp LMS"]
```

| Giờ | Phần | Tài liệu |
|---|---|---|
| 0:00–0:10 | Mở đầu, bỏ phiếu "Có một bộ chính sách dữ liệu tốt là đã có chương trình governance" | [Hồ sơ CaseCo](docs/handouts/01-ho-so-caseco.md) |
| 0:10–0:40 | Ca Uber · Tầng quyết định và leo thang | [handout 02](docs/handouts/02-bo-ca-hoc.md), [handout 04 mục 1–3](docs/handouts/04-tang-quyet-dinh-va-leo-thang.md), [hồ sơ ca](docs/ho-so-ca/ca-1-uber-god-view.md) |
| 0:40–1:10 | Ca Equifax · Tầng quy tắc, mức trưởng thành | [handout 04 mục 4–5](docs/handouts/04-tang-quyet-dinh-va-leo-thang.md), [hồ sơ ca](docs/ho-so-ca/ca-2-equifax.md) |
| 1:10–1:20 | Nghỉ | |
| 1:20–1:50 | Ca Facebook · Mô hình vận hành, đưa dữ liệu ra ngoài | [handout 04 mục 6](docs/handouts/04-tang-quyet-dinh-va-leo-thang.md), [hồ sơ ca](docs/ho-so-ca/ca-3-facebook-cambridge-analytica.md), [handout 03](docs/handouts/03-cau-hoi-xuyen-ba-ca.md) |
| 1:50–2:00 | Chốt lý thuyết, phiếu ra lớp | [`RUBRIC.md`](RUBRIC.md#phiếu-ra-lớp-cá-nhân--5-phút--trên-lms) |
| 2:00–2:15 | Lab · Dặn trước, nhận thẻ vai | [trang lab](docs/lab/lab-ngay-2.html), [handout 01](docs/handouts/01-ho-so-caseco.md) |
| 2:15–2:35 | Lab · Phiên hội đồng | [handout 06](docs/handouts/06-phieu-quan-sat.md) (quan sát viên) |
| 2:35–2:50 | Lab · Viết hai biên bản | [handout 05](docs/handouts/05-bien-ban-mau.md), [mẫu](capstone/quyet-dinh/_mau.md), [trích luật](docs/handouts/08-trich-luat-91-2025.md) |
| 2:50–3:05 | Lab · RACI cho 5 quyết định | [`ngay-02/lab-hoi-dong.md`](ngay-02/lab-hoi-dong.md) |
| 3:05–3:15 | Chữa bài cả lớp | |
| 3:15–3:25 | Tự chấm mức trưởng thành capstone | [handout 07](docs/handouts/07-tu-cham-capstone.md) |
| 3:25–3:30 | Bỏ phiếu lần 2 | |
| 3:30–4:00 | Reflection cá nhân, nộp LMS | [handout 09](docs/handouts/09-reflection-ca-nhan.md) |

## Luật chơi

Xem thêm [quy định khi làm bài và mở PR](RULES.md).

> [!IMPORTANT]
> - **Không đưa dữ liệu cá nhân thật** hay thông tin mật nơi làm việc vào bài, trang lab hay prompt cho agent.
> - Mỗi biên bản có **đúng một người ký (A)**, ghi một chức danh. "Hội đồng" không phải người ký.
> - Mỗi người chỉ mở **thẻ vai của mình**. Lập luận bằng thẻ vai và hồ sơ, không đoán thẻ người khác.
> - Căn cứ pháp lý phải **trích điều, khoản** và nói vì sao áp dụng. "Cần khách đồng ý" chưa đủ.
> - Điều kiện phải **kiểm tra được**: ai làm, đo gì, ngưỡng nào, hạn nào. "Theo dõi sát" không đạt.
> - Được dùng agent để hỏi và hiểu. Agent không viết biên bản, RACI hay reflection thay bạn.

## Chấm điểm

- **Lab theo nhóm, 100 điểm:** tầng 25 · A đúng người 20 · căn cứ pháp lý Phần B 20 · điều kiện kiểm tra được 15 · RACI đúng một A 20.
- **Reflection cá nhân, 100 điểm:** diễn biến 20 · so với lời giải 25 · một quyết định thật 25 · bằng chứng sau 6 tháng 20 · bỏ phiếu lại 10.
- **Phiếu ra lớp:** 2 câu, mỗi câu 0/1/2.

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**. Phiếu chấm trên 10 ở trang lab chỉ là bản nháp để nhóm tự soát.

## Nộp bài

- **Nhóm:** trước **23:59 cùng ngày (giờ Việt Nam)**, trưởng nhóm mở một PR tên `Ngày 2 · Nhóm <số>`. Đặt tên fork nhóm theo mẫu `K5-L3-Track5-DAY02-TenNhom-GovernanceCouncil`. Xem [cách chuẩn bị bốn tệp và mở PR](SUBMISSION.md).
- **Cá nhân:** nộp reflection ở mục **Reflection Ngày 2** trên LMS trước khi rời lớp. [Handout 09](docs/handouts/09-reflection-ca-nhan.md) ghi đề và trường hợp được nộp muộn hơn để hỗ trợ tiếp cận.

**Bài về nhà trước Ngày 3:** xem [handout 07](docs/handouts/07-tu-cham-capstone.md#bài-về-nhà-trước-ngày-3).

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn
TEAM.md              mẫu phân công và tự ghi đóng góp
SUBMISSION.md        cách nộp và tự kiểm
CHECKPOINTS.md       đầu ra từng chặng
RULES.md             quy định khi làm bài và mở PR
docs/handouts/       9 handout của buổi            docs/ho-so-ca/     3 ca thật có nguồn
docs/lab/            trang lab (mở bằng trình duyệt, tự lưu nháp)
ngay-02/             phân vai + RACI của nhóm
capstone/quyet-dinh/ biên bản hội đồng (_mau.md là mẫu)
capstone/van-hanh/   mức trưởng thành; bài về nhà: sơ đồ governance, RACI
capstone/chinh-sach/ bài về nhà: 1 chính sách + 1 tiêu chuẩn
labkit/              check_submission
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `[THIẾU] capstone/quyet-dinh/0002-*.md` | chưa tạo biên bản, hoặc đặt tên bắt đầu bằng `_` | chép `_mau.md` thành `0002-<ten-ngan>.md` |
| `còn N chỗ '…' chưa điền` | còn ô trống trong mẫu | điền hết; ô RACI không liên quan thì xóa `…` để trống |
| `A phải là đúng một chức danh` | ghi hai người, hoặc dùng dấu phẩy / "và" | chọn một người ký; người còn lại vào C hoặc I |
| `A là một tập thể ('hội đồng')` | ghi hội đồng làm người ký | ghi chức danh của một người |
| `RACI '...': có 0 chữ A` | dòng chưa có người ký | mỗi dòng đúng một A |
| `điểm từ 2 cần đường dẫn tới một file có thật trong repo` | chấm từ 2 trở lên mà không trỏ tới file | ghi đường dẫn file trong repo, hoặc hạ về 1 |
| Trang lab mất nháp | đổi trình duyệt hoặc máy | nháp lưu trong trình duyệt; chép Markdown ra repo trước khi đổi máy |

</details>

## Ghi công

Ba ca có thật: Uber "God View" (2014–2018), Equifax (2017), Facebook và Cambridge Analytica (2014–2019); nguồn ghi trong [`docs/ho-so-ca/nguon.md`](docs/ho-so-ca/nguon.md). Trích luật từ Công báo (xem [handout 08](docs/handouts/08-trich-luat-91-2025.md)). Khung reflection theo Borton (1970) và Rolfe, Freshwater & Jasper (2001). VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu và đề xuất cải thiện qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor) và chọn **L3 · Day02**. Form dùng chung cho nhiều lớp, nên bạn có thể ghi **Track 5 · Governance Council** trong góp ý. Form không yêu cầu email, họ tên hoặc MSSV.

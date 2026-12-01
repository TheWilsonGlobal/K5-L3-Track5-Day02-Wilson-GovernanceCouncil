# Sơ đồ và mô hình vận hành Governance · CaseCo (Nhóm Wilson)

> **Lưu ý:** CaseCo là ví dụ hư cấu (~350 nhân sự, 4 khối nghiệp vụ: Vận hành, Tài chính, Marketing, Sản phẩm; 1 đội Data Engineering 8 người; 1 DPO thuộc Pháp chế; Văn phòng governance 2 người).

---

## 1. Mô hình vận hành đã chọn: Liên bang (Federated)

- **Lựa chọn:** **Mô hình liên bang (Federated Governance)**.
- **Vì sao chọn mô hình này (không chọn Tập trung hay Data Mesh):**
  - **Không chọn Tập trung hoàn toàn:** Nếu mọi quyết định đều dồn về Văn phòng governance 2 người, các khối nghiệp vụ sẽ bị nghẽn cổ chai và người giữ dữ liệu thực tế (Owner) không chịu trách nhiệm về chất lượng và sử dụng dữ liệu của khối mình.
  - **Chưa chọn Data Mesh:** CaseCo chỉ có **1 đội Data Engineering 8 người** dùng chung; các khối nghiệp vụ chưa có kỹ sư dữ liệu riêng và chưa có nền tảng tự phục vụ (self-serve data platform).
  - **Liên bang phù hợp nhất:** **Tiêu chuẩn và chính sách đặt ở trung tâm** (Văn phòng governance soạn, Hội đồng dữ liệu duyệt), còn **Owner và Steward đặt ở từng khối nghiệp vụ** để ra quyết định sát nghiệp vụ nhưng vẫn tuân theo chuẩn chung.

---

## 2. Bốn tầng ra quyết định, người ngồi và nhịp họp

| Tầng | Thành phần ngồi họp | Người ký (`A` · một chức danh) | Phạm vi quyết định | Nhịp họp |
|---|---|---|---|---|
| **1. Steward** | Steward các bảng dữ liệu thuộc khối | **Steward của bảng dữ liệu** | Định nghĩa trường, quy tắc chất lượng trong khuôn khổ tiêu chuẩn đã duyệt | Hằng tuần |
| **2. Owner** | Owner khối nghiệp vụ + Steward + Custodian (DE) + DPO (khi cần) | **Trưởng khối giữ bảng** (vd: Trưởng khối Vận hành, Trưởng khối Tài chính) | Ai được dùng dữ liệu của khối mình, cho mục đích gì trong nội bộ công ty | Khi có việc |
| **3. Hội đồng dữ liệu** | Chủ tịch hội đồng, các Owner (TK Vận hành, Tài chính, Marketing, Sản phẩm), DPO, Trưởng Data Engineering | **Chủ tịch hội đồng dữ liệu** *(Trưởng văn phòng governance — không ghi "Hội đồng" là A)* | Chính sách chung, chia sẻ dữ liệu ra ngoài công ty, phân xử tranh chấp giữa các Owner | 2 tuần / lần |
| **4. Ban chỉ đạo dữ liệu** | Ban điều hành (CEO + các Giám đốc khối) + Chủ tịch hội đồng | **Tổng giám đốc (CEO)** | Ưu tiên chiến lược, ngân sách đầu tư hạ tầng/công cụ dữ liệu, tranh chấp Hội đồng không chốt được | Hằng quý |

> **Văn phòng governance (2 người):** Đóng vai trò điều phối (soạn nghị trình, giữ sổ quyết định tại `capstone/quyet-dinh/`, theo dõi thực thi và nhắc kỳ xem lại). Văn phòng governance **không phải một tầng ký**.

### Nguyên tắc tách ba việc (bài học từ Ca 3 · Facebook)
1. **Người đề xuất / vận hành:** Các khối nghiệp vụ (Marketing, Vận hành, Tài chính, Sản phẩm) và Data Engineering.
2. **Người giám sát & có quyền chặn:** Hội đồng dữ liệu và DPO (đối chiếu pháp lý, kiểm tra bằng chứng).
3. **Người ký xác nhận (`A`):** Luôn là **một chức danh cụ thể có tên** chịu trách nhiệm cuối cùng ở từng tầng.

---

## 3. Bốn dấu hiệu leo thang lên tầng trên

Một quyết định phải đưa từ tầng dưới lên tầng trên ngay khi xuất hiện **ít nhất 1 trong 4 dấu hiệu**:

1. **Chạm dữ liệu của hơn một Owner:** Dữ liệu hoặc định nghĩa dùng chung giữa nhiều khối (vd: định nghĩa "doanh thu" giữa Tài chính và Marketing).
2. **Dữ liệu rời khỏi công ty:** Chia sẻ, bán hoặc kết nối dữ liệu cho bên thứ ba độc lập (vd: MKT-07 Phần B gửi danh sách cho đối tác bảo hiểm).
3. **Rủi ro pháp lý hoặc tuân thủ nghiêm trọng:** Liên quan đến hành vi bị cấm hoặc nghĩa vụ pháp lý lớn theo Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Nghị định 356/2025/NĐ-CP.
4. **Cần ngân sách mới hoặc đổi ưu tiên:** Phát sinh chi phí mua công cụ/hệ thống mới (vd: mua catalog 2 tỷ đồng/năm) hoặc thay đổi ưu tiên chiến lược của công ty → leo thang lên **Ban chỉ đạo dữ liệu** (CEO ký).

---

## 4. Quy trình vận hành tối thiểu

```text
Đề xuất từ khối nghiệp vụ
   │
   ├─ Không có dấu hiệu leo thang? ──► Tầng Steward (quy tắc kỹ thuật) hoặc Tầng Owner (cấp quyền nội bộ)
   │
   └─ Có dấu hiệu leo thang?
         ├─ Chạm >1 Owner / Ra ngoài / Rủi ro pháp lý ──► Tầng Hội đồng dữ liệu (Chủ tịch hội đồng ký)
         └─ Cần ngân sách / Đổi ưu tiên / Chưa chốt được ──► Tầng Ban chỉ đạo (Tổng giám đốc ký)
```

Mọi quyết định từ tầng Owner trở lên đều phải ghi vào `capstone/quyet-dinh/` kèm: người ký (`A`), danh sách `C/I`, căn cứ pháp lý, điều kiện đo được và ngày xem lại cụ thể.

# Kế hoạch Nhóm — Dự án Farm with NASA

## 1. Mục tiêu sản phẩm
Xây dựng một web game giáo dục dễ tiếp cận cho người không chuyên khoa học, sử dụng dữ liệu mở thật của NASA để mô phỏng **tưới tiêu, bón phân và quản lý vật nuôi** gắn với **bảo tồn tài nguyên và bền vững dài hạn**.

## 2. Phạm vi theo mức độ ưu tiên

| Mức độ | Hạng mục | Trạng thái thiết kế |
| :--- | :--- | :--- |
| **Bắt buộc (MVP)** | Bản đồ vệ tinh Esri lọc đất liền + Định vị GPS + 5 vùng khí hậu (`NASA POWER` Daily trực tiếp + fallback 20 năm) | Đã hoàn thành (v3.1) |
| **Bắt buộc (MVP)** | Hai quy mô canh tác 3D riêng biệt: Nông hộ nhỏ (1.8 ha · 420 Xu · 450 m³) vs Trang trại lớn (57 ha · 500 Xu · 900 m³) | Đã hoàn thành (v3.1) |
| **Bắt buộc (MVP)** | Vòng lặp theo tuần: GDD, ẩm vùng rễ, đạm rửa trôi, hữu cơ tuần hoàn, vật nuôi (0–6 đàn) vào chuồng mái đỏ khi THI cao | Đã hoàn thành (v3.1) |
| **Bắt buộc (MVP)** | Chấm điểm 4 trụ cột + Đối chứng Canh tác truyền thống cùng mùa + Mini-Quiz phản tư NASA + Xuất PDF | Đã hoàn thành (v3.1) |
| **Bắt buộc (MVP)** | Ảnh vệ tinh thật `NASA GIBS WMTS` + `MODIS 250 m vs HLS 30 m` (không lộ đáp án) + `Thăm đồng (±3%)` | Đã hoàn thành (v3.1) |
| **Nên có** | Cỗ máy Thời gian Stress-Test 10 năm độc lập (2006–2015, có `ALLSKY_SFC_SW_DWN`) + Climate Twin + Song ngữ VI/EN + Sáng/Tối | Đã hoàn thành (v3.1) |
| **Không làm** | Minigame chặt gỗ kiểu Minecraft tách rời, AR/VR, backend DB phức tạp, multiplayer | Loại bỏ |

## 3. Lịch trình đề xuất (14 ngày — Hạn nộp chính thức: 22:00 ngày 06/12/2026, giờ Hà Nội)

| Giai đoạn | Việc trọng tâm | Vai phụ trách |
| :--- | :--- | :--- |
| **Giai đoạn 1 (Chuẩn bị)** | Chốt nguồn NASA, hồ sơ cây/con FAO EcoCrop, kiểm tra POWER API & CORS | Sources + Backend/Data |
| **Giai đoạn 2 (Lõi mô phỏng)** | Hoàn thiện `farmnav/` (Python), tải dữ liệu mẫu 2015–2024 cho 5 châu lục, viết unit test | Backend/Data + QA |
| **Giai đoạn 3 (Giao diện Game)** | Dựng bản đồ Leaflet + GIBS, Hộ chiếu Khí hậu, ruộng 2.5D, bảng quyết định, bẫy dữ liệu | Frontend/UX + Integration |
| **Giai đoạn 4 (Kiểm chứng & Nộp)** | Chạy `qa/verify_repo.py`, chơi thử 3–5 người ngoài nhóm, quay demo 3 phút, hoàn thiện docs | QA + Demo/Submission |

## 4. Phân công 6 vai trò (không gắn cứng tên — điền khi chốt nhóm)

1. **Sources & Agronomy:** Kiểm chứng ngưỡng `FAO EcoCrop`, `THI`, giá nông sản, công bố giới hạn dữ liệu & nguyên tắc FAIR/CARE.
2. **Backend & Data Pipeline:** Vận hành `fetch_sample_data.py`, hoàn thiện `farmnav/`, kiểm soát cache & fallback.
3. **Frontend & UX:** Giao diện 4 bước, Leaflet + NASA GIBS, ruộng 2.5D, Từ điển Khoa học, song ngữ VI/EN.
4. **Integration:** Giữ đồng bộ `engine.py` ↔ `sim-core.js`, quản lý nhánh Git và deploy GitHub Pages.
5. **QA & Verification:** Chạy test tự động, kiểm tra sai số Python/JS, test kịch bản lỗi mạng/CORS.
6. **Demo & Submission:** Viết kịch bản trình bày 5 tiêu chí NASA, quay video demo, chuẩn bị trang nộp Space Apps.

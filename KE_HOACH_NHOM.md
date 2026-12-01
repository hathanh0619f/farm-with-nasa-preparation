# Kế hoạch Nhóm — Dự án Farm with NASA

## 1. Mục tiêu sản phẩm
Xây dựng một web game giáo dục dễ tiếp cận cho người không chuyên khoa học, sử dụng dữ liệu mở thật của NASA để mô phỏng **tưới tiêu, bón phân và quản lý vật nuôi** gắn với **bảo tồn tài nguyên và bền vững dài hạn**.

## 2. Phạm vi theo mức độ ưu tiên

| Mức độ | Hạng mục | Trạng thái thiết kế |
| :--- | :--- | :--- |
| **Bắt buộc (MVP)** | Bản đồ thế giới + Định vị người dùng + 5 trạm châu lục (`NASA POWER` live + fallback 10 năm) | Đã chốt |
| **Bắt buộc (MVP)** | Hai quy mô canh tác: Nông hộ nhỏ (1 ha) vs Trang trại lớn (50 ha) | Đã chốt |
| **Bắt buộc (MVP)** | Vòng lặp 12 tuần: GDD, ẩm vùng rễ, đạm rửa trôi, hữu cơ tuần hoàn, stress nhiệt THI | Đã chốt |
| **Bắt buộc (MVP)** | Kinh tế kép: `Doanh thu × Hệ số Bền vững (0.5–1.5)` | Đã chốt |
| **Bắt buộc (MVP)** | Bản đồ vệ tinh `NASA GIBS` + `Ống kính độ phân giải` + `Bẫy giải đọc dữ liệu` | Đã chốt |
| **Nên có** | Cỗ máy Thời gian Stress-Test 10 năm (2015–2024) + Cặp song sinh khí hậu + Song ngữ VI/EN | Đã chốt |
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

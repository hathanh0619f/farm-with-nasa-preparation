# Kế hoạch Nhóm — Dự án Farm with NASA

## 1. Mục tiêu sản phẩm
Xây dựng một web game giáo dục dễ tiếp cận cho người không chuyên khoa học, sử dụng dữ liệu mở thật của NASA để mô phỏng **tưới tiêu, bón phân và quản lý vật nuôi** gắn với **bảo tồn tài nguyên và bền vững dài hạn**.

## 2. Phạm vi theo mức độ ưu tiên

| Mức độ | Hạng mục | Trạng thái thiết kế |
| :--- | :--- | :--- |
| **Bắt buộc (MVP)** | Bản đồ vệ tinh Esri lọc đất liền + Định vị GPS + 5 vùng khí hậu (`NASA POWER` Daily trực tiếp + fallback 20 năm) | Đã hoàn thành |
| **Bắt buộc (MVP)** | Hai quy mô canh tác 3D riêng biệt: Nông hộ nhỏ (1.8 ha · 420 Xu · 450 m³) vs Trang trại lớn (57 ha · 500 Xu · 900 m³) | Đã hoàn thành |
| **Bắt buộc (MVP)** | Vòng lặp theo tuần: GDD, ẩm vùng rễ, đạm rửa trôi, hữu cơ tuần hoàn, vật nuôi (0–6 đàn) vào chuồng mái đỏ khi THI cao | Đã hoàn thành |
| **Bắt buộc (MVP)** | Chấm điểm 4 trụ cột + Đối chứng Canh tác truyền thống cùng mùa + Mini-Quiz phản tư NASA + Xuất PDF | Đã hoàn thành |
| **Bắt buộc (MVP)** | Ảnh vệ tinh thật `NASA GIBS WMTS` + `MODIS 250 m vs HLS 30 m` (không lộ đáp án) + `Thăm đồng (±3%)` | Đã hoàn thành |
| **Nên có** | Cỗ máy Thời gian Stress-Test 10 năm độc lập (2006–2015, có `ALLSKY_SFC_SW_DWN`) + Climate Twin + Song ngữ VI/EN + Sáng/Tối | Đã hoàn thành |
| **Không làm** | Minigame chặt gỗ kiểu Minecraft tách rời, AR/VR, backend DB phức tạp, multiplayer | Loại bỏ |

## 3. Lịch trình thực hiện Bài thi Giữa kỳ (2 tuần làm & nộp trước 22:00 ngày 06/12/2026, sau đó Thuyết trình)

| Giai đoạn | Việc trọng tâm | Thành viên / Vai phụ trách |
| :--- | :--- | :--- |
| **Tuần 1 · Khởi động & Dữ liệu** | Chốt nguồn NASA (2006–2025), hồ sơ cây/con FAO EcoCrop, kiểm tra POWER API & CORS | Hoàng Mai, Quang Thanh, Nam Anh |
| **Tuần 1 · Lõi mô phỏng & Khung FE** | Hoàn thiện `farmnav/` (Python), tải dữ liệu 10 trạm (2006–2025), dựng khung Web 3D & bản đồ Esri/GIBS | Nam Anh, Phương Thảo |
| **Tuần 2 · Hoàn thiện & Tích hợp** | Ghép `sim-core.js`, hoàn thiện `index.html` (HUD video Ngày/Đêm, logo SIRIUS), `home.html` (8 ảnh thành viên, hướng dẫn EN), `data.html`, `api.html` | Phương Thảo, Hoàng Mai, Như Ý |
| **Tuần 2 · Kiểm chứng, Hồ sơ & Thuyết trình** | Chạy `qa/verify_repo.py` (8/8 pass), test trình duyệt, hoàn thiện báo cáo PDF, slide, video demo & diễn tập thuyết trình | Cả nhóm (Ngọc Linh, Hoài Quyên, Minh Tú, Như Ý chủ trì hồ sơ) |

## 4. Phân công chính thức 8 thành viên Nhóm 4 — SIRIUS

Chi tiết đầu ra và luồng phối hợp của 8 thành viên được quản lý tại [TEAM_ASSIGNMENT.md](TEAM_ASSIGNMENT.md):
1. **Nguyễn Nam Anh:** Backend & Logic (`farm-nav/farmnav/engine.py`, `contracts/`, đối chiếu QA 8/8).
2. **Nguyễn Phương Thảo:** Frontend 3D, Tích hợp `sim-core.js`, QA & Deploy GitHub Pages.
3. **Nguyễn Hoàng Mai:** Nguồn dữ liệu NASA, giới hạn mô hình & Video mở đầu (`intro_day.mp4`, `intro_night.mp4`).
4. **Nguyễn Quang Thanh:** Kiểm chứng nguồn NASA, biến/đơn vị & test dữ liệu thật trên FE demo.
5. **Vũ Nguyễn Ngọc Linh:** Tổng hợp báo cáo PDF, kịch bản thuyết trình tiếng Anh & hồ sơ nộp bài.
6. **Đặng Hoài Quyên:** Thiết kế & xuất bản PowerPoint thuyết trình (`7–10 slide`).
7. **Nguyễn Thị Minh Tú:** Dựng video giới thiệu sản phẩm (`30s–1p`) & điều phối nhận diện nhóm SIRIUS.
8. **Nguyễn Trần Như Ý:** Thiết kế logo SIRIUS, tổng hợp ảnh minh họa & ghi nguồn đầy đủ.

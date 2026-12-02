# Rà soát Chi tiết Yêu cầu Đề thi Chính thức (`official-challenge-check.md`)

Thử thách: **[NASA Farm Navigators: Using NASA Data Exploration in Agriculture](https://www.spaceappschallenge.org/2025/challenges/nasa-farm-navigators-using-nasa-data-exploration-in-agriculture/)**

## 1. Đối chiếu các Yêu cầu Cốt lõi (Objectives)

| Yêu cầu của đề | Cách Farm with NASA (v3.1) đáp ứng | Vị trí trong repo sản phẩm |
| :--- | :--- | :--- |
| Game giáo dục dùng dữ liệu mở NASA | Dùng `NASA POWER` (API live Climatology + Daily & 2006–2025) và `NASA GIBS WMTS` (NDVI, GPM, SMAP) | `frontend/app.js`, `frontend/data/regions.json`, `frontend/data/daily_2006_2025.json` |
| Mô phỏng tưới tiêu, bón phân, quản lý vật nuôi | Cả 3 hoạt động liên kết thành vòng tuần hoàn (cây ↔ vật nuôi có chuồng có mái ↔ phân hữu cơ) | `farm-nav/farmnav/engine.py`, `frontend/sim-core.js`, `frontend/farm-3d.js` |
| Dễ dùng cho người không chuyên khoa học | Giao diện 4 bước, nông trại 3D trực quan, Từ điển Khoa học 1 chạm, Đối chứng Baseline, Mini-Quiz phản tư, song ngữ VI/EN | `frontend/home.html`, `frontend/game.html` |
| Hiểu điểm mạnh & hạn chế của dữ liệu | Ống kính độ phân giải (50 km / 250 m không lộ đáp án / 30 m), SMAP 5 cm, T2M 2 m, độ trễ quan trắc & phân biệt rõ API thật vs mô phỏng | `farm-nav/farmnav/traps.py`, `frontend/data.html`, `docs/METHOD.md` |
| Vượt qua biến bề mặt đơn thuần | Tích lũy nhiệt GDD, cửa sổ ra hoa, rửa trôi đạm khi mưa lớn, THI vật nuôi, Stress-Test 10 năm dùng bức xạ thật `ALLSKY_SFC_SW_DWN` | `docs/METHOD.md`, `frontend/app.js` |

## 2. Rà soát 4 Cái bẫy cần Tránh (*Pitfalls to Avoid*)

1. **Overcomplexity (Quá phức tạp):** Chia làm 4 bước gọn gàng, buồng lái 3 cột vừa khít 1 màn hình desktop, giấu công thức vào Từ điển Khoa học.
2. **Data Overload (Quá tải dữ liệu):** Mỗi vùng khí hậu tập trung đúng 2–3 chỉ số trọng tâm + bảng Đối chứng & Mini-Quiz 1 câu cuối vụ.
3. **Surface-level Simulation (Mô phỏng bề mặt):** Liên kết chặt mưa → rửa trôi đạm → ô nhiễm; thiếu nước tuần trổ bông → mất năng suất nặng; nóng ẩm → stress nhiệt THI phải đưa đàn vào chuồng có mái.
4. **One-size-fits-all (Đánh đồng quy mô & độ phân giải):** Tách rõ 2 chế độ **Nông hộ nhỏ (1.8 ha · 420 Xu · 450 m³ · sai số lưới thô cao)** vs **Trang trại lớn (57 ha · 500 Xu · 900 m³ · phạt rửa trôi 1.6×)** với 2 bối cảnh 3D riêng biệt và ống kính **50 km / 250 m / 30 m**.

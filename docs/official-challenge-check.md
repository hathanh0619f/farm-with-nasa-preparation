# Rà soát Chi tiết Yêu cầu Đề thi Chính thức (`official-challenge-check.md`)

Thử thách: **[NASA Farm Navigators: Using NASA Data Exploration in Agriculture](https://www.spaceappschallenge.org/2025/challenges/nasa-farm-navigators-using-nasa-data-exploration-in-agriculture/)**

## 1. Đối chiếu các Yêu cầu Cốt lõi (Objectives)

| Yêu cầu của đề | Cách Farm with NASA đáp ứng | Vị trí trong repo sản phẩm |
| :--- | :--- | :--- |
| Game giáo dục dùng dữ liệu mở NASA | Dùng `NASA POWER` (live + 2015–2024) và `NASA GIBS` (NDVI, GPM, SMAP) | `frontend/app.js`, `frontend/data/regions.json` |
| Mô phỏng tưới tiêu, bón phân, quản lý vật nuôi | Cả 3 hoạt động liên kết thành vòng tuần hoàn (cây ↔ vật nuôi ↔ phân hữu cơ) | `farm-nav/farmnav/engine.py`, `frontend/sim-core.js` |
| Dễ dùng cho người không chuyên khoa học | Giao diện 4 bước, ruộng 2.5D trực quan, Từ điển Khoa học 1 chạm, song ngữ VI/EN | `frontend/index.html` |
| Hiểu điểm mạnh & hạn chế của dữ liệu | Ống kính độ phân giải (50 km / 375 m / 30 m), SMAP 5 cm, T2M 2 m, độ trễ quan trắc | `farm-nav/farmnav/traps.py` |
| Vượt qua biến bề mặt đơn thuần | Tích lũy nhiệt GDD, cửa sổ ra hoa, rửa trôi đạm khi mưa ≥60 mm, THI vật nuôi | `docs/METHOD.md` |

## 2. Rà soát 4 Cái bẫy cần Tránh (*Pitfalls to Avoid*)

1. **Overcomplexity (Quá phức tạp):** Chia làm 4 bước gọn gàng, chỉ chọn 4–5 nút hành động mỗi tuần, giấu công thức vào Từ điển Khoa học.
2. **Data Overload (Quá tải dữ liệu):** Mỗi châu lục tập trung đúng 2–3 bộ dữ liệu trọng tâm thay vì nhồi tất cả chỉ số cùng lúc.
3. **Surface-level Simulation (Mô phỏng bề mặt):** Liên kết chặt mưa → rửa trôi đạm → ô nhiễm; thiếu nước tuần ra hoa → mất năng suất nặng; nóng ẩm → stress nhiệt THI.
4. **One-size-fits-all (Đánh đồng quy mô & độ phân giải):** Tách rõ **Nông hộ nhỏ (1 ha)** vs **Trang trại lớn (50 ha)** và cho trượt **50 km ↔ 375 m ↔ 30 m**.

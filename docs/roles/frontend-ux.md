# Vai trò 3: Frontend & UX (`frontend-ux.md`)

## Tuần 1 · Thiết kế & Kiểm tra Kết nối
- Thiết kế luồng 5 trang: `index.html` (NASA HUD Video Ngày/Đêm + logo SIRIUS), `home.html` (Quả địa cầu 3D + Hướng dẫn 4 bước + 8 thành viên SIRIUS), `game.html` (Web Game 3D Cơ bản/Chuyên nghiệp), `data.html`, `api.html`.
- Kiểm tra hiển thị tile `Esri World Imagery` + `NASA GIBS` trên `Leaflet` ở mọi mức zoom (`zoom 1–18`).

## Tuần 1–2 · Triển khai & Tích hợp
- Dựng giao diện hoàn chỉnh (`index.html`, `home.html`, `game.html`, `data.html`, `api.html`, `styles.css`, `ui-shell.js`, `app.js`) gắn với `sim-core.js` và `data-loader.js`.
- Cài đặt nút chuyển ngôn ngữ **VI / EN**, `localStorage` cache khi gọi `NASA POWER` live, và cơ chế fallback mượt sang `frontend/data/stations/*.json` & `regions.json`.

## Tiêu chí nghiệm thu
- Người mới mở trang hiểu ngay cách chơi trong dưới 30 giây; hoạt động tốt cả trên màn hình laptop lẫn điện thoại.
- Không lỗi console khi ngắt mạng hoặc khi từ chối quyền Geolocation.

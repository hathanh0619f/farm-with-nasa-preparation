# Vai trò 3: Frontend & UX (`frontend-ux.md`)

## Việc chuẩn bị trước giờ thi
- Xem mẫu luồng 4 màn hình: (1) Bản đồ & Quy mô → (2) Hộ chiếu Khí hậu → (3) Chơi theo tuần (Split-View) → (4) Tổng kết & Stress-Test 10 năm.
- Kiểm tra hiển thị tile `NASA GIBS` trên `Leaflet`.

## Việc đầu tiên trong giờ thi
- Dựng `index.html` (Trang chủ giới thiệu song ngữ), `game.html` (màn chơi 4 bước mở tab mới), `styles.css`, `app.js` gắn với `sim-core.js`.
- Cài đặt nút chuyển ngôn ngữ **VI / EN**, `localStorage` cache khi gọi `NASA POWER` live, và cơ chế fallback mượt sang `regions.json`.

## Tiêu chí nghiệm thu
- Người mới mở trang hiểu ngay cách chơi trong dưới 30 giây; hoạt động tốt cả trên màn hình laptop lẫn điện thoại.
- Không lỗi console khi ngắt mạng hoặc khi từ chối quyền Geolocation.

# Kế hoạch Hosting & Triển khai (`HOSTING_PLAN.md`)

## Kiến trúc Triển khai Không cần Backend Server (Serverless Static)

Để tránh rủi ro sập server hoặc hết hạn mức database đúng lúc ban giám khảo chấm bài, sản phẩm chọn mô hình **Static Web App 100%**:

1. **Hosting chính:** **GitHub Pages** triển khai tự động qua GitHub Actions (`.github/workflows/pages.yml` trong repo `terrapulse-farm-navigators`), thư mục phát hành `./frontend`.
   - Có sẵn **HTTPS** (điều kiện bắt buộc để trình duyệt cho phép gọi `Geolocation API` định vị người chơi).
   - Điểm vào công khai: `index.html` (Trang chủ giới thiệu song ngữ EN/VI) → nút mở `game.html` (Web game 4 bước) ở tab mới.
   - Chi phí bằng 0, chịu tải cao, không bị ngủ đông (*cold start*).
2. **Dữ liệu thời gian thực & Dự phòng:**
   - Khi người chơi chọn điểm bất kỳ trên bản đồ → trình duyệt gọi trực tiếp `https://power.larc.nasa.gov/api/temporal/climatology/point` và cache vào `localStorage`.
   - Ảnh vệ tinh load trực tiếp từ `https://gibs.earthdata.nasa.gov/wmts/...`.
   - Nếu API live bị chậm hoặc chặn CORS trên một số mạng → tự động fallback về bộ dữ liệu thật đã tải sẵn trong `frontend/data/regions.json`.
3. **Chạy offline / Local backup khi thuyết trình trực tiếp:**
   ```bash
   cd terrapulse-farm-navigators/frontend
   python -m http.server 8080
   # Mở http://localhost:8080 (Trang chủ) hoặc http://localhost:8080/game.html (Web game)
   ```

# Bối cảnh Chuẩn để Nạp cho AI (`BOI_CANH_AI.md`)

> Dán file này vào đầu mỗi phiên chat mới với AI để tránh lệch hướng hoặc mất ngữ cảnh.

## 1. Dự án là gì?
- **Tên game:** **TerraPulse: Farm Navigators**
- **Thử thách:** *NASA Farm Navigators: Using NASA Data Exploration in Agriculture* (NASA Space Apps).
- **Ý tưởng hợp nhất:** Kết hợp lõi mô phỏng khoa học, định vị vị trí thực, bẫy giải đọc dữ liệu, dải bất định độ phân giải (`TerraPulse`) với hành trình chiến dịch 5 châu lục và công trình ứng phó thiên tai (`SAE1's special farm`).
- **Thông điệp cốt lõi:** Vệ tinh giúp quyết định nông nghiệp bền vững hơn, nhưng mọi bộ dữ liệu đều có giới hạn (độ phân giải thô, độ sâu đo, độ trễ, quan trắc ≠ dự báo).

## 2. Stack kỹ thuật đã chốt
- **Workspace đồng bộ:** `terrapulse.code-workspace` mở song song cả hai repo trong Antigravity IDE (`GEMINI.md` ở repo sản phẩm tự nạp quy tắc đồng bộ).
- **Repo sản phẩm:** `terrapulse-farm-navigators`
  - `frontend/`: Trang chủ giới thiệu song ngữ `index.html` (mở `game.html` ở tab mới) + game 4 bước `game.html` dùng HTML5 / CSS / ES Modules + Leaflet + NASA GIBS WMTS tiles + `sim-core.js` (chạy tĩnh 100%, deploy GitHub Pages).
  - `farm-nav/`: Python `farmnav` (lấy dữ liệu NASA POWER API, mô phỏng đối chứng, chạy unit test).
  - `qa/`: `verify_repo.py` đối chiếu tính toàn vẹn JSON và sự trùng khớp giữa Python (`engine.py`) và JS (`sim-core.js`).

## 3. Ranh giới phạm vi (Không tự ý mở rộng)
- **Làm:** Định vị + 5 trạm châu lục, `NASA POWER` (live + fallback 2015–2024 JSON), `NASA GIBS` (NDVI/GPM/SMAP), 2 quy mô (nông hộ nhỏ 1 ha vs trang trại lớn 50 ha), Ống kính độ phân giải (50 km / 375 m / 30 m), Bẫy giải đọc dữ liệu, Cỗ máy thời gian 10 năm, Cặp song sinh khí hậu, song ngữ VI/EN.
- **Không làm:** Minigame chặt gỗ xây nhà tách rời, AR/VR nặng, multiplayer real-time, backend database phức tạp, AI chatbot sinh văn bản tự do trong game.

## 4. Nguyên tắc bắt buộc khi AI viết code hoặc tài liệu
1. Không bịa giá nông sản phi thực tế (lúa ~$0.45/kg, không để $500/kg) hoặc sai địa lý (cacao ở Tây Phi như Ghana, không gán Nam Phi).
2. Không nói vệ tinh độ ẩm đất/thực vật (SMAP, NDVI, ESI) có thể "dự báo trước bão hay lốc xoáy".
3. Sau khi sửa logic mô phỏng, phải chạy kiểm thử xác nhận không gãy test và Python/JS khớp nhau.

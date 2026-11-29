# Chuẩn bị Bảo mật & Quyền Riêng tư (`SECURITY_PREPARATION.md`)

1. **Quyền riêng tư vị trí người chơi (Geolocation):**
   - Tọa độ lấy từ `navigator.geolocation` chỉ dùng ngay trên trình duyệt để gọi `NASA POWER API` và lưu đệm cục bộ trong `localStorage`.
   - Không gửi hay lưu vị trí cá nhân người chơi về bất kỳ máy chủ bên thứ ba nào của nhóm; ghi rõ cam kết này trong ứng dụng.
2. **Quản lý mã nguồn & Token GitHub:**
   - Tuyệt đối không commit file `.env`, Personal Access Token (PAT), hoặc khóa API riêng vào Git history.
   - Chỉ sử dụng xác thực qua **Git Credential Manager** hoặc `gh auth login`.
3. **An toàn thư viện bên ngoài (Frontend):**
   - Chỉ nạp `Leaflet` từ nguồn CDN uy tín có thuộc tính `crossorigin=""`; không nhúng script theo dõi (*analytics/trackers*) hay thư viện không rõ nguồn gốc.
   - Các liên kết mở tab mới (`target="_blank"`) giữa `index.html` và `game.html` phải kèm `rel="noopener noreferrer"`.
   - Không thực thi `innerHTML` trực tiếp từ chuỗi nhập thô của người dùng để tránh XSS.

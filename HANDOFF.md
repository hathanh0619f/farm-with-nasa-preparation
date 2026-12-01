# HANDOFF — Thư mục Chuẩn bị (`farm-with-nasa-preparation`)

> **Cập nhật đồng bộ v3.0 (Nhóm SIRIUS — Farm with NASA):** Toàn bộ kiến trúc sản phẩm của **Nhóm SIRIUS** trong `../farm-with-nasa/` và tài liệu thiết kế `../FARM_WITH_NASA_THIET_KE_GAME_TOI_UU.docx` đã được đồng bộ hoàn chỉnh.

## Tóm tắt phiên bản sản phẩm hoàn thiện (`farm-with-nasa/`)
1. **Bản đồ Thế giới Vệ tinh Thực tế:** `Esri World Imagery` + `World Boundaries & Places` (tô rõ màu 5 vùng khí hậu toàn cầu ở `zoom 2–7`, phóng to `zoom 8–18` thấy rõ nhà cửa và thửa ruộng ngoài đời thật, kèm lớp dự phòng offline).
2. **Nông trại 3D Stylized (`Three.js` đóng gói cục bộ trong `frontend/vendor/`):**
   - Bỏ màn hình đăng nhập; vào game với **9 thửa ruộng trống (57 ha)** & **500 Xu**.
   - Người chơi chọn **1 giống cây** ngay trong game để gieo đồng loạt cả 9 thửa; thanh tiến độ thu hoạch chỉ hiện sau khi đã gieo giống. Nếu bỏ trống và bấm qua tuần sẽ có cảnh báo đỏ; bỏ trống đủ 7 tuần bị chấm **0/100 điểm** & **0/10 năm có lãi**.
   - Công trình hiện 3D thật trên ruộng (`🌾 Phủ rơm`, `🛡️ Bờ bao`, `❄️ Quạt làm mát chuồng`), bấm cỏ trống ngoài ruộng trồng hoa 3D (bấm vào nhà không bị hiện trồng hoa).
3. **Gameplay dựa trên Dữ liệu Vệ tinh NASA thật (2006–2025):**
   - Cân bằng nước `MOD16 ETc` vs dự báo mưa `GPM (±15%)` trên **Quỹ nước cố định 900 m³**.
   - Độ phân giải không gian `HLS 30 m` vs `MODIS 250 m` + `SMAP 5 cm` & `Thăm đồng (±3%)` ngăn sâu bệnh lây lan (`-12%/tuần`).
   - Cơ chế **Thám tử Vệ tinh (`+10 Xu`)** khi soi ảnh vệ tinh trước hành động + thẻ **Đánh giá Tuần vừa qua** ở cột phải.
4. **Báo cáo cuối mùa động & Kiểm chứng 10 năm độc lập (2006–2015):**
   - Chấm điểm 4 trụ cột: **Năng suất thật (35%) + Tiết kiệm nước (20%) + Môi trường (20%) + Ứng dụng dữ liệu NASA (25%)**, kèm **5 Huy hiệu Thành tựu** và **Bản sao Khí hậu NASA (Climate Twin)**.
   - Kiểm chứng 10 năm phát lại đúng giống cây, công trình và quyết định thật của người chơi (sau trừ chi phí vận hành).
5. **Âm thanh 2 chế độ & Kiểm thử QA:**
   - Hệ thống nhạc nền Web Audio thống nhất (`ambient` ở mọi tab; giai điệu nông trại `farm` + SFX riêng khi vào màn chơi chính), nút `🔊/🔇` đặt cạnh nút Ngày/Đêm (`🌙/☀️`).
   - Kiểm thử tự động `python qa/verify_repo.py` đạt **8/8 PASS** (đối chiếu khớp 100% giữa `farm-nav/farmnav/engine.py` và `frontend/sim-core.js`).

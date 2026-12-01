# Bản Rà soát Tài nguyên & Dữ liệu (`RESOURCE_AUDIT.md`)

**Dự án:** Farm with NASA — Nhóm 4: SIRIUS (VNU-UET & SAE)  
**Thử thách (D03 — 2025):** [NASA Farm Navigators: Using NASA Data Exploration in Agriculture](https://www.spaceappschallenge.org/2025/challenges/nasa-farm-navigators-using-nasa-data-exploration-in-agriculture/)  
**Hạn nộp chính thức:** `22:00 ngày 06/12/2026 (giờ Hà Nội)`

---

## 1. Rà soát Bộ dữ liệu NASA & Đối tác (Đã xác minh & tích hợp)

| STT | Tài nguyên / Bộ dữ liệu | Nguồn | Liên kết chính thức | Phạm vi & Biến sử dụng | Trạng thái trong v3.0 |
| --- | --- | --- | --- | --- | --- |
| 1 | **NASA POWER Project (LaRC)** | NASA | [power.larc.nasa.gov](https://power.larc.nasa.gov/) | Dữ liệu ngày thật 2006–2025 (7.305 ngày × 5 trạm): `T2M`, `T2M_MAX`, `T2M_MIN`, `PRECTOTCORR`, `RH2M`, `GWETTOP`, `GWETROOT`. Tách 2016–2025 (chơi) & 2006–2015 (Stress-Test độc lập). | Đã tích hợp (`frontend/data/regions.json`) |
| 2 | **NASA GIBS / Worldview** | NASA | [worldview.earthdata.nasa.gov](https://worldview.earthdata.nasa.gov/) | Lớp ảnh vệ tinh `MODIS_Terra_NDVI_8Day`, `IMERG_Precipitation_Rate`, `SMAP_L4_Analyzed_Root_Zone_Soil_Moisture`. | Đã đối chiếu & hiển thị lớp vệ tinh |
| 3 | **NASA GPM IMERG** | NASA | [gpm.nasa.gov/data/imerg](https://gpm.nasa.gov/data/imerg) | Quan trắc & dự báo mưa 7 ngày (±15% nhiễu mô phỏng) đối chiếu nhu cầu nước `MOD16 ETc`. | Đã tích hợp trong vòng lặp hàng tuần |
| 4 | **NASA SMAP L3 & Crop-CASMA** | NASA / USDA | [smap.jpl.nasa.gov](https://smap.jpl.nasa.gov/) · [Crop-CASMA](https://nassgeo.csiss.gmu.edu/CropCASMA/) | Độ ẩm đất lớp mặt (~5 cm); dùng dạy giới hạn độ sâu cảm biến và lý do cần **Thăm đồng (±3%)**. | Đã tích hợp + công bố giới hạn |
| 5 | **NASA HLS (30 m) vs MODIS (250 m)** | NASA / ESA | [hls.gsfc.nasa.gov](https://hls.gsfc.nasa.gov/) | So sánh độ phân giải không gian giúp phát hiện ô ruộng sâu/khô cục bộ bị MODIS 250 m làm nhòe. | Đã tích hợp Trạm Vệ tinh cột phải |
| 6 | **NASA Earthdata / MOD16 ET / NASADEM** | NASA | [earthdata.nasa.gov](https://www.earthdata.nasa.gov/) | Bốc thoát hơi tiềm năng (`MOD16 ETc`), cao độ & độ dốc địa hình (~30 m `NASADEM`), Pathfinders nông nghiệp. | Đã tích hợp & ghi nguồn tại `data.html` |
| 7 | **FAO GAEZ / EcoCrop** | FAO | [gaez.fao.org](https://gaez.fao.org/) | Ngưỡng nhiệt độ, lượng mưa & tích ôn GDD cho 16 loài cây trồng toàn cầu. | Đã tích hợp (`frontend/data/profiles.json`) |
| 8 | **Esri World Imagery & OpenStreetMap** | Esri / OSM | [openstreetmap.org](https://www.openstreetmap.org/) | Bản đồ vệ tinh độ phân giải cao (zoom 2–18) phân chia 5 vùng khí hậu + lớp dự phòng ngoại tuyến. | Đã tích hợp (`frontend/game.html`) |

---

## 2. Rà soát Công cụ, Thư viện & Môi trường Kỹ thuật

| Hạng mục | Phiên bản / Vị trí | Mục đích | Ghi chú kiểm chứng |
| --- | --- | --- | --- |
| **Three.js** | Đóng gói cục bộ tại `frontend/vendor/three.module.js` | Dựng nông trại 3D stylized 9 thửa (57 ha), công trình 3D & quả cầu Trái Đất | Không phụ thuộc CDN (`unpkg.com`), tải tức thì |
| **Leaflet** | Đóng gói cục bộ tại `frontend/vendor/leaflet.js` & `.css` | Bản đồ vệ tinh Esri + 5 vùng khí hậu + GPS | Chạy mượt ngoại tuyến & đa trình duyệt |
| **Web Audio API** | `frontend/ui-shell.js` | Nhạc nền 2 chế độ (`ambient` & `farm`) + SFX | Không dùng file MP3/WAV bên thứ ba |
| **Python (`farmnav`)** | `farm-nav/farmnav/engine.py` | Lõi mô phỏng nông học tất định | Đạt **8/8** bài test đối chiếu Python ↔ JS (`qa/verify_repo.py`) |
| **GitHub Pages CI/CD** | `.github/workflows/pages.yml` | Triển khai web tĩnh tự động từ `./frontend` | Live tại [hathanh0619f.github.io/farm-with-nasa](https://hathanh0619f.github.io/farm-with-nasa/) |

---

## 3. Rà soát Giới hạn Khoa học Bắt buộc Công bố

1. **Không phải khuyến cáo canh tác thời gian thực:** `Farm with NASA` là mô phỏng giáo dục nén thành chu kỳ 6–12 tuần.
2. **Độ trễ & Dự báo:** Dữ liệu NASA POWER là quan trắc lịch sử (độ trễ ~2–3 ngày); dự báo mưa tuần tới trong game có nhiễu mô phỏng ±15%.
3. **Lệch tỷ lệ không gian & độ sâu:** Lưới `NASA POWER` ~50 km, `MODIS` 250 m, `HLS` 30 m, `SMAP` đo lớp đất mặt ~5 cm, `T2M` đo nhiệt độ không khí ở độ cao 2 m — tất cả được giải thích minh bạch tại `frontend/data.html` và `docs/METHOD.md`.

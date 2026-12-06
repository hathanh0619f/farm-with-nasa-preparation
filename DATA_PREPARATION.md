# Chuẩn bị Dữ liệu NASA & Nguồn Khoa học (`DATA_PREPARATION.md`)

## 1. Danh mục nguồn dữ liệu sử dụng

| Bộ dữ liệu / Nguồn | Cách truy cập | Độ phân giải / Độ trễ | Dùng cho phần nào |
| :--- | :--- | :--- | :--- |
| **NASA POWER API (AG)** | REST JSON công khai, **không cần token** | Lưới ~0.5° (~50 km), độ trễ ~2–3 ngày | Khí hậu nhiều năm (Climatology) + Chuỗi ngày 2006–2025 (`T2M`, `T2M_MAX`, `T2M_MIN`, `PRECTOTCORR`, `ALLSKY_SFC_SW_DWN`, `RH2M`, `GWETTOP`, `GWETROOT`, `WS2M`) |
| **NASA GIBS (Worldview)** | WMTS Tile công khai (`GoogleMapsCompatible_Level9`) | ~250 m–10 km tùy lớp, quan trắc gần thực tế | Lớp phủ bản đồ trực quan (`MODIS_Terra_NDVI_8Day`, `IMERG_Precipitation_Rate`, `SMAP_L4_Analyzed_Root_Zone_Soil_Moisture`) |
| **GPM IMERG & SMAP** | Tham chiếu qua `POWER` / `GIBS` / `AppEEARS` | SMAP ~9–36 km, đo lớp mặt ~5 cm | Bối cảnh mưa cực đoan Châu Á/Châu Mỹ & bẫy độ sâu ẩm đất 5 cm |
| **ESI / OpenET** | Tài liệu NASA Extreme Heat & Drought Pathfinders | 30 m (OpenET) / vài km (ALEXI ESI) | Bối cảnh cảnh báo sớm căng thẳng bay hơi ở Châu Âu & Châu Đại Dương |
| **NASADEM / SRTM** | Độ cao & độ dốc tham chiếu vùng | 30 m | Đánh giá rủi ro úng trũng và rửa trôi theo độ dốc |
| **FAO EcoCrop** | Hồ sơ yêu cầu sinh thái cây trồng | Cấp loài cây | So khớp điểm phù hợp cây trồng (`profiles.json`) |

## 2. Quy tắc dự phòng rủi ro API khi Demo & Thuyết trình
1. **Rate limit / CORS khi gọi từ trình duyệt:**
   - Mọi lượt gọi `NASA POWER` trên trình duyệt phải lưu đệm vào `localStorage` theo tọa độ làm tròn 2 chữ số thập phân.
   - Đóng gói sẵn dữ liệu thật 20 năm (2006–2025) cho **10 trạm toàn cầu trên 5 châu lục** (`frontend/data/stations/*.json` và `regions.json`) để game luôn chạy 100% kể cả khi mạng phòng thuyết trình bị chập chờn hoặc mất mạng.
2. **Nguyên tắc FAIR & CARE:**
   - Trích dẫn nguồn rõ ràng cho mọi dữ liệu mở (FAIR).
   - Tôn trọng tri thức canh tác bản địa theo từng vùng (ví dụ mô hình lúa–vịt ĐBSCL, cacao tán che Tây Phi) theo tinh thần CARE.

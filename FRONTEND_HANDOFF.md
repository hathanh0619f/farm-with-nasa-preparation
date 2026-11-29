# Phiếu Bàn giao Engine ↔ Frontend (`FRONTEND_HANDOFF.md`)

## 1. Hợp đồng Dữ liệu JSON
* **`frontend/data/profiles.json`** (kiểm tra theo `contracts/crop_profile.schema.json`):
  * `crops[]`: bắt buộc có `id`, `name.{en,vi}`, `temp_opt_c`, `rain_season_mm`, `gdd_base_c`, `gdd_maturity`, `root_depth_cm`, `price_per_kg_usd`, `drought_sensitivity_by_week` (12 phần tử).
  * `livestock[]`: bắt buộc có `id`, `name.{en,vi}`, `thi_comfort_max`, `thi_severe`, `base_output_usd_per_ha`, `organic_manure_bonus`.
* **`frontend/data/regions.json`** (kiểm tra theo `contracts/scenario.schema.json`):
  * 5 trạm châu lục, mỗi trạm có `climatology` (12 tháng) và `seasons_by_year` cho 10 năm (`2015`–`2024`), mỗi năm 12 tuần (`t2m_c`, `rain_mm`, `solar_mj_m2`, `rh_pct`, `gwetroot`).

## 2. Yêu cầu hiển thị tối thiểu trên UI
1. **Không ẩn số liệu thô hoặc giới hạn:** Mọi màn chơi phải hiển thị dải bất định (±%) gắn với *Ống kính Độ phân giải*.
2. **Tách biệt nhãn khoa học:** Ghi rõ *"Quan trắc NASA POWER (đã xảy ra)"* vs *"Dự báo mô phỏng (có nhiễu)"*.
3. **Bẫy Dữ liệu chủ động:** Phải gọi `detectDataTraps(...)` trước khi người chơi bấm sang tuần mới để hiển thị cảnh báo đúng lúc.
4. **Song ngữ VI/EN:** Mọi nhãn UI chính và Từ điển Khoa học phải chuyển đổi được giữa tiếng Việt và tiếng Anh.

# Nền tảng Lý thuyết Khoa học (`THEORY_PRIMER.md`)

Tài liệu giải thích ngắn gọn các khái niệm viễn thám và nông học để cả đội hiểu thống nhất trước khi code và thuyết trình.

## 1. Vì sao độ phân giải vệ tinh (`50 km` vs `375 m` vs `30 m`) quan trọng?
- Một ô lưới `NASA POWER` (~50 km × 50 km = 250.000 ha) gộp trung bình cả sông, đô thị, rừng và đồng ruộng.
- Một **nông hộ 1 ha** nằm lọt thỏm trong ô đó sẽ gặp **dải bất định lớn** khi dùng dữ liệu lưới thô, khác hẳn trang trại công nghiệp rộng hàng trăm ha hay khi chuyển sang ảnh `Landsat/HLS` 30 m.

## 2. Tại sao SMAP (~5 cm) và T2M (2 m) dễ bị hiểu nhầm?
- **SMAP:** Sóng vi ba L-band chỉ xuyên qua khoảng **5 cm lớp đất mặt**. Sau một cơn mưa rào nhẹ, lớp mặt có thể rất ẩm trong khi tầng rễ sâu (60–120 cm của ngô, nho, cacao) vẫn khô.
- **T2M:** Nhiệt độ không khí ở độ cao **2 m** ngoài trời thoáng khác với nhiệt độ bức xạ bề mặt đất (`LST`) hay cảm giác ngột ngạt tích tụ trong chuồng trại (`THI`).

## 3. Các công thức cốt lõi trong Engine
- **GDD (Growing Degree Days):** $\text{GDD}_{\text{tuần}} = 7 \times \max(0, T_{2m} - T_{\text{base}})$.
- **THI (Thom, 1959):** $\text{THI} = (1.8T + 32) - (0.55 - 0.0055 \cdot RH)(1.8T - 26)$.
  - Dưới 72: Thoải mái | 72–78: Stress nhẹ | 78–89: Stress vừa | Trên 89: Nguy hiểm.
- **Hệ số Bền vững (0.5 – 1.5):** Kết hợp Hiệu quả nước (35%), Sức khỏe đất (35%) và Không ô nhiễm dòng chảy (30%).

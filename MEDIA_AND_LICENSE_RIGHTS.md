# Quyền Sử dụng Ảnh, Nhạc, Mã nguồn & Dữ liệu (`MEDIA_AND_LICENSE_RIGHTS.md`)

**Dự án:** Farm with NASA — Nhóm 4: SIRIUS (VNU-UET & SAE)  
**Cập nhật:** 02/12/2026 · Áp dụng cho cả repo sản phẩm `farm-with-nasa` và bộ hồ sơ nộp học phần D03 / SEPA.

---

## 1. Bản quyền Mã nguồn & Thư viện Mở

| Thành phần | Giấy phép | Nguồn / Tác giả | Quyền sử dụng & Điều kiện |
| --- | --- | --- | --- |
| Mã nguồn `Farm with NASA` (`frontend/`, `farm-nav/`, `qa/`) | **MIT License** | Nhóm 4 — SIRIUS | Mở hoàn toàn theo [LICENSE](https://github.com/hathanh0619f/farm-with-nasa/blob/main/LICENSE) |
| **Three.js** (`frontend/vendor/three.module.js`) | **MIT License** | [threejs.org](https://threejs.org/) | Đóng gói cục bộ phục vụ render 3D giáo dục, giữ nguyên copyright notice |
| **Leaflet** (`frontend/vendor/leaflet.js`, `.css`) | **BSD-2-Clause** | [leafletjs.com](https://leafletjs.com/) | Đóng gói cục bộ phục vụ bản đồ tương tác |
| **Python Standard Library (`unittest`)** | **PSF License** | Python Software Foundation | Dùng cho lõi mô phỏng và bộ kiểm thử `qa/verify_repo.py` |

---

## 2. Bản quyền Hình ảnh, Mô hình 3D & Âm thanh

- **Mô hình 3D (`frontend/farm-3d.js`):** 100% được dựng bằng hình học thủ tục (*procedural geometry*) của `Three.js` (9 thửa ruộng, nhà mái cam, chuồng đỏ, phủ rơm, bờ bao, quạt làm mát, hoa đồng cỏ 3D). **Không** tải hay sử dụng mô hình 3D có bản quyền từ bên thứ ba.
- **Âm thanh & Nhạc nền (`frontend/ui-shell.js`):** 100% được tổng hợp trực tiếp trên trình duyệt bằng **Web Audio API** (nhạc nền *ambient*, giai điệu *farm* và hiệu ứng SFX). **Không** sử dụng file nhạc/âm thanh thương mại hay có bản quyền bên ngoài.
- **Ảnh chụp minh họa (`frontend/assets/`, `03_Minh_hoa`):** Tự chụp trực tiếp từ giao diện chạy thật của Web Game *Farm with NASA* v3.0 và hình minh họa do thành viên nhóm tự thiết kế (Như Ý).
- **Quy định về Logo NASA:** **Không sử dụng logo chính thức của NASA** trong ứng dụng, slide hay báo cáo. Tài liệu giữ tuyên bố miễn trừ: *"No NASA logos are used, and NASA has not endorsed this project."*

---

## 3. Giấy phép Dữ liệu Khoa học & Bản đồ

- **Dữ liệu mở NASA (POWER, GIBS/Worldview, GPM IMERG, SMAP, HLS, NASADEM, Earthdata):** Dữ liệu công cộng (*Public Domain / Open Data*) của NASA; sử dụng kèm trích dẫn nguồn đầy đủ theo chính sách NASA Earthdata và nguyên tắc **FAIR & CARE**.
- **FAO GAEZ / EcoCrop:** Tham chiếu ngưỡng sinh thái cây trồng cho mục đích giáo dục phi thương mại (trích dẫn [gaez.fao.org](https://gaez.fao.org/)).
- **Esri World Imagery & OpenStreetMap:** Hiển thị bản đồ vệ tinh và lớp nền qua `Leaflet`, giữ nguyên dòng ghi nhận bản quyền (*attribution*) hiển thị ở góc dưới bản đồ theo điều khoản dịch vụ.
- **Tài liệu khoa học:** Trích dẫn rõ Thom, E. C. (1959) cho chỉ số nhiệt ẩm vật nuôi (THI).

---

## 4. Minh bạch Sử dụng AI

Chi tiết vai trò con người và công cụ AI được công bố công khai tại [docs/AI_DISCLOSURE.md](https://github.com/hathanh0619f/farm-with-nasa/blob/main/docs/AI_DISCLOSURE.md) trong repo sản phẩm chính.

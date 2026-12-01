# Phân công Nhóm 4 — SIRIUS (`TEAM_ASSIGNMENT.md`)

**Đơn vị:** Trường Đại học Công nghệ - ĐHQGHN (VNU-UET) & Viện Công nghệ Hàng không Vũ trụ (SAE)  
**Mã thử thách:** D03 — *NASA Farm Navigators: Using NASA Data Exploration in Agriculture (2025)*  
**Hạn nộp chính thức:** **22:00 ngày 06/12/2026 (giờ Hà Nội)** *(Chốt kiểm tra thư mục Drive trước 20:00 ngày 06/12/2026)*  
**Đồng bộ từ:** [Bảng PHÂN CÔNG SIRIUS (Google Sheets)](https://docs.google.com/spreadsheets/d/1XFyamr0t7adyBcpMK_5qNmyOfTLwtsuUFzyNXl0AfJw/edit) · [Thư mục Drive FARM WITH NASA](https://drive.google.com/drive/folders/1KkHNBu1oTxGvo8OYZ4JlojoD8Zk_Dq4Y)

---

## 1. Bảng Phân công 8 Thành viên Nhóm SIRIUS

| STT | Thành viên | Đăng ký / Vai trò chính | Đầu ra phụ trách | Thư mục lưu trữ / Kiểm tra |
| --- | --- | --- | --- | --- |
| 1 | **Nguyễn Nam Anh** | Backend & Logic (BE) | Lõi tính toán Python (`farm-nav/farmnav/engine.py`), hợp đồng dữ liệu (`contracts/`), đầu ra mẫu đối chiếu QA 8/8 & hỗ trợ tích hợp | GitHub `farm-with-nasa` · Cả nhóm kiểm tra |
| 2 | **Nguyễn Phương Thảo** | Frontend, Tích hợp & QA (FE) | Dựng giao diện web 3D (`frontend/`), ghép FE + BE (`sim-core.js`), tự kiểm thử bản chung, ghi nhật ký lỗi & deploy GitHub Pages | GitHub `farm-with-nasa` · Cả nhóm kiểm tra |
| 3 | **Nguyễn Hoàng Mai** | Dữ liệu & nguồn · Video mở đầu | Tìm & phân loại nguồn NASA, ghi giới hạn dữ liệu, kiểm chứng trên FE demo; dựng video mở đầu (intro) cho web | `PREPARETION` · Cả nhóm kiểm tra |
| 4 | **Nguyễn Quang Thanh** | Dữ liệu & nguồn | Tìm nguồn NASA đáng tin, phân loại biến & đơn vị, kiểm thử dữ liệu thật trên FE demo & đối chiếu sai khác | `PREPARETION` · Cả nhóm kiểm tra |
| 5 | **Vũ Nguyễn Ngọc Linh** | Nội dung, Báo cáo & Thuyết trình | Tổng hợp báo cáo PDF, soạn kịch bản thuyết trình tiếng Anh & bảng 8 trường nộp bài NASA/SEPA | `PREPARETION` · Cả nhóm kiểm tra |
| 6 | **Đặng Hoài Quyên** | PowerPoint | Thiết kế & xuất bản PowerPoint (`7–10 slide`, khuyến nghị 7 slide gọn chuẩn SEPA) | `POWERPOINT & VIDEO  DEMO` · Cả nhóm kiểm tra |
| 7 | **Nguyễn Thị Minh Tú** | Video sản phẩm | Dựng video giới thiệu sản phẩm (`30s – 1p`), đề xuất tên nhóm SIRIUS & tổ chức bình chọn | `POWERPOINT & VIDEO  DEMO` · Cả nhóm kiểm tra |
| 8 | **Nguyễn Trần Như Ý** | Logo & Hình ảnh minh họa | Thiết kế logo web SIRIUS, tổng hợp bộ hình ảnh minh họa game nông trại và ghi đầy đủ nguồn | `PREPARETION` · Cả nhóm kiểm tra |

---

## 2. Luồng Phối hợp & Bàn giao của Nhóm

1. **Song song FE demo – Dữ liệu – BE:** Thảo dựng khung ứng dụng FE; Hoàng Mai và Quang Thanh phân loại, sắp xếp dữ liệu NASA; Nam Anh phát triển logic BE song song.
2. **Kiểm chứng dữ liệu trên FE demo:** Thảo bàn giao FE demo để Hoàng Mai và Quang Thanh chạy thử dữ liệu thật và ghi chú kết quả/sai khác.
3. **Ghép FE + BE & Đối chiếu QA:** Thảo nối FE với logic BE của Nam Anh, tự test một lượt rồi ghép bản chung v3.0. Cả nhóm kiểm tra tổng thể và đối chiếu kết quả giữa Python và JS (`qa/verify_repo.py` — 8/8 pass).
4. **Hoàn thiện Hồ sơ & Truyền thông song song:** Ngọc Linh, Hoài Quyên, Minh Tú và Như Ý chuẩn bị kịch bản thuyết trình tiếng Anh, slide PowerPoint, video demo và bộ ảnh/logo cập nhật theo bản v3.0 đã kiểm chứng.

---

## 3. Liên kết Tài nguyên Tập trung

- **Thư mục Drive gốc:** [FARM WITH NASA](https://drive.google.com/drive/folders/1KkHNBu1oTxGvo8OYZ4JlojoD8Zk_Dq4Y) (`MAIN REQUIREMENT/`, `POWERPOINT & VIDEO  DEMO/`, `PREPARETION/`, `PRODUCT/`)
- **Live Web Game 3D:** [https://hathanh0619f.github.io/farm-with-nasa/](https://hathanh0619f.github.io/farm-with-nasa/) (Quick Demo: [game.html?demo=1](https://hathanh0619f.github.io/farm-with-nasa/game.html?demo=1))
- **Repo sản phẩm chính:** [https://github.com/hathanh0619f/farm-with-nasa](https://github.com/hathanh0619f/farm-with-nasa)
- **Repo chuẩn bị:** [https://github.com/hathanh0619f/farm-with-nasa-preparation](https://github.com/hathanh0619f/farm-with-nasa-preparation)

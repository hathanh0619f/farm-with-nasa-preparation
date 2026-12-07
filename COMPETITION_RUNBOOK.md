# Lộ trình Triển khai Bài thi Giữa kỳ 2 Tuần & Thuyết trình (`COMPETITION_RUNBOOK.md`)

> Bối cảnh thực tế: Đây là **bài thi giữa kỳ môn Giới thiệu Hàng không Vũ trụ** (thời gian làm & nộp **2 tuần**, hạn nộp **22:00 ngày 06/12/2026**, sau đó **thuyết trình trên lớp**), không phải hackathon thi trực tiếp 48 giờ. Do đó công việc được chia theo các mốc tuần song song, không tách "trước giờ thi / trong giờ thi".

## Tuần 1 (Ngày 1–3): Khởi động, Phân công 8 thành viên & Khóa Hợp đồng Dữ liệu
- Chạy kiểm tra công cụ trên máy thành viên (`practice-power-check/`).
- Xác nhận repo sản phẩm `farm-with-nasa`, nhánh `main`, quyền push của nhóm và thư mục Drive `FARM WITH NASA`.
- Khóa schema JSON (`profiles.json`, `regions.json`, `frontend/data/stations/*.json`) và hoàn thiện danh mục nguồn NASA thật (2006–2025).

## Tuần 1 (Ngày 4–7): Phát triển Song song Backend · Frontend · Dữ liệu
- **Backend & Logic (Nam Anh):** Hoàn thiện lõi `farm-nav/farmnav/` (`engine.py`, `climate.py`, `traps.py`, `stress_test.py`) và bộ dữ liệu 10 trạm toàn cầu 2006–2025.
- **Dữ liệu NASA & Nguồn (Hoàng Mai, Quang Thanh):** Phân loại nguồn thật/mô phỏng, kiểm chứng đơn vị, giới hạn mô hình; Hoàng Mai chuẩn bị video intro Ngày/Đêm (`intro_day.mp4`, `intro_night.mp4`).
- **Frontend & Giao diện (Phương Thảo):** Dựng trang mở đầu (`index.html`), trang chủ (`home.html`), màn chơi 3D (`game.html`), `data.html`, `api.html`, tích hợp `sim-core.js` và bộ ảnh/logo SIRIUS (`sirius_logo.png`, `sirius_favicon.png`, ảnh 8 thành viên).

## Tuần 2 (Ngày 8–12): Tích hợp, Kiểm thử QA & Hoàn thiện Truyền thông
- Chạy `python qa/verify_repo.py` kiểm tra khớp 100% giữa Python và JS (**8/8 PASS**).
- Kiểm thử thực tế trên trình duyệt: bản đồ Esri + NASA GIBS/SMAP/GPM khi phóng to/thu nhỏ, 4 chế độ chơi, chế độ Cơ bản/Chuyên nghiệp, và kịch bản ngắt mạng fallback.
- **Hồ sơ, Slide & Video (Ngọc Linh, Hoài Quyên, Minh Tú, Như Ý):** Hoàn thiện báo cáo PDF, bảng nộp EN (`SUBMISSION_FORM_EN.md`), bộ slide trình bày (`7–10 slide`), video demo (`30s–1p`), logo & bộ ảnh minh họa đồng bộ với sản phẩm thực tế.

## Giai đoạn Chốt nộp & Thuyết trình trên lớp (Ngày 13–14)
- **Feature Freeze** và rà soát toàn bộ thư mục Drive + repo GitHub trước hạn nộp **22:00 ngày 06/12/2026**.
- Push bản cuối lên GitHub → kiểm tra bản live trên **GitHub Pages** (`https://hathanh0619f.github.io/farm-with-nasa/`).
- **Diễn tập thuyết trình trên lớp:** Chạy thử live Quick Demo (`game.html?demo=1`), kiểm tra trình chiếu slide, video demo và phân công phần trình bày + trả lời hỏi đáp giảng viên cho từng thành viên.

# Runbook Điều phối Trong Giờ Thi (`COMPETITION_RUNBOOK.md`)

## Mốc 0–2 giờ: Kickoff & Khóa Hợp đồng
- Chạy kiểm tra công cụ trên tất cả máy thành viên (`practice-power-check/`).
- Xác nhận repo sản phẩm `farm-with-nasa`, nhánh `main`, quyền push của từng người.
- Khóa schema JSON (`profiles.json`, `regions.json`) — không tự ý đổi tên trường sau giờ thứ 4.

## Mốc 2–16 giờ: Phát triển Song song 2 Nhánh
- **Nhánh Engine/Data:** Hoàn thiện dữ liệu thật 5 châu lục từ `NASA POWER`, kiểm thử `farm-nav/tests/`.
- **Nhánh Frontend/UX:** Dựng luồng 4 màn hình, tích hợp Leaflet + GIBS, ruộng 2.5D và bảng quyết định.
- **Checkpoint giữa giờ:** Ghép `sim-core.js` với giao diện, chạy `python qa/verify_repo.py` kiểm tra khớp 100% với Python.

## Mốc 16–30 giờ: Đóng băng tính năng & Kiểm thử thực tế
- **Hạn nộp chính thức:** **22:00 ngày 06/12/2026 (10h tối 06/12/2026, giờ Hà Nội)** — **Feature Freeze** trước hạn nộp ít nhất 4–6 tiếng (trước 16:00–18:00 ngày 06/12/2026) và chốt thư mục Drive trước 20:00 ngày 06/12/2026.
- Nhờ 3–5 người không thuộc nhóm chơi thử trong 3 phút xem có hiểu ngay mà không cần giải thích miệng không.
- Kiểm tra tình huống ngắt mạng / chặn `power.larc.nasa.gov`: đảm bảo game tự fallback mượt sang `regions.json`.

## Mốc cuối: Deploy & Nộp bài
- Push lên GitHub → kiểm tra bản live trên **GitHub Pages**.
- Quay video demo 2–3 phút (quay trực tiếp màn hình chơi thật, không dùng slide tĩnh hoàn toàn).
- Kiểm tra lại phần công bố AI (`docs/AI_DISCLOSURE.md`) và nguồn dữ liệu (`docs/CREDITS.md`) trước khi bấm Submit.

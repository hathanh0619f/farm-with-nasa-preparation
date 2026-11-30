# Vai trò 4: Integration & Deployment (`integration.md`)

## Nhiệm vụ cốt lõi
- Bảo đảm `farm-nav/farmnav/engine.py` (Python) và `frontend/sim-core.js` (JS) sử dụng cùng công thức và cho kết quả giống nhau.
- Quản lý nhánh Git, merge PR sạch sẽ, giữ cấu trúc repo gọn đúng chuẩn Space Apps.
- Thiết lập `.github/workflows/pages.yml` để đẩy bản build tĩnh lên **GitHub Pages** (HTTPS cho phép Geolocation).

## Tiêu chí nghiệm thu
- Mọi commit lên `main` đều pass `python qa/verify_repo.py`.
- Link GitHub Pages hoạt động công khai, mở được cả `index.html` (Trang chủ) lẫn `game.html` (Game 4 bước), load được `profiles.json` và `regions.json`.
- Quy tắc `GEMINI.md` và workspace `farm-with-nasa.code-workspace` được giữ đồng bộ giữa 2 repo.

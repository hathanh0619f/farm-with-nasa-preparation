# Vai trò 2: Backend & Data Pipeline (`backend-data.md`)

## Tuần 1 · Khởi động & Chuẩn bị Dữ liệu
- Chạy thử `practice-power-check/check_env.py` để xác nhận kết nối tới `power.larc.nasa.gov`.
- Nắm vững cấu trúc API `temporal/climatology/point` và `temporal/daily/point` (`community=AG`).

## Tuần 1–2 · Triển khai & Kiểm chứng
- Chạy `farm-nav/scripts/fetch_sample_data.py` tạo `frontend/data/regions.json` và các shard theo trạm `frontend/data/stations/*.json` (10 trạm toàn cầu × 20 năm 2006–2025).
- Hoàn thiện các hàm trong `farm-nav/farmnav/` (`engine.py`, `climate.py`, `traps.py`, `stress_test.py`) và chạy `unittest`.

## Tiêu chí nghiệm thu
- `python -m unittest discover -s farm-nav/tests -v` đạt `OK` không lỗi.
- Đủ dữ liệu 10 trạm trên 5 châu lục × 20 năm (2006–2025) và `python qa/verify_repo.py` đạt 8/8 PASS.

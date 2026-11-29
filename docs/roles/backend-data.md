# Vai trò 2: Backend & Data Pipeline (`backend-data.md`)

## Việc chuẩn bị trước giờ thi
- Chạy thử `practice-power-check/check_env.py` để xác nhận kết nối tới `power.larc.nasa.gov`.
- Nắm vững cấu trúc API `temporal/climatology/point` và `temporal/daily/point` (`community=AG`).

## Việc đầu tiên trong giờ thi
- Chạy `farm-nav/scripts/fetch_sample_data.py` tạo `frontend/data/regions.json`.
- Hoàn thiện các hàm trong `farm-nav/farmnav/` (`engine.py`, `climate.py`, `traps.py`, `stress_test.py`) và chạy `unittest`.

## Tiêu chí nghiệm thu
- `python -m unittest discover -s farm-nav/tests -v` đạt `OK` không lỗi.
- `regions.json` có đủ 5 trạm châu lục × 10 năm (2015–2024) × 12 tuần.

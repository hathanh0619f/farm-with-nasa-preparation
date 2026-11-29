# Đề xuất Kiến trúc Hệ thống (`ARCHITECTURE_PROPOSAL.md`)

## 1. Sơ đồ Luồng Dữ liệu & Trải nghiệm

```mermaid
flowchart TD
  U[Người chơi / Trình duyệt] -->|Geolocation / Click bản đồ| L[Leaflet + NASA GIBS Tiles]
  U -->|Chọn 5 trạm Châu lục| R[regions.json: NASA POWER 2015-2024]
  L -->|Tọa độ tùy chọn| P[NASA POWER Live API + localStorage Cache]
  P --> E[sim-core.js: Engine 12 tuần + Bẫy Dữ liệu]
  R --> E
  E --> UI[Màn hình Kép: Bản đồ Vệ tinh × Ruộng 2.5D × Stress-Test 10 năm]
  PY[farm-nav Python Pipeline] -->|Fetch & Test đối chứng| R
  QA[qa/verify_repo.py] -->|Kiểm tra khớp Python vs JS| PY
  QA --> E
```

## 2. Quyết định Kiến trúc Trọng tâm
- **Dual-Engine Parity (`engine.py` ↔ `sim-core.js`):** Logic tính toán viết song song bằng Python (để kiểm thử tự động & tái lập) và JavaScript ES Module (để chạy mượt trên GitHub Pages không cần server).
- **Precomputed + Live Hybrid:** 5 trạm chiến dịch có sẵn 10 năm dữ liệu thật trong `regions.json` (bất tử khi demo), đồng thời bất kỳ tọa độ nào trên thế giới đều có thể gọi live `NASA POWER Climatology`.
- **Zero-Build Frontend (`index.html` → `game.html`):** Trang chủ `frontend/index.html` giới thiệu tổng quan dự án song ngữ VI/EN và mở màn chơi 4 bước tại `frontend/game.html` ở tab mới; không phụ thuộc bundler nặng hay database, dễ sửa và triển khai nhanh lên GitHub Pages.

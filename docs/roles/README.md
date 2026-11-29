# 6 Vai trò & Quy trình Bàn giao (`docs/roles/README.md`)

Mỗi vai trò không gắn cứng tên cá nhân để nhóm tự nhận việc linh hoạt khi bắt đầu.

| Vai trò | Tài liệu | Bàn giao chính | Người kiểm chéo |
| :--- | :--- | :--- | :--- |
| **1. Sources** | [sources.md](sources.md) | Hồ sơ cây/con FAO EcoCrop, giới hạn NASA, nguồn FAIR/CARE | Backend kiểm schema; QA kiểm nhãn UI |
| **2. Backend/Data** | [backend-data.md](backend-data.md) | `regions.json` (NASA POWER 2015–2024), `farmnav/` engine | Integration duyệt contract; QA kiểm unit test |
| **3. Frontend/UX** | [frontend-ux.md](frontend-ux.md) | Giao diện 4 bước, Leaflet + GIBS, ruộng 2.5D, song ngữ VI/EN | Integration ghép nhánh; QA test trình duyệt |
| **4. Integration** | [integration.md](integration.md) | Đồng bộ `engine.py` ↔ `sim-core.js`, GitHub Pages deploy | QA chạy `verify_repo.py` trên bản mới |
| **5. QA** | [qa.md](qa.md) | Kết quả `verify_repo.py`, test không mạng/CORS, playtest 3–5 người | Sources rà lại con số khoa học |
| **6. Demo/Submit** | [demo-submission.md](demo-submission.md) | Video demo 2–3 phút, bài nộp Space Apps, AI disclosure | Team Owner kiểm tra lần cuối & nộp |

## Mẫu biên bản bàn giao nhanh

```text
Role / Owner / Receiver / Reviewer:
Input path or commit:
Output path or URL / commit:
Verification command & observed result:
Status (not started | in progress | blocked | ready for review | verified):
Open risks / next action:
```

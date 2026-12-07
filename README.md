# Chuẩn bị Bài thi Giữa kỳ — Dự án Farm with NASA (Nhóm 4 · SIRIUS)

**Tài liệu chuẩn bị, điều phối nhóm (kế hoạch 2 tuần làm & nộp, sau đó thuyết trình) và rà soát khoa học** cho bài thi giữa kỳ môn **Giới thiệu Hàng không Vũ trụ** (Viện Công nghệ Hàng không Vũ trụ — VNU-UET), phát triển theo đề tài **[NASA Farm Navigators: Using NASA Data Exploration in Agriculture](https://www.spaceappschallenge.org/2025/challenges/nasa-farm-navigators-using-nasa-data-exploration-in-agriculture/)**.

* **Repo sản phẩm chính:** [`farm-with-nasa`](https://github.com/hathanh0619f/farm-with-nasa) (Live 3D Web Game: [GitHub Pages](https://hathanh0619f.github.io/farm-with-nasa/) · [Quick Demo](https://hathanh0619f.github.io/farm-with-nasa/game.html?demo=1) · QA 8/8 pass).
* **Repo chuẩn bị này (`farm-with-nasa-preparation`):** Chứa phân công 8 thành viên Nhóm 4 — SIRIUS, kế hoạch triển khai 2 tuần, bộ tài liệu yêu cầu nộp bài & rubric chấm điểm, bản rà tài nguyên, công bố bản quyền ảnh/nhạc/mã, bối cảnh AI, lộ trình làm bài & thuyết trình và script kiểm tra công cụ.
* **Hạn nộp học phần chính thức:** **22:00 ngày 06/12/2026 (giờ Hà Nội)** *(chốt kiểm tra Drive trước 20:00 ngày 06/12/2026)*.

---

## Bắt đầu trong 2 phút

1. **Mở gói chuẩn bị theo 6 vai trò:** [docs/roles/README.md](docs/roles/README.md) — quy định rõ mỗi vai đọc gì, bàn giao gì, ai kiểm chéo trước khi ghép.
2. **Nạp bối cảnh cho AI ở phiên chat mới:** Tải [BOI_CANH_AI.md](BOI_CANH_AI.md) vào đầu phiên chat rồi giao đúng một nhiệm vụ cụ thể trong [KE_HOACH_NHOM.md](KE_HOACH_NHOM.md).
3. **Kiểm tra yêu cầu đề & nguồn dữ liệu:**
   * Đối chiếu đề chính thức: [docs/official-challenge-check.md](docs/official-challenge-check.md)
   * Nguồn NASA & giấy phép: [DATA_PREPARATION.md](DATA_PREPARATION.md)
   * Lý thuyết khoa học & công thức: [docs/architecture-proposal/THEORY_PRIMER.md](docs/architecture-proposal/THEORY_PRIMER.md)
4. **Chuẩn bị kỹ thuật & vận hành:**
   * Kiến trúc tổng thể: [docs/architecture-proposal/ARCHITECTURE_PROPOSAL.md](docs/architecture-proposal/ARCHITECTURE_PROPOSAL.md)
   * Hợp đồng bàn giao Frontend/Engine: [FRONTEND_HANDOFF.md](FRONTEND_HANDOFF.md)
   * Lộ trình triển khai 2 tuần & thuyết trình: [COMPETITION_RUNBOOK.md](COMPETITION_RUNBOOK.md)
   * Hosting & Bảo mật: [HOSTING_PLAN.md](HOSTING_PLAN.md) · [SECURITY_PREPARATION.md](SECURITY_PREPARATION.md)
5. **Kiểm tra máy & API đầu kỳ:** Chạy thử [practice-power-check/README.md](practice-power-check/README.md) để xác nhận `Python`, `Node.js`, `Git` và `NASA POWER API` hoạt động bình thường trên máy thành viên.

---

## Cấu trúc thư mục

| Đường dẫn | Mục đích |
| :--- | :--- |
| `TEAM_ASSIGNMENT.md` | Bảng phân công 8 thành viên Nhóm 4 — SIRIUS, luồng phối hợp & liên kết tập trung |
| `KE_HOACH_NHOM.md` | Mục tiêu, phạm vi (Bắt buộc / Nên có / Không làm), mô hình game hợp nhất & lịch trình (hạn 22:00 06/12/2026) |
| `RESOURCE_AUDIT.md` | Bản rà soát toàn bộ tài nguyên NASA, thư viện đóng gói cục bộ & giới hạn khoa học |
| `MEDIA_AND_LICENSE_RIGHTS.md` | Công bố quyền sử dụng mã nguồn MIT, ảnh, mô hình 3D, Web Audio, dữ liệu NASA/FAO/Esri & quy định không dùng logo NASA |
| `docs/submission/` | Bộ hồ sơ nộp bài chính thức: `NASA_Project_Submission_Guide.pdf`, `Huong_dan_nop_va_trinh_bay.pdf`, `Timeline_cua_nhom_SIRIUS.pdf`, `NASA_Judging_and_Awards_Rubric_GV.pdf`, `KE_HOACH_FARM_WITH_NASA_SIRIUS.pdf`, `SUBMISSION_FORM_EN.md` |
| `BOI_CANH_AI.md` | Prompt bối cảnh chuẩn cho trợ lý AI, kèm quy tắc trung thực khoa học |
| `PREPARATION.md` · `COMPETITION_RUNBOOK.md` | Checklist chuẩn bị bài thi giữa kỳ 2 tuần & lộ trình phối hợp đến ngày thuyết trình |
| `DATA_PREPARATION.md` · `FRONTEND_HANDOFF.md` | Rà soát API/bộ dữ liệu NASA & quy chuẩn dữ liệu trao đổi giữa Engine và Web UI |
| `HOSTING_PLAN.md` · `SECURITY_PREPARATION.md` | Phương án deploy GitHub Pages không backend nặng & bảo mật vị trí/token |
| `docs/official-challenge-check.md` | Bảng rà soát toàn bộ *Objectives*, *Potential Considerations*, *Pitfalls* của đề |
| `docs/architecture-proposal/` | Sơ đồ kiến trúc & tài liệu nền tảng lý thuyết nông học/viễn thám |
| `docs/roles/` | 6 gói hướng dẫn vai trò + mẫu biên bản bàn giao + `CHECKPOINTS.md` |
| `practice-power-check/` | Bài kiểm tra nhanh môi trường (`Python`, `Node`, `NASA POWER API`) |

Trạng thái hiện tại và các đầu việc cần chốt: xem [HANDOFF.md](HANDOFF.md).

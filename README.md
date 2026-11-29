# Chuẩn bị NASA Space Apps — Dự án TerraPulse: Farm Navigators

**Tài liệu chuẩn bị, điều phối nhóm và rà soát khoa học trước & trong giờ thi** cho thử thách **[NASA Farm Navigators: Using NASA Data Exploration in Agriculture](https://www.spaceappschallenge.org/2025/challenges/nasa-farm-navigators-using-nasa-data-exploration-in-agriculture/)**.

* **Repo sản phẩm chính:** `terrapulse-farm-navigators` (chứa web game `frontend/`, engine mô phỏng `farm-nav/`, schemas `contracts/`, và kiểm thử `qa/`).
* **Repo chuẩn bị này (`terrapulse-space-apps-preparation`):** Chứa kế hoạch nhóm, bối cảnh nạp cho AI, rà soát dữ liệu NASA, phân vai 6 luồng việc, runbook giờ thi, kế hoạch hosting/bảo mật và script kiểm tra công cụ trước khi bước vào hackathon.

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
   * Runbook trong giờ thi: [COMPETITION_RUNBOOK.md](COMPETITION_RUNBOOK.md)
   * Hosting & Bảo mật: [HOSTING_PLAN.md](HOSTING_PLAN.md) · [SECURITY_PREPARATION.md](SECURITY_PREPARATION.md)
5. **Kiểm tra máy & API trước giờ G:** Chạy thử [practice-power-check/README.md](practice-power-check/README.md) để xác nhận `Python`, `Node.js`, `Git` và `NASA POWER API` hoạt động bình thường trên máy thành viên.

---

## Cấu trúc thư mục

| Đường dẫn | Mục đích |
| :--- | :--- |
| `KE_HOACH_NHOM.md` | Mục tiêu, phạm vi (Bắt buộc / Nên có / Không làm), mô hình game hợp nhất & lịch trình |
| `BOI_CANH_AI.md` | Prompt bối cảnh chuẩn cho trợ lý AI, kèm quy tắc trung thực khoa học |
| `PREPARATION.md` · `COMPETITION_RUNBOOK.md` | Checklist trước giờ thi & kịch bản phối hợp từng mốc trong giờ thi |
| `DATA_PREPARATION.md` · `FRONTEND_HANDOFF.md` | Rà soát API/bộ dữ liệu NASA & quy chuẩn dữ liệu trao đổi giữa Engine và Web UI |
| `HOSTING_PLAN.md` · `SECURITY_PREPARATION.md` | Phương án deploy GitHub Pages không backend nặng & bảo mật vị trí/token |
| `docs/official-challenge-check.md` | Bảng rà soát toàn bộ *Objectives*, *Potential Considerations*, *Pitfalls* của đề |
| `docs/architecture-proposal/` | Sơ đồ kiến trúc & tài liệu nền tảng lý thuyết nông học/viễn thám |
| `docs/roles/` | 6 gói hướng dẫn vai trò + mẫu biên bản bàn giao + `CHECKPOINTS.md` |
| `practice-power-check/` | Bài kiểm tra nhanh môi trường (`Python`, `Node`, `NASA POWER API`) |

Trạng thái hiện tại và các đầu việc cần chốt: xem [HANDOFF.md](HANDOFF.md).

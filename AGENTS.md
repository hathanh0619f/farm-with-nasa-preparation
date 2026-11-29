# Quy tắc Phối hợp Nhóm & Trợ lý AI

1. **Tách biệt repo chuẩn bị và repo sản phẩm:**
   - Repo này (`terrapulse-space-apps-preparation`) lưu kế hoạch, tài liệu nghiên cứu nguồn, phân vai và bài kiểm tra môi trường.
   - Repo `terrapulse-farm-navigators` lưu mã nguồn chạy thật, dữ liệu JSON đã xác minh và bộ test QA.
2. **Nguyên tắc trung thực khoa học (bắt buộc với cả người và AI):**
   - Không bịa số liệu thời tiết hay năng suất giả để lấp chỗ trống; dữ liệu thời tiết phải truy xuất từ `NASA POWER API` hoặc ghi rõ nguồn tham chiếu (ví dụ `FAO EcoCrop`).
   - Mọi công thức do nhóm xây dựng (GDD, cân bằng nước/đạm, dự báo mô phỏng có nhiễu, điểm phù hợp cây/con) phải gắn nhãn là **kết quả mô phỏng**, tuyệt đối không gán nhãn là dự báo của NASA.
3. **Đồng bộ hợp đồng Engine ↔ Frontend:**
   - Mọi thay đổi về cấu trúc `profiles.json`, `regions.json` hoặc công thức thưởng/bền vững phải cập nhật đồng thời `farm-nav/farmnav/engine.py` và `frontend/sim-core.js`, sau đó chạy kiểm tra chéo Python-JS.
4. **Một checkout — một người ghi:** Không để nhiều phiên AI hoặc nhiều người sửa cùng lúc trên cùng một thư mục local mà chưa tách nhánh.
5. **Không đưa thông tin nhạy cảm lên GitHub:** Không commit Personal Access Token (PAT), API key cá nhân, hoặc tọa độ thực riêng tư của thành viên.

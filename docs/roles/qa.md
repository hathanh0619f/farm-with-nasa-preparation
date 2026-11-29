# Vai trò 5: QA & Verification (`qa.md`)

## Bộ kiểm thử bắt buộc
1. Chạy `python qa/verify_repo.py` kiểm tra cấu trúc JSON, 7 unit tests Python và đối chiếu chéo Python vs JS.
2. Kiểm tra trên trình duyệt 3 kịch bản:
   - **Bẫy rửa trôi:** Bón đạm trước tuần mưa lớn → phải hiện cảnh báo và trừ điểm bền vững nếu vẫn bấm đi tiếp.
   - **Nông hộ nhỏ (1 ha) vs Trang trại lớn (50 ha):** Cùng mức 50 km, dải bất định của 1 ha phải rộng hơn, và phạt ô nhiễm của 50 ha phải nặng hơn.
   - **Stress-Test 10 năm:** Chạy qua 2015–2024 hiển thị đủ 10 ô năm và tỷ lệ sống sót.
3. Tổ chức playtest nhanh với 3–5 người ngoài nhóm trước khi đóng băng code.

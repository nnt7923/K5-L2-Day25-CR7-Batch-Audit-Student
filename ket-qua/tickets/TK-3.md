# TK-3 · lo4: Car bị vẽ nhỏ hơn thật cả lô (L-SIZE)

- **Mã:** TK-3
- **Batch:** lo4
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-SIZE
- **Hiện tượng:** trung vị Car ở lo4 là 3,54 × 1,49 × 1,27 m (n = 135), nhỏ hơn trung vị 4 lô sạch (lo1, lo3, lo5, lo6) 4,05 × 1,73 × 1,49 m theo tỉ số ×1,14 / ×1,17 / ×1,17; 0% Car nằm trong Bảng 4.3 (lô sạch lo3 61%, lo5 69%). Cyclist (1,90 × 0,68 × 1,77 m) và đáy-mặt đất của Car (0,09 m) bình thường.
- **Bằng chứng:** `batch_report.json` gắn nhầm lo4 là `L-Z` (từ Cyclist n = 30); đo lại theo class cho thấy chỉ Car co. `audit_log.csv` dòng 2 (s05f09:p1), 6 (s02f06:p12), 7 (s05f09:p19): xe sedan/hatchback thật dài hơn box, điểm LiDAR thò ra ngoài cạnh trước và đỉnh box. `fix_log.csv` dòng lo4. Lượt mở xác minh sau sửa: dòng 8, 9 (OK).
- **Ví dụ:** lo4 s05f09:p1 (Car 2,43 × 1,46 × 1,25 m, r = 26 m); lo4 s02f06:p12 (3,35 × 1,62 × 1,17 m, r = 13 m, điểm LiDAR cao hơn đỉnh box); lo4 s05f09:p19 (3,60 × 1,53 × 1,35 m, r = 18,5 m).
- **Tác động:** 135 Car trong lô (bán kính 50 m) đều nhỏ hơn thật; script `rule_size` cờ E3 trên 49/135 Car, sau sửa còn 2.
- **Đề nghị:** đội model kiểm hệ số kích thước (anchor Car) của phiên bản đã tạo lo4; nếu đây là cài đặt chạy khác, rà các lô cùng cấu hình.
- **Đã làm:** `lo4_fixed.json`: Car ×1,16 cho dài, rộng, cao, giữ đáy (`--keep-base`). Sau sửa Car 4,11 × 1,72 × 1,48 m, trong Bảng 4.3 là 53%, cờ E3 từ 49 xuống 2. Còn lại: các lỗi lẻ (box ma, xe tay ga gán Car) chưa sửa.

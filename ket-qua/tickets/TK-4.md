# TK-4 · lo6: đáy box cao hơn mặt đất ~0,4 m cả lô (L-Z)

- **Mã:** TK-4
- **Batch:** lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-Z
- **Hiện tượng:** trung vị (đáy box − mặt đất vòng ngoài) ở lo6 là 0,52 m với Car (n = 100) và 0,64 m với Cyclist (n = 52), trong khi các lô khác là 0,09 m (Car, n = 457) và 0,13 m (Cyclist, n = 195); trung vị đáy Car −1,23 m so với tham chiếu −1,74 m. Lệch cùng chiều ở cả ba class.
- **Bằng chứng:** `batch_report.json` lo6 (`median_base_car` −1,23, tham chiếu −1,74). Phép đo độc lập (đáy box − điểm LiDAR thấp nhất dưới footprint): lo6 Car 0,38 m, Cyclist 0,25 m so với lô sạch +0,01…+0,04 m (Car) và −0,08…−0,07 m (Cyclist). `audit_log.csv` dòng 12, 13 (s01f43:p11 và s03f57:p16: khoảng hở 0,58 m và 0,53 m dưới box, nhìn thấy trong mặt cắt LiDAR). `fix_log.csv` hai dòng lo6.
- **Ví dụ:** lo6 s01f43:p11 (Car, r = 12 m, 574 điểm, đáy cao hơn mặt đất 0,58 m); lo6 s03f57:p16 (Car, r = 15 m, 551 điểm, 0,53 m). Hai box có giá trị cực đại (s05f41:p5 1,51 m; s01f43:p33 1,15 m) là box ma, không dùng làm bằng chứng.
- **Tác động:** 192 box (128 Car, 59 Cyclist, 5 Pedestrian) đều lơ lửng; cờ E2 của script là 135 box trước sửa.
- **Đề nghị:** đội cảm biến/calib kiểm độ cao gắn LiDAR hoặc offset mặt đất của chuỗi quay lo6; đội model kiểm hậu xử lý cao độ.
- **Đã làm:** `lo6_fixed.json` với dz = −0,45 cho cả lô: so với trung vị đáy − mặt đất của lô sạch (Car 0,079, Cyclist 0,116 m), lo6 gốc lệch 0,439 m ở cả hai class; -0,45 còn sai số 0,011 m. Sau sửa đáy-mặt đất Car 0,068 m, Cyclist 0,105 m; xác minh bằng 2 box trên bản −0,45 (dòng 14, 15 OK). Các dòng 16–18 được mở trên bản thử −0,40 trước khi lead chốt −0,45. Còn lại: cờ E2 còn 72 chủ yếu là nhiễu mặt đất của script.

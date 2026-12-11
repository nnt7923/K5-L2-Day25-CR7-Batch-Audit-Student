# TK-5 · lo1: toàn bộ box lệch ngang ~0,55 m cả lô (L-XY)

- **Mã:** TK-5
- **Batch:** lo1
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** L-XY
- **Hiện tượng:** vị trí box làm chứa nhiều điểm LiDAR nhất lệch (−0,50; +0,35) m so với tâm box (trung vị trên 155 Car và Cyclist trong 35 m), độ lớn 0,61 m; lô sạch lo3 (−0,10; +0,05), lo5 (−0,08; −0,05). Car (−0,5; +0,3) và Cyclist (−0,4; +0,4) cùng hướng; ổn định theo hệ toàn cục (MAD y 0,10 m) nhưng không ổn định theo hệ box (MAD 0,43 m).
- **Bằng chứng:** `batch_report.json` gắn nhầm lo1 là `L-Z` (từ Cyclist n = 69, Pedestrian n = 9); đáy-mặt đất của Car lo1 là 0,10 m, bình thường. `audit_log.csv` dòng 19, 20, 21: điểm LiDAR dính mép trên-trái box, thừa khoảng trống ở mép dưới (s05f39:p34 lệch (−0,45; +0,20) m). Dòng 23, 24 xác minh sau sửa. `fix_log.csv` dòng lo1.
- **Ví dụ:** lo1 s01f29:p33 (Car, r = 6,8 m, lệch (−0,50; +0,35) m); lo1 s05f39:p34 (Car, r = 14,6 m, (−0,45; +0,20) m); lo1 s01f59:p12 (Cyclist, r = 11,2 m, (−0,30; +0,20) m).
- **Tác động:** 220 box (141 Car, 69 Cyclist, 9 Pedestrian) lệch cùng chiều; cờ E6 của script là 18 trước sửa.
- **Đề nghị:** đội cảm biến kiểm calib ngoại tham số (dịch ngang) của chuỗi quay lo1; đội model kiểm chuyển hệ tọa độ trước khi xuất pre-label.
- **Đã làm:** `lo1_fixed.json` với dx = −0,4, dy = +0,35 cho cả lô. Sau sửa độ dịch (−0,10; 0,00) m, bằng mức lô sạch; cờ E6 từ 18 xuống 5. Còn lại: sai số theo trục x khoảng 0,3 m do LiDAR chỉ thấy mặt gần của xe.

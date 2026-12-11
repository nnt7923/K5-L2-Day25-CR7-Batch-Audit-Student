# TK-2 · Box ma trên cây, bụi, rào, cửa kính xe buýt có nhiều điểm LiDAR

- **Mã:** TK-2
- **Batch:** lo3, lo4, lo5, lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** E6
- **Hiện tượng:** trong 39 lượt mở, 12 box (31%) là box ma nằm trên cảnh vật, đều có 24–395 điểm LiDAR; quy tắc `rule_points` (ít hơn 5 điểm mới cờ E6) bắt 0/12, và 5/12 không bị cờ nào (cờ E2 hoặc E3 ở 7/12 còn lại chỉ do tình cờ).
- **Bằng chứng:** `audit_log.csv` dòng 4, 5 (lo4), 10, 11, 18 (lo6), 25, 27, 30 (lo3), 31, 34, 35, 36 (lo5), mỗi dòng có class, khoảng cách, số điểm và vật thật quan sát trên camera. Điểm tin cậy của 7 box có điểm là 0,27–0,61 (trung vị lô 0,43–0,50), tức model tự tin ngang box thật. `ket-qua/flags.csv` không có dòng E6 cho 12 box này.
- **Ví dụ:** lo4 s02f06:p33 (Car, 112 điểm, bụi cây ven đường); lo6 s05f41:p5 (Car, 144 điểm, cửa sổ xe buýt); lo6 s01f43:p33 (Car, 243 điểm, bụi cây); lo6 s01f56:p6 (Cyclist, 196 điểm, cây non ở dải phân cách); lo3 s01f33:p6 (Cyclist, 83 điểm, bụi cây đỏ); lo5 s04f13:p6 (Car, 223 điểm, tường rào công trường); lo5 s05f19:p9 (Car, 395 điểm, hàng rào cây); lo5 s02f33:p18 (Pedestrian, 68 điểm, cột trong tán cây, đáy cao hơn mặt đất 1,06 m).
- **Tác động:** 3/3 Cyclist bị script cờ "ngược yaw" ở lo3 (tỉ lệ 41%, n = 17) là box ma; box ma làm sai cả chỉ số cấp lô lẫn tỉ lệ Cyclist ngược. Nếu Release lô sạch (lo3, lo5) mà không loại, mỗi lô giữ nhiều box ma (lo3 3/6 lượt mở, lo5 4/6).
- **Đề nghị:** đội model thêm hậu xử lý theo độ phẳng và độ cao của đám điểm trong box (cây/bụi có phân bố thẳng đứng và rải rác); thêm quy tắc script đo tỉ lệ điểm nằm sát bề mặt đứng, thay vì chỉ đếm điểm.
- **Đã làm:** ghi 12 box vào `audit_log.csv` (E6, level nang), chưa xóa khỏi `lo*_fixed.json`.

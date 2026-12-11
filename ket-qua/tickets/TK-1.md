# TK-1 · Box ma nằm sát xe thu (cách LiDAR dưới 2,5 m)

- **Mã:** TK-1
- **Batch:** lo1, lo2, lo3, lo4, lo5, lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở (Coach ghi: tiếp nhận / cần thêm bằng chứng / từ chối)
- **Kiểu:** E6
- **Hiện tượng:** 31 trong 1061 box (2,9%) cách tâm LiDAR dưới 2,5 m, 30 nhãn Car và 1 nhãn Truck; rải ở cả 6 lô: lo1 6, lo2 1, lo3 7, lo4 5, lo5 5, lo6 7 (khoảng 0,86 box mỗi frame, 36 frame).
- **Bằng chứng:** đo trên `data/lo<n>/prelabel.json` (khoảng cách ngang √(x²+y²) < 2,5 m). `audit_log.csv` dòng 22 (lo1 s03f21:p1) và dòng 28 (lo3 s03f45:p28): box nằm trên thân xe thu, mặt cắt LiDAR chỉ vài điểm, không có camera nào nhìn thấy vùng này. Điểm tin cậy của các box này 0,34–0,51, bằng mức chung của lô (trung vị 0,43–0,50), nên không lọc được bằng ngưỡng điểm.
- **Ví dụ:** lo1 s03f21:p1 (r = 0,9 m), lo1 s01f59:p40 (0,5 m); lo3 s03f45:p28 (1,4 m), lo3 s04f59:p2 (0,6 m); lo4 s02f27:p12 (0,3 m); lo5 s02f33:p17 (0,4 m); lo6 s05f41:p23 (0,3 m); lo2 s05f28:p26 (Truck, 0,2 m).
- **Tác động:** 31 box ma nếu Release sẽ vào tập nhãn như vật thật; chúng khiến công sửa tăng (mỗi box xóa tốn 0,3) và làm sai thống kê class Car.
- **Đề nghị:** đội model che vùng quanh thân xe thu (r < 2,5 m) khi hậu xử lý hoặc thêm mẫu âm ở vùng này; thêm quy tắc script `rule_ego` đánh dấu box có r < 2,5 m.
- **Đã làm:** mở 2 box (dòng 22, 28 của `audit_log.csv`), cả hai là box ma. Chưa xóa 31 box khỏi `lo*_fixed.json` vì chưa có quyết định nhóm về việc xóa theo vùng.

# Quyết định cho 6 batch · Nhóm CR7

Seed QC: `random.seed("CR7")` · lệnh: `python scripts/qc_sample.py draw data --group CR7 --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1 11, lo2 9, lo3 10, lo4 8, lo5 12, lo6 10), rút trên tệp cuối (lo1, lo4, lo6 là `_fixed.json`; lo6 bản dz −0,45). QC soi trên task chứa đúng tệp cuối (task `-fixed` cho lo1, lo4, lo6).

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY (mọi class), đã sửa dx −0,4, dy +0,35 | 4 | 1 | cảm biến | Lệch tâm Cyclist (−0,18; +0,22) → (+0,01; +0,03), Ped (−0,20; +0,25) → (+0,04; +0,04); điểm trong box Cyclist 52 → 92. QC 6/11 OK; 4 E2 là Cyclist/Ped lơ lửng, đáy Cyclist −1,18 m bằng lo4 (−1,14 m) → lỗi model, không phải lỗi lô; 1 box ma |
| lo2 | Release | L-NONE | 1 | 1 | model | Không rule nào cảnh báo; Car lệch tâm 0,46 m chỉ một class (do chỉ thấy mặt gần cảm biến). QC 6/9 OK; lỗi lẻ: 1 Cyclist và 1 Truck lơ lửng (E2), 1 xe van gán Car (E3 nhe) |
| lo3 | Release | L-NONE | 1 | 0 | model | Cyclist ngược yaw 41% nhưng n=17 < 30; 3 box bị cờ là box ma/không rõ. QC 9/10 OK, 1 E2 lẻ |
| lo4 | Release | L-SIZE (Car), đã phóng ×1,16 giữ đáy | (chờ QC P3) | (chờ QC P3) | quy trình | Car 3,54 × 1,49 × 1,27 → 4,11 × 1,72 × 1,48 m; trong Bảng 4.3 0% → 53%; cờ E3 49 → 2 |
| lo5 | **Hold** | L-NONE theo script; box ma lặp lại | 2 | 6 | model | QC: 6/12 box ma (5 Car, 1 Ped trên hàng cây/tường rào) + 4/6 box ma ở vòng 2 = 10/18, so với 2/40 ở QC lo1/2/3/6. Box ma có 267–395 điểm (cây) nên script không bắt được. Lặp nhưng không sửa được bằng một phép biến đổi, chưa đủ bằng chứng gán L-OTHER |
| lo6 | Release | L-Z (mọi class), đã sửa dz −0,45 | 2 | 2 | cảm biến | Đáy − mặt đất Car 0,518 → 0,068, Cyclist 0,555 → 0,105 m (lô sạch 0,079 / 0,116). QC 5/10 OK; lỗi lẻ: 2 E2, 2 E3, 1 box ma |

Luật quyết định nhóm dùng: giữ luật trong README, xét lần lượt trên tệp cuối. Lô đã sửa xong lỗi cả lô thì Release, kể cả còn lỗi lẻ (ghi vào phiếu lỗi). Lỗi lặp giống nhau ở nhiều lô (Cyclist lơ lửng ở lo1 và lo4) là lỗi model, lô vẫn Release. lo5 có lỗi lặp (box ma) rõ hơn hẳn các lô khác nhưng không phải lỗi dịch/xoay/co giãn và script không đo được, nên chọn Hold thay vì Release hoặc Rework.

`batch_report_sau_sua.json`: cả 6 lô `L-NONE` sau sửa (rule `L-Z` có điều kiện so với 5 lô còn lại, thêm 16:00, xem `audit_plan.md` mục 5).

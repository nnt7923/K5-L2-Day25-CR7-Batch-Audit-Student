# Báo cáo nhóm · Day 25 · Nhóm CR7 · K5-L2

- **Mã nhóm và level:** CR7, lớp K5-L2. Fork: `nnt7923/K5-L2-Day25-CR7-Batch-Audit-Student`.
- **Phân công** trong [TEAM.md](../../TEAM.md): P1 Ngô Ngọc Trường (lead, kế hoạch, quyết định, Git) · P2 Trần Nguyễn Hữu Phúc (script) · P3 Nguyễn Đình Phú (nhật ký, lỗi model) · P4 Vũ Văn Long (T1, QC) · P5 Đỗ Trung Hiếu (giờ, task lo6, QC lo6).
- **Mốc Git:** `audit_plan.md` push trước 15:00 · `lock-d25` lúc 17:11 (commit `ed34914`) · `submit-d25` sau buổi.

## Bảng 6 lô

| Lô | Chẩn đoán ban đầu (`batch_report.json`) | Bằng chứng chính | Phép sửa giữ lại | QC sau sửa (OK / chinh / nang) | Quyết định | Nguyên nhân gốc |
|---|---|---|---|---|---|---|
| lo1 | `L-XY` (mọi class) | Tâm điểm LiDAR lệch Cyclist (−0,18; +0,22), Ped (−0,20; +0,25) m; lô khác ≤ 0,1 m. 3/4 box mở lệch (E7) | dx −0,4, dy +0,35 → lệch còn (+0,01; +0,03); điểm trong box Cyclist 52 → 92 | 6 / 4 / 1 | Release | cảm biến |
| lo2 | `L-NONE` | Car lệch tâm 0,46 m nhưng chỉ một class (thấy mặt gần cảm biến); 3/4 box mở OK | không sửa | 6 / 1 / 1 (+1 nhe) | Release | model |
| lo3 | `L-NONE` | Cyclist ngược yaw 41% nhưng n=17 < 30; 3 box bị cờ là box ma/không rõ | không sửa | 9 / 1 / 0 | Release | model |
| lo4 | `L-SIZE` (Car) | Car 3,54 × 1,49 × 1,27 m, tỉ số 0,88/0,86/0,85 so với 5 lô; 0% trong Bảng 4.3 | Car ×1,16 giữ đáy → 4,11 × 1,72 × 1,48 m; trong Bảng 4.3 53%; cờ E3 49 → 2 | 3 / 1 / 4 | Release | quy trình |
| lo5 | `L-NONE` | Không rule nào vượt ngưỡng; Ped cao 0,49 m nhưng n=10, box cao nhất là box ma | không sửa | 1 / 2 / 6 (+3 nhe) | Release | model |
| lo6 | `L-Z` (mọi class) | Đáy − mặt đất Car 0,518, Cyclist 0,555 m; lô sạch 0,079 / 0,116 → cùng lệch 0,439 m | dz −0,45 → Car 0,068, Cyclist 0,105 m | 5 / 2 / 2 (+1 nhe) | Release | cảm biến |

Ngân sách: 39/40 lượt mở (`audit_log.csv`). QC: 60 box, seed `random.seed("CR7")`, ≥ 8 box mỗi lô. Sau sửa `batch_report_sau_sua.json` không còn cảnh báo nào.

## Dẫn chứng

Thư mục [`ket-qua/`](../../ket-qua/): `audit_plan.md` (kế hoạch + 10 dòng "thay đổi"), `batch_report.json`, `batch_report_sau_sua.json`, `script_note.md`, `audit_log.csv`, `fix_log.csv`, `lo1/lo4/lo6_fixed.json`, `model_defect_report.md`, `tickets/TK-1…5.md`, `qc.csv`, `decision.md`, `diagnosis.json`, `present.pdf`.

## Những điểm nhóm đã cân nhắc

- **lo6 dz:** thử −0,45, đổi sang −0,40 theo phép đo điểm thấp nhất, rồi chốt lại −0,45 vì so với trung vị 5 lô sạch thì Car và Cyclist cùng lệch 0,439 m (sai số −0,011 m so với +0,039 m của −0,40).
- **lo1 sau sửa bị rule báo `L-Z`:** dịch ngang không đổi đáy box (Cyclist −1,18 m trước và sau); chỉ vòng đo mặt đất dịch theo box. lo4 chưa từng sửa độ cao cũng có đáy Cyclist −1,14 m → lỗi model. Rule thêm điều kiện so với 5 lô còn lại (ghi giờ 16:00).
- **`qc_sample.py summary` gợi ý Rework cho lo1, lo4, lo5:** nhóm không theo, vì lỗi trong mẫu là lỗi lẻ của model gặp ở nhiều lô (Cyclist lơ lửng ở lo1 và lo4; box ma trên cây, rào ở lo4 4/8 và lo5 6/12), không phải lỗi cả lô.

## Kết luận và điều nhóm bỏ sót

Nhóm không thuyết trình phản biện; đáp án coach công bố sau khi nộp, nên phần này là tự đánh giá:

1. **Ngân sách dùng hết sớm:** 39/40 lượt dùng trước vòng 3, chủ yếu do một người soi; lo2, lo3, lo5 không có lượt xác minh vòng 3, các vòng không xoay người như kế hoạch.
2. **Box ma có nhiều điểm** (cây, rào, 24–395 điểm) không rule nào bắt được; chỉ thấy qua mở box và QC. Nếu coach cài lỗi `L-OTHER` dạng này ở lo5 thì nhóm đã chẩn đoán sai.
3. **Ước lượng mặt đất bằng vòng quanh box** nhạy với vỉa hè, bụi cây và với chính vị trí box; nhóm phải thêm điều kiện so với các lô sau khi thấy kết quả.
4. **Truck, Bus, Pedestrian** quá ít box (≤ 13 mỗi lô) nên không kết luận được lỗi cả lô trên các class này.

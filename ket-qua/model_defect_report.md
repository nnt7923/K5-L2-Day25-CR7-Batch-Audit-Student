# Báo cáo lỗi model · Nhóm CR7

Người viết: P3 · Phú. Số liệu đo trên 6 lô (1061 box trong bán kính ngang 50 m), bản **đã sửa** (`ket-qua/lo1_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json`; lo2, lo3, lo5 giữ pre-label gốc), cộng 39 lượt mở box trong `audit_log.csv`.

## 1. Tóm tắt

Ba lô có lỗi cả lô, mỗi lô một kiểu và đều sửa được bằng một phép biến đổi: **lo6 `L-Z`** (đáy box cao hơn mặt đất 0,43 m với Car, 0,51 m với Cyclist, so với 0,09 / 0,13 m ở các lô khác; sửa dz = −0,45 (độ lệch 0,439 m ở cả Car và Cyclist so với trung vị lô sạch)), **lo4 `L-SIZE`** (chỉ Car, nhỏ hơn 4 lô sạch ×1,14 / ×1,17 / ×1,17 ở dài / rộng / cao; sửa ×1,16 giữ đáy), **lo1 `L-XY`** (điểm LiDAR lệch tâm box (−0,50; +0,35) m, lô sạch (−0,10; 0,0); sửa dx = −0,4, dy = +0,35). Ba lô lo2, lo3, lo5 không có lỗi cả lô: 3 trong 4 cảnh báo `L-Z` của `batch_report.json` ở lo1, lo3, lo4 là cảnh báo nhầm (lo3 dựa vào 7 Pedestrian, lo4 dựa vào 30 Cyclist, còn lo1 có lỗi thật nhưng là `L-XY`). Lỗi **của model, lặp ở mọi lô** là box ma: 31 box nằm cách LiDAR dưới 2,5 m (xe thu) và ít nhất 12 box ma trên cây, bụi, rào, cửa kính xe buýt mà quy tắc ít điểm (`rule_points`) không bắt được.

## 2. Lỗi theo class × khoảng cách × batch

Ô là **số box bị script cờ (E2, E3 hoặc E6) / số box** trong khoảng cách đó, trên bản đã sửa. Cột cuối là tỉ lệ box nằm trong Bảng 4.3 và trung vị (đáy box − mặt đất) cho các box có ≥ 20 điểm. Cờ E2 của script nhiễu với Cyclist (xem mục 5), nên coi bảng là bản đồ để chọn box mở, không phải tỉ lệ lỗi thật.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Cả lô | Trong Bảng 4.3 · đáy−mặt đất | Nguồn số |
|---|---|---:|---:|---:|---:|---|---|
| lo1 (đã sửa) | Car | 11/30 | 21/54 | 23/58 | 55/142 | 0,58 · 0,10 m | `flags_sau_sua.csv` |
| lo1 (đã sửa) | Cyclist | 7/9 | 23/34 | 8/26 | 38/69 | 0,93 · 0,31 m | như trên |
| lo1 (đã sửa) | Pedestrian | 0/1 | 2/3 | 3/5 | 5/9 | 0,67 · 0,19 m | như trên |
| lo2 | Car | 1/17 | 3/17 | 4/27 | 8/61 | 0,51 · 0,10 m | như trên |
| lo2 | Truck | 0/3 | 1/3 | 0/2 | 1/8 | 1,00 · −0,08 m | như trên |
| lo2 | Bus | 0/0 | 0/0 | 1/2 | 1/2 | 0,50 · 0,13 m | như trên |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 | 9/30 | 0,53 · 0,11 m | như trên |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 | 2/13 | 1,00 · 0,19 m | như trên |
| lo3 | Car | 4/31 | 6/43 | 23/64 | 33/138 | 0,61 · 0,06 m | như trên |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | 15/38 | 0,97 · 0,07 m | như trên |
| lo3 | Pedestrian | 0/0 | 1/3 | 2/4 | 3/7 | 0,71 · −0,20 m | như trên |
| lo4 (đã sửa) | Car | 11/28 | 15/51 | 13/56 | 39/135 | 0,53 · 0,09 m | như trên |
| lo4 (đã sửa) | Cyclist | 3/4 | 10/16 | 1/10 | 14/30 | 0,97 · 0,23 m | như trên |
| lo4 (đã sửa) | Pedestrian | 0/0 | 0/2 | 2/3 | 2/5 | 0,60 · 0,08 m | như trên |
| lo5 | Car | 8/29 | 17/36 | 16/58 | 41/123 | 0,69 · 0,13 m | như trên |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | 18/49 | 0,94 · 0,04 m | như trên |
| lo5 | Pedestrian | 2/2 | 3/6 | 2/2 | 7/10 | 0,20 · 0,74 m | như trên |
| lo6 (đã sửa) | Car | 8/32 | 17/51 | 14/45 | 39/128 | 0,53 · 0,13 m | như trên |
| lo6 (đã sửa) | Cyclist | 5/9 | 21/31 | 8/19 | 34/59 | 0,97 · 0,21 m | như trên |
| lo6 (đã sửa) | Pedestrian | 0/0 | 2/3 | 2/2 | 4/5 | 0,40 · 0,42 m | như trên |
| **Cộng 6 lô** | Car | 43/167 (26%) | 79/252 (31%) | 93/308 (30%) | 215/727 | | như trên |
| **Cộng 6 lô** | Cyclist | 22/38 (58%) | 73/136 (54%) | 33/101 (33%) | 128/275 | | như trên |
| **Cộng 6 lô** | Pedestrian | 3/6 (50%) | 8/22 (36%) | 12/21 (57%) | 23/49 | | như trên |

Lệnh tái lập: `python src/batch_checks.py data --fixed ket-qua --out local/after.json --flags local/flags_sau_sua.csv`.

Lỗi lẻ thấy bằng mắt trong **39 lượt mở** (`audit_log.csv`, một lượt có thể thuộc lô đã cảnh báo hoặc lô sạch):

| Mã | Số lượt | Lô | Ghi chú |
|---|---:|---|---|
| E6 box ma | 14 | lo1 1, lo3 4, lo4 2, lo5 4, lo6 3 | 12 trên cây, bụi, rào, cửa kính; 2 sát xe thu (r = 0,9 và 1,4 m) |
| E3 sai kích thước | 5 | lo2 1, lo3 1, lo4 3 | 3 lượt ở lo4 là hệ quả của `L-SIZE` |
| E7 tâm lệch | 3 | lo1 3 | hệ quả của `L-XY` |
| E2 đáy lệch mặt đất | 3 | lo5 1, lo6 2 | 2 lượt ở lo6 là hệ quả của `L-Z`; lo5 s01f40:p28 là lỗi lẻ (0,65 m) |
| E4 sai class | 1 | lo4 | xe tay ga gán Car |
| Không có lỗi (OK) | 12 | lo1 2, lo2 3, lo4 2, lo5 1, lo6 4 | gồm 8 lượt xác minh sau sửa |
| Không kết luận | 1 | lo3 | cụm người ở vỉa hè, không phân định được hướng |

## 3. Nguyên nhân gốc

Phần nguyên nhân gốc chốt ở `diagnosis.json` (P1). Đây là đề xuất của P3 kèm bằng chứng.

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo6 `L-Z` | **cảm biến** (độ cao gắn LiDAR hoặc offset mặt đất) | Lệch gần như bằng nhau ở mọi class: Car 0,43 m, Cyclist 0,51 m, Pedestrian 0,69 m (n=3), nên không phải lỗi riêng một class của model. Hai phép đo độc lập cho 0,43–0,51 (mặt đất vòng ngoài) và 0,33–0,36 (điểm thấp nhất dưới footprint). Mở s01f43:p11 và s03f57:p16: khoảng hở 0,58 / 0,53 m dưới box. |
| lo4 `L-SIZE` | **model** (co kích thước Car) | Chỉ Car co: 3,54 × 1,49 × 1,27 m so với 4,05 × 1,73 × 1,49 m của lo1, lo3, lo5, lo6. Cyclist 1,90 × 0,68 × 1,77 m và Pedestrian không đổi. Đáy-mặt đất của Car vẫn 0,09 m (bình thường) nên không phải lỗi độ cao. Mở s05f09:p19, s02f06:p12: thân xe và điểm LiDAR thò ra ngoài box. |
| lo1 `L-XY` | **cảm biến** (calib ngoại tham số, dịch ngang đồng đều) | Độ dịch tốt nhất (−0,50; +0,35) m với Car, (−0,40; +0,40) m với Cyclist, cùng hướng ở cả hai class, ổn định theo hệ toàn cục (MAD y 0,10 m) mà không ổn định theo hệ box (0,43 m). Lô sạch lo3 (−0,10; +0,05), lo5 (−0,08; −0,05). |
| lo2, lo3, lo5 | không có lỗi cả lô | Không chỉ số nào lệch quá nền: đáy-mặt đất Car 0,10 / 0,06 / 0,13 m, độ dịch (−0,05; 0,0), (−0,10; 0,0), (−0,10; 0,0). Ba Cyclist bị cờ ngược yaw của lo3 là box ma (mục 5). |
| Cyclist lơ lửng (lo1, lo4) | **model** (đặt đáy Cyclist cao hơn mặt đất) | Đáy Cyclist −1,18 (lo1) và −1,14 (lo4) so với tham chiếu −1,56; đáy − mặt đất vòng ngoài 0,31 và 0,23 m so với 0,04–0,11 m ở lo2, lo3, lo5. Lỗi chỉ ở Cyclist, Car cùng lô bình thường (0,10 và 0,09 m), nên không phải `L-Z` toàn lô. Giới hạn: phép đo thứ hai (đáy − điểm LiDAR thấp nhất dưới footprint) cho −0,04 và −0,08 m, bằng lô sạch, nên một phần độ lệch có thể do mặt đất vòng ngoài bị bờ lề, bụi cây kéo lên. |
| Cả 6 lô: box ma gần xe thu | **model** (không học vùng thân xe thu) | 31/1061 box (2,9%) cách LiDAR dưới 2,5 m: lo1 6, lo2 1, lo3 7, lo4 5, lo5 5, lo6 7. Điểm tin cậy 0,34–0,51, bằng mức chung của lô (trung vị 0,43–0,50). |
| Cả 6 lô: box ma trên cảnh vật | **model** | 12 box ma đã xem, đều có 24–395 điểm LiDAR nên `rule_points` (< 5 điểm) bắt 0/12; điểm tin cậy đã có là 0,27–0,61 (ghi nhận 7/12 box) nên không tách được khỏi box thật. Trong mẫu QC 60 box (`qc.csv`): lo4 4/8 box là E6 nặng (đều trên bụi cây, hàng cây, vỉa hè) và lo5 6/12 box là E6 nặng (cây, bụi cây gán thành ô tô hoặc người, box ma 46 m). |

### Hai lỗi model gặp ở nhiều lô (nộp ở `submit-d25`)

1. **Box ma trên cây, bụi và hàng rào:** lo4 4/8 và lo5 6/12 box QC là E6 nặng; ở các lô còn lại 12 box ma đã xem khi soi đều có 24–395 điểm LiDAR nên `rule_points` bỏ sót. Nguồn: model gán nhãn vật tĩnh thành Car, Pedestrian.
2. **Cyclist lơ lửng:** lo1 và lo4, đáy cao hơn mặt đất 0,2–0,3 m (số ở bảng trên), chỉ ở Cyclist.

## 4. So với Day 24

Nguồn Day 24: `K5-L2-Day24-CR7-Cuboid-Chain-Student/ket-qua/member_report_v1.md`, `audit_log_r1.csv` (43 dòng), `audit_log_r2.csv`, `script_report.md`. Ở Day 24 lỗi là do **người gán và người kiểm** để sót trên pre-label PointPillars; hôm nay là lỗi của chính model.

| Điểm yếu của nhóm ở Day 24 (số) | Lỗi model hôm nay | Giống / khác |
|---|---|---|
| **Hộp ma trên bụi cây (E6) là lỗi sót lớn nhất:** vòng 1 có 7 dòng E6; K1 vòng 2 của L1 xóa 24 hộp ma (15 Cyclist, 9 Car) mà cả 3 lượt vòng 1 bỏ qua, L3, L4, L2 xóa thêm 3, 1, 1; `audit_log_r2.csv` có 30 dòng E6. | 12 box ma trên cây, bụi, rào, cửa kính xe buýt trong 39 lượt mở (TK-2), cộng 31 box ma sát xe thu (TK-1); lo3 có 3/3 Cyclist bị cờ là box ma. | **Giống.** Cùng kiểu lỗi, trên cả Car lẫn Cyclist. Khác: hôm nay box ma do model sinh ra và lặp ở cả 6 lô, không phải người gán thêm. Script Day 24 cũng không bắt được (`rule_pts`, `rule_ghost` 0 cờ), hôm nay `rule_points` bắt 0/12. |
| **Đáy lệch mặt đất (E2):** phần L3 của Phú vòng 1 có E2 6/16 lỗi; hành động là kiểm đáy ở view Side và xóa hộp lơ lửng > 0,3 m; chỉ số 2,32 → 1,77 (đạt 47%). | lo6 đáy cao hơn mặt đất 0,43–0,51 m cả lô (TK-4); lo5 s01f40:p28 lơ lửng 0,65 m; box ma lơ lửng trên cây (lo6 s05f41:p5 cao 1,51 m). | **Giống ở kiểu lỗi** và cùng cách kiểm (view Side). **Khác về quy mô:** Day 24 là lỗi lẻ từng hộp, hôm nay lo6 là lỗi cả lô sửa được bằng một phép dịch z. |
| **Ngược đầu (E1):** vòng 2 tìm 10 xe ngược đầu (L3 5, L1 5) mà vòng 1 không bắt; `rule_axis` có 0/6 cờ khớp cả hai vòng nên phải soi camera. | Không có `L-YAW` ở lô nào. Hướng xem bằng camera ở 4 Car đều đúng; 3 Cyclist lo3 bị cờ ngược yaw đều là box ma. | **Khác.** Hôm nay không thấy lỗi hướng của model; bài học cũ vẫn dùng: cờ yaw theo hình học không đáng tin, phải xem camera mới kết luận (đã làm, và nhờ đó loại được `L-YAW` ở lo3). |
| Phần Phú: E6 7/16 trong vòng 1; hành động xóa hộp ma sau khi đối chiếu camera. | Cách xử lý giống: mỗi box ma ở lo3, lo5, lo6, lo4 đều được xác nhận bằng camera trước khi ghi E6; chưa xóa khỏi `lo*_fixed.json`. | Giống quy trình. |

Một điểm khác về cách đo: Day 24 đo "số lỗi sót trên 10 hộp" cho từng người; hôm nay đo theo cả lô (độ lệch trung vị theo class so với lô khác), nên lỗi lẻ (box ma) và lỗi cả lô (L-Z, L-SIZE, L-XY) tách được nhau.

**Phía model hôm nay (đo được):** (a) box ma trên cảnh vật, 12 trong 39 lượt mở; (b) box ma sát xe thu, 31 box; (c) mọi lô có điểm tin cậy đều có Car trung vị 4,02–4,12 × 1,72–1,74 m, nhỏ hơn điểm tham chiếu 4,42 × 1,80 m (33% Car hẹp hơn 1,7 m, 20% ngắn hơn 3,8 m, không box nào vượt cận trên); chưa kết luận được là model vẽ Car nhỏ vì 3/4 box Car ngắn đã mở ở lo3, lo5 là box ma và 1 là xe bán tải, nên không lập phiếu riêng; (d) Cyclist hay bị cờ ngược yaw so với Car lân cận (13–41% ở 5 lô) nhưng 3/3 box đã mở là box ma.

## 5. Chưa xem

- **Truck và Bus**: chỉ có ở lo2 (8 Truck, 2 Bus). Chỉ mở 1 Bus (s05f28:p9: xe buýt nhỏ 6,35 m, ngoài Bảng 4.3), chưa mở Truck nào. Không kết luận được theo class.
- **Pedestrian**: 5–13 box mỗi lô, mở 1 box (lo5 s02f33:p18, box ma). Chưa biết Pedestrian có lệch cả lô không. 17/49 Pedestrian dài hơn 0,9 m (Bảng 4.3) nhưng chưa xem camera.
- **Hướng (yaw) của Car**: không có mốc tham chiếu trong dữ liệu. Chỉ xem hướng bằng camera ở 4 Car (lo2 s05f28:p16, s01f44:p9; lo1 s03f49:p2; lo6 s02f34:p11), đều đúng. Chưa thể loại trừ `L-YAW` toàn bộ Car ở lo3, lo5.
- **Cyclist có hướng thật**: mở được 2 Cyclist thật (lo2 s01f44:p19 đúng hướng; lo5 s01f40:p28 bị che bởi xe nên không xem được hướng). Tỉ lệ ngược yaw của lo3 (41%, n=17) không phải bằng chứng `L-YAW`: 3/3 box mở là box ma hoặc không rõ.
- **Khoảng cách 30–50 m**: chỉ mở 3 box (lo3 s01f33:p6, lo2 s05f28:p16, s05f28:p9). Cờ E2 ở 30–50 m của lo3 Car là 23/64, cao hơn lo2 (4/27); chưa mở box nào để biết là nhiễu mặt đất hay lỗi thật.
- **Cờ E2 với Cyclist nhiễu**: 54–58% Cyclist trong 30 m bị cờ E2, nhưng phép đo độc lập (đáy box − điểm thấp nhất dưới footprint) cho −0,08 đến +0,04 m ở lo1–lo5 nên đáy box đúng; mặt đất vòng ngoài bị bờ lề/bụi cây kéo lên. Đây là cảnh báo nhầm của script, ghi vào `script_note.md`.
- **Phép sửa lo1 theo chiều dọc**: độ dịch theo trục x có nhiễu 0,3 m (LiDAR chỉ thấy mặt gần của xe), nên dx = −0,4 có sai số lớn hơn dy; tôi giữ nguyên vì chỉ số tổng hợp sau sửa về đúng nền lô sạch.

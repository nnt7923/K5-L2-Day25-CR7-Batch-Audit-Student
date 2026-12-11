# Ghi chú script · Nhóm CR7

Script: `src/batch_checks.py`. Chỉ xét box trong bán kính ngang 50 m; mỗi lô 6 frame, 114–220 box.
Nguyên tắc: một lô chỉ bị gán `L-*` khi lệch **cả** mốc tham chiếu trong README **và** trung vị 5 lô còn lại; một class cần ≥ 5 box mới được coi là bằng chứng.

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

| Rule | Chỉ số | Ngưỡng để gán `L-*` |
|---|---|---|
| `batch_rule_base` → `L-Z` | trung vị (đáy box − `ctx.ground_z`) theo class | \|lệch\| > 0,30 m (= E2), ≥ 60% box cùng dấu, **và** \|đáy − REF_BASE\| > 0,25 m, **và** \|đáy − trung vị 5 lô\| > 0,20 m |
| `batch_rule_size` → `L-SIZE` | ba tỉ số trung vị l, w, h so với 5 lô còn lại | max/min ≤ 1,06 (co giãn đều), trung bình lệch > 10%, tỉ lệ box trong Bảng 4.3 < 70% và thấp hơn các lô ≥ 15 điểm % |
| `batch_rule_center` → `L-XY` | trung vị (tâm điểm LiDAR trong box − tâm box), x và y | \|vector\| > 0,25 m, ≥ 2× trung vị 5 lô, và phải lệch ở **≥ 2 class** |
| `batch_rule_yaw` → `L-YAW` | tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m | > trung vị 5 lô + 20 điểm %, với **n ≥ 30 cặp** (nâng từ 5, xem `audit_plan.md` §5) |
| box rule (Day 24) | `rule_base` E2, `rule_size` E3, `rule_points` E6 | 0,3 m · ra ngoài Bảng 4.3 ±15% · < 5 điểm trong box |

Kết quả trên 6 lô: **lo1 `L-XY`** (Cyclist −0,18; +0,22 · Pedestrian −0,20; +0,25), **lo4 `L-SIZE`** (tỉ số 0,88 / 0,86 / 0,85 · 0% Car trong Bảng 4.3 so với 57% ở lô khác), **lo6 `L-Z`** (Car +0,518 · Cyclist +0,555 · Pedestrian +0,873 m). lo2, lo3, lo5 = `L-NONE`. Tổng 516 cờ box trong `flags.csv`.

## 2. Cảnh báo nhầm đã thấy

- **lo1, lo3, lo4 bị rule starter báo `L-Z`** vì `batch_rule_base` so trung vị đáy với `REF_BASE` tuyệt đối (±0,25 m): trung vị Cyclist của các lô này là −1,18 … −1,49 m trong khi REF là −1,56 m, dù đáy − mặt đất chỉ 0,03–0,21 m. Đã sửa bằng cách so thêm đáy − `ground_z` và trung vị các lô; sau khi sửa chỉ lo6 còn bị báo.
- **lo2 `L-SIZE`**: tỉ số một chiều duy nhất (rộng 1,11 · cao 0,85) từng làm rule đơn giản báo nhầm; ba tỉ số không đồng đều nên không phải co giãn cả lô. Rule hiện tại đòi co giãn đều nên loại được.
- **lo2 `L-XY`**: Car lệch 0,46 m nhưng Cyclist 0,08 m và Pedestrian 0,01 m — lệch một class là do chỉ thấy mặt gần cảm biến, không phải dịch cả lô. Rule đòi ≥ 2 class nên không báo.
- **Vì sao lệch tâm Car không bị coi là dịch cả lô**: tách vector lệch thành thành phần hướng tâm (u) và tiếp tuyến (v), Car cho u = −0,75 (lo1) · −1,17 (lo2) · −0,94 (lo3) · −0,80 (lo4) · −0,88 (lo5) · −0,86 (lo6) m và v ≈ 0,00–0,04 m — tức mọi box Car đều có điểm dồn về phía cảm biến, dấu hiệu của việc LiDAR chỉ thấy mặt gần. Ngược lại, Cyclist và Pedestrian của lo1 có u = +0,02 và v = +0,03 m (không theo hướng nhìn) nhưng trung vị lệch theo trục thế giới là −0,18 và +0,22 m, nên đây là phép dịch thật → `L-XY`.
- **lo5 `L-Z`**: Pedestrian đáy − mặt đất +0,49 m (n=10) vượt ngưỡng 0,30 m, nhưng trung vị đáy của class này là −1,33 m so với REF −1,46 m (lệch 0,13 m < 0,25 m) nên không lệch mốc tham chiếu và không được gán `L-Z`. Theo `audit_plan.md` §0, class Pedestrian tối đa là Hold cho tới khi box mở xác nhận.
- **lo1 `L-Z` sau khi sửa (đã chặn)**: sau khi lo1 được sửa dịch xy, vòng đo mặt đất quanh footprint dịch theo box nên chỉ số Cyclist nhảy 0,209 → 0,314 m và rule báo nhầm `L-Z`, dù đáy Car gần như không đổi (0,07 → 0,08 m) và cờ E6 trong lô giảm 18 → 5. Đã thử khớp mặt phẳng cho cả frame nhưng đường có dốc/vỉa hè nên lệch tới 0,4 m; cách chặn đúng là so chỉ số với cùng class ở 5 lô còn lại, ngưỡng 0,25 m (nhiễu của chỉ số là 0,05–0,10 m).
- **lo3 `L-YAW`**: 41% Cyclist ngược (n=17) cao nhất bảng nhưng lo1 26% (n=35) và lo6 37% (n=27) ở cùng dải; khoảng tin cậy ±12 điểm % nên không tách được. Script không gán `L-YAW`, chỉ ghi số để mở camera.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Lỗi lẻ**: thiếu box (E5) không có tín hiệu nào trong pre-label — script không thấy vật bị bỏ sót. Box ma (E6) chỉ được đánh dấu khi < 5 điểm trong box, nên một box ma nằm trên tường hoặc cột điện vẫn có điểm và lọt. Bù bằng mở box ở T4 và rút mẫu QC.
- **Sai class (E4)**: `rule_size` chỉ báo khi kích thước ra ngoài Bảng 4.3, còn Car 4,4 m bị gán Cyclist vẫn nằm trong khoảng của Cyclist. Chỉ mở box mới thấy.
- **Occluded sai (E8)** và **yaw lệch 20–130°**: box vẫn hợp lệ về hình học. Riêng `L-YAW` cần xem ảnh camera mới kết luận được, script chỉ đo được tương quan với Car gần nhất.
- **Lỗi trên class ít box**: Truck/Bus chỉ có ở lo2 (8 và 2 box), Pedestrian 5–13 box mỗi lô; dưới 5 box thì script bỏ qua, trên 5 box thì trung vị rất nhạy với một box sai. Nhóm bù bằng cách mở cả 8 box Truck của lo2 và toàn bộ Pedestrian của lo5 (10 box).
- **Ngưỡng chọn từ chính 6 lô này**: nếu một lỗi lặp trên cả 6 lô (lỗi model) thì "trung vị 5 lô còn lại" cũng lệch theo và rule sẽ im lặng. Đây là lý do nhóm vẫn giữ nhánh so với `REF_BASE`/Bảng 4.3 của README.

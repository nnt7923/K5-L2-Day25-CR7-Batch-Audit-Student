# Pre-label có tiết kiệm công không · Nhóm CR7

Người đo: P4. Frame Day 24 đã đo: `s03f06` (làn L3 của nhóm ở Day 24) · bản CSV sau khi sửa: `local/t1_final_v2.csv` (job CVAT 27, 15 cuboid, đã thêm 4 box bị sót) · Day 24 v1: snapshot khoá `r2_L3_K2.csv`, lưu thành `local/day24_v1.csv` · pre-label: PointPillars Day 14 với `best_config.json` của nhóm, 14 box (13 Car, 1 Cyclist) · lệnh: `python scripts/prelabel.py cost <A.csv> <B.csv> --frame s03f06`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 1 | 10 | 3 | 4 | 9,9 |
| pre-label → Day 24 v1 | 9 | 2 | 3 | 4 | 5,9 |
| bản bạn sửa → Day 24 v1 | 1 | 13 | 1 | 1 | 7,8 |

Vẽ mới toàn bộ tốn 1 × số box: 15 công cho bản tôi sửa, 15 công cho Day 24 v1. Sửa pre-label tiết kiệm được **34%** công so với vẽ lại bản của tôi (9,9 / 15) và **61%** so với vẽ lại Day 24 v1 (5,9 / 15). Trong 9,9 công của tôi có 4 công là thêm 4 box bị sót; phần sửa và xóa box của model chỉ tốn 5,9 công.

Bản tôi sửa lại **xa Day 24 v1 hơn** pre-label gốc (7,8 so với 5,9 công). Trong 10 box tôi sửa, 8 box có một cạnh lệch hơn 0,2 m, chủ yếu do tôi nới rộng để bao gương và hạ đáy sát đất; hướng chỉ thay đổi ở p8 và p12. Ví dụ Car p3: rộng 1,70 → 2,12 m, vượt cận trên 2,1 m của Bảng 4.3. Day 24 v1 giữ chiều rộng của model (khoảng 1,7–1,8 m), tức là không tính gương. Đây là chỗ hai người gán hiểu quy ước khác nhau, không phải lỗi của model. Bài học: phải thống nhất quy ước "có bao gương không" trước khi sửa, nếu không công sửa tăng mà chất lượng không tăng.

Một lỗi `checks.py` bắt được: p14 (Car tại x = 0,4, y = −0,1, cách xe thu dữ liệu 0,5 m). Luật `R_DAY` gắn E6 (box ma nằm trên chính xe thu dữ liệu), đúng với nhận định khi mở CVAT. · Một lỗi nó bỏ sót: p8 và p12 bị **ngược hướng 180°** (E1). Mở camera thấy đầu xe quay ngược; Day 24 v1 cũng lật yaw cả hai box (lệch 180°). `R_FLIP` lại gắn cờ p14, nhưng không gắn cờ p8 và p12, vì luật kích thước và số điểm không thấy được hướng xe. Ngoài ra script không bắt được vật thật bị model bỏ sót (E5). Day 24 v1 có 4 vật như vậy: Car (−0,1; 18,7), Car (2,8; 22,3), Truck (2,4; −21,2), Cyclist (−9,8; −37,3). Tôi đã vẽ thêm 4 box: hai Car phía sau (tâm lệch so với v1 0,36 m và 0,20 m), vật tại (2,6; −21,8) mà tôi gán là Car còn v1 gán là Truck (dài 3,96 m so với 3,08 m), và một Car tại (−0,05; −17,9) mà v1 không có. Tôi chưa vẽ Cyclist ở (−9,8; −37,3).

## 3 box tôi tin

Không box nào dùng được nguyên trạng theo quy ước của tôi: khi mở CVAT, cả 3 box "đẹp nhất" đều chưa sát đất hoặc chưa bao gương. Ba box dưới đây lệch ít nhất giữa pre-label và bản tôi sửa, và trùng khít với Day 24 v1 (tâm, cạnh, yaw lệch 0).

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s03f06 | p6 | Car | 0.89 | Cách 3,1 m, 1724 điểm. Sau khi sửa: tâm lệch 0,09 m, cạnh lệch 0,18 m, yaw lệch 0°, nằm trong dung sai nên là box duy nhất được tính "giữ nguyên". Chỉ chưa kéo hết điểm phía đuôi. |
| s03f06 | p2 | Car | 0.94 | Cách 9,7 m, 906 điểm. Tâm lệch 0,06 m, yaw lệch 0°. Chỉ chiều rộng lệch 0,26 m vì tôi nới ra để bao gương, và đáy chưa sát đất. Đúng vị trí và hướng. |
| s03f06 | p5 | Car | 0.92 | Cách 6,5 m, 1932 điểm (nhiều nhất frame). Tâm lệch 0,14 m, yaw lệch 0°. Chỉ chiều rộng lệch 0,24 m (gương) và đáy hơi cao. |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s03f06 | p8 | Car | 0.83 | Cách 35,9 m, chỉ 32 điểm. Đúng là ô tô, nhưng **ngược hướng 180°** (E1): yaw 1,63, trong khi p4 cùng làn x ≈ −3,5 có yaw 4,71. Đã lật yaw (lệch 177°) và hạ đáy (tâm lệch 0,52 m). |
| s03f06 | p12 | Car | 0.54 | Cách 31,3 m, 21 điểm. **Ngược hướng 180°** (E1): yaw 1,69, trong khi các xe làn x ≈ +3 có yaw ≈ 4,7. Đã lật yaw (lệch 171°). |
| s03f06 | p14 | Car | 0.50 | Cách 0,5 m, tâm nằm ngay trên xe thu dữ liệu, z = −0,50 (lơ lửng). Box ma (E6), đã xóa. |

Tôi tin model ở **vị trí và hướng của Car gần (< 15 m, > 450 điểm, score ≥ 0,89)**: 6 box Car như vậy (p1, p2, p3, p5, p6, p7) đều đúng hướng, và tâm lệch ≤ 0,15 m sau khi sửa. Tôi không tin model ở **xe xa (> 30 m, < 35 điểm)**: cả 2 box này đều ngược hướng, và 4 vật thật bị bỏ sót đều ở xa (18,7–37,3 m) hoặc thuộc class hiếm (Truck, Cyclist). Tôi cũng không tin **kích thước sát** của model: 8/10 box tôi sửa có ít nhất một cạnh lệch hơn 0,2 m so với cách tôi gán (đáy và gương).

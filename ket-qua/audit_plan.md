# Kế hoạch kiểm định · Nhóm CR7

Lớp K5-L2. Phân vai theo [TEAM.md](../TEAM.md): P1 Trường (lead), P2 Phúc (script), P3 Phú (nhật ký), P4 Long (QC), P5 Hiếu (giờ, slide).

Nguyên tắc chung: mỗi lô được so với **hai mốc** cùng lúc, (a) giá trị tham chiếu trong README/Bảng 4.3 và (b) **trung vị của 5 lô còn lại** cùng class. Chỉ cảnh báo lỗi cả lô khi lệch cả hai mốc. Lệch mốc (a) nhưng cả 6 lô cùng lệch như nhau thì coi là lỗi chung của model, ghi báo cáo lỗi model, không gán `L-*` cho lô. Chỉ xét class có ≥ 5 box trong lô và box trong bán kính ngang 50 m.

## 0. Số box theo class (trong bán kính 50 m)

Mỗi lô 6 frame.

| Lô | Tổng box | Car | Cyclist | Pedestrian | Truck | Bus |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 220 | 141 | 69 | 9 | 0 | 0 |
| lo2 | 145 (114 trong 50 m) | 61 | 30 | 13 | 8 | 2 |
| lo3 | 183 | 138 | 38 | 7 | 0 | 0 |
| lo4 | 170 | 135 | 30 | 5 | 0 | 0 |
| lo5 | 182 | 123 | 49 | 10 | 0 | 0 |
| lo6 | 192 | 128 | 59 | 5 | 0 | 0 |

Hệ quả: Car và Cyclist đủ box ở mọi lô để kết luận theo class. Pedestrian chỉ 5–13 box mỗi lô, Truck/Bus chỉ có ở lo2 và quá ít, nên cảnh báo trên các class này tối đa là Hold nếu không được box mở xác nhận.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- H1 (`L-Z`): có ít nhất một lô mà một class (dự kiến Car, class nhiều box nhất) bị dịch đều theo trục z, vì lỗi độ cao là lỗi cả lô dễ xảy ra nhất khi sai calib/offset mặt đất. Đo: trung vị (đáy box − `ground_z`) theo class. **Bác bỏ** nếu ở mọi lô, |trung vị (đáy − mặt đất)| ≤ 0,15 m **và** |trung vị đáy box − REF_BASE| ≤ 0,15 m.
- H2 (`L-SIZE`): có lô mà một class bị co giãn đều một hệ số (ví dụ Car dài hơn ~10–20%). Đo: trung vị l, w, h theo class; tỉ lệ box nằm trong Bảng 4.3. **Bác bỏ** nếu ở mọi lô, tỉ số trung vị (l, w, h) / trung vị 5 lô còn lại nằm trong [0,93; 1,07] **và** tỉ lệ box trong Bảng 4.3 ≥ 70%.
- H3 (`L-XY`): có lô mà box bị dịch đều trên mặt bằng. Đo: trung vị vector (tâm các điểm LiDAR trong box − tâm box) theo x, y, quy về lô. **Bác bỏ** nếu ở mọi lô, độ lớn trung vị vector lệch ≤ 0,2 m **và** số điểm trung vị trong box không thấp hơn 60% so với các lô khác.
- H4 (`L-YAW`): có lô mà Cyclist (hoặc một class) bị quay ngược 180°. Đo: tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m. **Bác bỏ** nếu ở mọi lô, tỉ lệ này ≤ tỉ lệ trung vị các lô khác + 20 điểm %, hoặc mẫu < 5 Cyclist có Car lân cận (khi đó chỉ Hold, không kết luận).
- H5 (`L-NONE`, chống báo nhầm): ít nhất 2 lô không có lỗi cả lô; lỗi lẻ (E5 thiếu box, E6 box ma) phân bố đều giữa các lô. **Bác bỏ** nếu tỉ lệ E6 của một lô cao hơn gấp đôi trung vị các lô khác và lặp trên ≥ 30% box một class (khi đó cân nhắc `L-OTHER`).

## 2. Thống kê sẽ tính (script `src/batch_checks.py`)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Truck, Bus, Cyclist, Pedestrian | đáy tham chiếu trong README và trung vị 5 lô còn lại | lệch > 0,25 m so với REF_BASE **và** > 0,2 m so với các lô khác |
| Trung vị (đáy box − `ctx.ground_z`) | như trên | 0 và các lô khác | \|trung vị\| > 0,2 m, ≥ 60% box cùng dấu |
| Trung vị l, w, h | như trên | Bảng 4.3, trung vị 5 lô còn lại | tỉ số ngoài [0,9; 1,1] so với các lô khác |
| Tỉ lệ box trong Bảng 4.3 | như trên | các lô khác | < 70% **và** thấp hơn trung vị các lô khác ≥ 20 điểm % |
| Trung vị (tâm điểm trong box − tâm box), x và y | như trên | 0 và các lô khác | độ lớn > 0,25 m và gấp ≥ 2 lần trung vị các lô khác |
| Tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất ≤ 8 m | Cyclist | các lô khác | > trung vị các lô khác + 25 điểm %, n ≥ 5 |
| Tỉ lệ box bị cờ theo mã E2, E3, E6 | mọi class | các lô khác | gấp ≥ 2 lần trung vị các lô khác (chỉ để chọn box mở, không tự kết luận) |

Ngưỡng có thể chỉnh sau khi chạy lần đầu trên 6 lô; mọi lần chỉnh ghi ở mục 5.

## 3. Ngân sách 40 lần mở box

T1 dùng frame Day 24 (không thuộc 6 lô) nên T1 không tốn lượt.

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 0 | 6 |
| lo2 | 0 | 4 | 2 | 0 | 6 |
| lo3 | 0 | 4 | 2 | 0 | 6 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| Dự phòng chung | 0 | 0 | 0 | 4 | 4 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

Cách rút box:
- Lô **có cảnh báo**: vòng 2 mở 3 box bị lệch mạnh nhất theo chỉ số đã cảnh báo (mỗi box một frame khác nhau) + 1 box ngẫu nhiên cùng class; xem view bên và ít nhất 1 ảnh camera. Vòng 3 mở 2 box **khác** (không trùng box đã mở) sau khi sửa để xác minh.
- Lô **không cảnh báo**: vòng 2 mở 2 box ngẫu nhiên của class nhiều box nhất + 2 box có cờ E nặng nhất; vòng 3 chỉ dùng lượt nếu đã sửa hoặc thấy nghi vấn, lượt thừa trả về dự phòng.
- Box ngẫu nhiên rút bằng `random.seed("CR7")` trên danh sách (frame, box_id) của lô.
- Dự phòng chỉ cấp cho lô có bằng chứng mơ hồ (sau vòng 2 vẫn chưa quyết được) hoặc cần xem camera cho `L-YAW`. P3 (Phú) giữ sổ, cộng `opened=Y` sau mỗi vòng bằng `python scripts/audit_report.py ket-qua/audit_log.csv`.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một batch: mở tối đa 3 box, xem góc nhìn bên và camera để xác nhận trước khi sửa cả batch. Riêng `L-YAW` phải xem ảnh camera ít nhất 2 box.
- Coi batch **không có lỗi hàng loạt** khi không chỉ số nào ở mục 2 vượt ngưỡng **và** các box mở ngẫu nhiên không cho thấy cùng một lỗi lặp; vẫn mở ngẫu nhiên 2 box để tránh bỏ sót.
- **Kết luận là lỗi hàng loạt** khi (1) chỉ số vượt ngưỡng trên một class có ≥ 5 box, (2) lệch rõ so với trung vị các lô khác, và (3) ≥ 2/3 box mở xác nhận cùng hướng lệch. Thiếu (3) thì Hold.
- **Tham số sửa** lấy từ chính số đo (ví dụ `dz` = −trung vị (đáy − mặt đất); hệ số co giãn = trung vị các lô khác / trung vị lô lỗi; `dyaw` = π cho Cyclist quay ngược), áp bằng `scripts/fix_lot.py --class <class>`.
- **Giữ phép sửa** khi chạy lại `batch_report_sau_sua.json` thì chỉ số về trong ngưỡng, tỉ lệ cờ E không tăng, và 2 box xác minh đều đúng. Ngược lại thì hoàn tác.
- Quyết định Release/Hold/Rework theo bảng trong README, áp cho tệp cuối sau sửa; Hold/Rework ghi `root_cause`.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- **15:00** · Ngưỡng `L-Z` dùng 0,30 m (= đúng ngưỡng E2 trong README) thay cho 0,20 m ở mục 2, và vẫn giữ điều kiện lệch **cả ba** mốc (đáy − `ground_z` > 0,30 m, \|đáy − REF_BASE\| > 0,25 m, \|đáy − trung vị 5 lô còn lại\| > 0,20 m). Lý do: với 0,20 m, lo1 (Cyclist 0,209 m) và lo4 (Cyclist 0,213 m) bị cảnh báo nhầm `L-Z` dù cả hai lô đều nằm trong 0,21 m. Sau khi đổi, chỉ lo6 vượt (Car 0,518 · Cyclist 0,555 · Pedestrian 0,873).
- **15:00** · `L-SIZE` chỉ cảnh báo khi **co giãn đều**: ba tỉ số l, w, h so với 5 lô còn lại phải có max/min ≤ 1,06 và trung bình lệch > 10%. Lý do: lo2 Cyclist có bề rộng 0,78 m so với 0,70 m (tỉ số 1,11) và chiều cao 1,48 m (tỉ số 0,85); nếu chỉ xét "một chiều lệch > 10%" thì lo2 bị báo nhầm `L-SIZE`, trong khi lo4 có cả ba tỉ số 0,88 / 0,86 / 0,85 (lệch đều ~13%) và 0% box Car nằm trong Bảng 4.3.
- **15:05** · `L-YAW` nâng mẫu tối thiểu từ 5 lên **30 cặp** Cyclist–Car trong 8 m trước khi được gán `L-YAW`. Lý do: lọc 8 m làm mẫu rơi còn n=17 ở lo3, khoảng tin cậy ±12 điểm %, nên 41% của lo3 chồng lấn 26% của lo1. Số đo: lo1 26% (n=35) · lo2 0% (n=3) · lo3 41% (n=17) · lo4 20% (n=15) · lo5 13% (n=23) · lo6 37% (n=27). Dưới 30 cặp, chỉ số này dùng để chọn box mở ở T4, không dùng để kết luận.
- **15:10** · Thêm rule `L-YAW` và `L-XY` vào `src/batch_checks.py`; `L-XY` chỉ cảnh báo khi ≥ 2 class cùng lệch (quy định ở mục 2 là "một class > 0,25 m và ≥ 2× lô khác"). Lý do: lo2 Car lệch 0,46 m nhưng Cyclist 0,08 m và Pedestrian 0,01 m — lệch một class là hình học "chỉ thấy mặt gần cảm biến", không phải dịch cả lô; lo1 lệch ở Cyclist 0,29 m và Pedestrian 0,32 m (hai class).
- **16:00** · `L-Z` thêm điều kiện thứ tư: \|trung vị (đáy − mặt đất) − cùng chỉ số của 5 lô còn lại\| > 0,25 m. Lý do: vòng đo mặt đất quanh footprint dịch theo box, nên khi lo1 được sửa dịch xy (độ lệch tâm 0,29 m → 0,03 m) chỉ số Cyclist nhảy 0,209 → 0,314 m và bị báo nhầm `L-Z` dù đáy Car gần như không đổi (0,07 → 0,08 m). Đã thử thay bằng mặt phẳng khớp cả frame nhưng đường có dốc và vỉa hè nên lệch tới 0,4 m (lo1 Cyclist thành 0,58 m), nên giữ vòng cục bộ và chặn bằng so sánh với các lô. Nhiễu của chỉ số là 0,05–0,10 m nên ngưỡng 0,25 m nằm trên nhiễu. Sau khi thêm: trước sửa vẫn đúng 3 lô (lo1 `L-XY` · lo4 `L-SIZE` · lo6 `L-Z`), sau sửa không còn cảnh báo nào.
- thay đổi 14:54: vòng 2 của lo4 và lo6 không mở "3 box lệch mạnh nhất" như mục 3 mà mở thêm Car điển hình (sát trung vị lô) vì box cực đoan là box ma: lo6 s05f41:p5 đáy cao hơn mặt đất 1,51 m nhưng nằm trên cửa sổ xe buýt, 3/4 box nhỏ nhất của lo4 là box ma hoặc xe máy.
- thay đổi 14:54: lo4 dùng 2 lượt dự phòng (s02f06:p12, s05f09:p19) để xác nhận L-SIZE vì 3/4 lượt đầu không đại diện; lo3 và lo5 mỗi lô dùng 2 lượt dự phòng để kiểm giả thuyết "Car bị vẽ nhỏ" (kết quả: 3 box ma, 1 xe bán tải). Dự phòng dùng 6 lượt thay vì 4, bù bằng lo2 chỉ dùng 4/6 và lo3, lo5 không có vòng 3.
- thay đổi 14:54: lo6 đổi dz từ -0,45 sang -0,40 sau khi có phép đo thứ hai (điểm LiDAR thấp nhất dưới footprint); mở lại 3 box xác minh trên bản cuối nên lo6 dùng 9 lượt thay vì 6. Tổng opened=Y là 39 trên 40.
- thay đổi 14:54: lo3 có thêm kiểm L-YAW cho Cyclist (3 box bị cờ ngược yaw) trước khi quyết; không phát hiện L-YAW, cả 3 là box ma hoặc không rõ.
- thay đổi 15:45: lo6 đổi dz từ -0,40 về -0,45. Lý do: so với trung vị đáy − mặt đất của 5 lô sạch (Car 0,079, Cyclist 0,116 m), lo6 gốc lệch 0,439 m ở cả Car và Cyclist; -0,45 để lại sai số 0,011 m so với 0,039 m của -0,40. Không mở thêm box: hai box xác minh s04f47:p6, s01f56:p3 đã OK trên bản -0,45.

# Báo cáo cá nhân · Day 25 · Trần Nguyễn Hữu Phúc (03303) · P2

Nhóm CR7, lớp K5-L2. Vai P2: script đo cả lô (`src/batch_checks.py`, `fix_lot.py`, `batch_report*.json`, `script_note.md`). Task CVAT giữ: lo3 (`D25-CR7-lo3`, task 42, 6 frame, 183 box).

Cách làm: tôi viết rule rồi đo bằng script trên 6 lô, không mở box ở vòng 1; chỉ mở box khi vòng 2 bắt đầu, đúng như `audit_plan.md`. Phần tính toán và dựng bảng có dùng AI hỗ trợ; mọi ngưỡng đều lấy từ `audit_plan.md §2` hoặc từ README (E2 0,3 m, Bảng 4.3), và tôi kiểm lại bằng cách chạy `python src/batch_checks.py data` trên dữ liệu gốc — ai cũng tái lập được cùng con số.

## Phần việc và đầu ra

| Đầu ra | Kết quả |
|---|---|
| `src/batch_checks.py` | 4 rule cả lô (`L-Z`, `L-SIZE`, `L-XY`, `L-YAW`) + bước tính `lot_stats()` một lần cho cả 6 lô để so chéo lô. Một lô chỉ bị gán `L-*` khi lệch **cả** mốc README **và** trung vị 5 lô còn lại; class cần ≥ 5 box |
| `ket-qua/batch_report.json` | lo1 `L-XY` · lo4 `L-SIZE` · lo6 `L-Z`; lo2, lo3, lo5 `L-NONE` |
| `ket-qua/flags.csv` | 516 cờ box (E2/E3/E6) trên 6 lô |
| `ket-qua/batch_report_sau_sua.json` | sau khi áp `lo1/lo4/lo6_fixed.json`: **không còn cảnh báo nào** |
| `ket-qua/script_note.md` | 3 mục: ngưỡng từng rule · 6 ca cảnh báo nhầm đã gặp · 5 loại lỗi script không bắt được |
| `ket-qua/audit_plan.md §5` | 6 dòng "thay đổi" có giờ và lý do (0,30 m cho `L-Z`, co giãn đều cho `L-SIZE`, n ≥ 30 cho `L-YAW`, ≥ 2 class cho `L-XY`, ngưỡng 0,25 m so với 5 lô) |
| Bảng class × khoảng cách × lô | 5 class × 5 dải khoảng cách × 6 lô, kèm tỉ lệ E2/E3/E6 và điểm trung vị trong box — chuyển cho P3 viết `model_defect_report.md` |
| QC lô mình giữ | 10 box lo3 rút theo seed `CR7`, chấm theo lô soi mắt từng box (đáy − mặt đất, kích thước so Bảng 4.3, số điểm trong box) |

## Phiếu cá nhân (đã điền)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Không phụ trách (T1 thuộc P4 và P1) | Không có lượt mở nào ở T1 nên T1 không trừ ngân sách | Dùng `prelabel_report.md` của Long khi cần số công sửa |
| Lô của tôi ở vòng 1 (lo3) | `L-NONE`, không có lỗi cả lô | Trung vị (đáy − mặt đất): Car +0,05 m, Cyclist +0,06 m, Pedestrian 0,00 m; kích thước trong Bảng 4.3; lệch tâm Cyclist 0,10 m. 51/183 box có ít nhất một cờ, nhưng rải đều 6 frame (trung vị từng frame −0,09 … +0,09 m) nên là lỗi lẻ | 7 Pedestrian và 8 Truck của lo2 là chỗ dễ sai nhất; giữ nguyên kết luận `L-NONE` |
| Lô của tôi ở vòng 2 (lo1, lo2) | lo1 có `L-XY`; lo2 **không** có lỗi cả lô | lo1: lệch tâm Cyclist 0,29 m và Pedestrian 0,32 m — hai class cùng lệch. lo2: Car lệch 1,23 m nhưng tách theo hướng cảm biến thì thành phần hướng tâm u = −1,17 m, tiếp tuyến v = 0,02 m, tức điểm chỉ thấy mặt gần xe, không phải dịch | lo2 chỉ có 8 Truck và 2 Bus, chưa kết luận được gì trên hai class này |
| Lô của tôi ở vòng 3 (xác minh sau sửa) | lo1 sau sửa sạch: lệch tâm Cyclist 0,29 → 0,03 m | Cờ E6 của lo1 giảm 18 → 5; `batch_report_sau_sua.json` không còn cảnh báo. lo4: 0% → 53% box Car trong Bảng 4.3. lo6: Car 0,52 → 0,07 m, Cyclist 0,56 → 0,11 m | Kiểm lại lo2 và lo3 sau khi có bản sửa — hiện hai lô này không có `_fixed.json` vì không có gì để sửa |
| Một cảnh báo của script mà tôi cho là nhầm | `L-Z` bật lên ở lo1 **sau khi** sửa dịch xy | Chỉ số Cyclist nhảy 0,209 → 0,314 m dù đáy Car gần như không đổi (0,07 → 0,08 m) và cờ E6 giảm 18 → 5: vòng đo mặt đất ôm quanh footprint dịch theo box | Đã thử khớp mặt phẳng cho cả frame nhưng đường có dốc và vỉa hè nên sai tới 0,4 m; cách chặn đúng là so chỉ số với cùng class ở 5 lô còn lại, ngưỡng 0,25 m (nhiễu của chỉ số 0,05–0,10 m) |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo3 s03f14:p19 — box Car có 5.125 điểm trong box, đáy cao hơn mặt đất 0,49 m | Nhìn kỹ số điểm và hình chiếu: box trùm cả mặt đường và toà nhà, không phải xe; rule `rule_points` (< 5 điểm) không bắt được vì box quá nhiều điểm | Ghi vào phiếu lỗi là box ma trên cảnh vật, không sửa như một lỗi `L-Z` của lô |

**Một điều tôi đổi sau khi tự đối chiếu:** bản đo sơ bộ lúc 14:30 của nhóm có hai chỗ tôi phải sửa khi viết rule chính thức. Thứ nhất, `L-YAW` của lo3: đo đúng metric kế hoạch (Car trong 8 m) chỉ còn n = 17, tỉ lệ 41% nhưng khoảng tin cậy ±12 điểm % nên chồng lấn lo1 26% (n = 35) và lo6 37% (n = 27) — tôi nâng mẫu tối thiểu lên 30 cặp và ghi lý do vào `audit_plan.md §5`. Thứ hai, `L-XY` của lo2: phải tách vector lệch theo hướng cảm biến mới thấy đó là artifact góc nhìn, nếu chỉ so trung vị toạ độ thì lo2 bị báo nhầm.

**Điều tôi vẫn phân vân:** ngưỡng 0,25 m cho `L-Z` khi so với 5 lô là con số tôi chọn để nằm trên nhiễu của vòng đo mặt đất, không phải ngưỡng vật lý. Nếu nhóm có thêm thời gian, nên thay vòng đo cục bộ bằng mặt phẳng cục bộ chỉ quanh box (bán kính 3 m) để chỉ số không phụ thuộc vị trí box.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh.**

Lỗi một box (E1–E8) chỉ đúng ở vài box và phải sửa từng box; lỗi cả lô là một sai lệch lặp trên mọi box cùng một class, nên một phép biến đổi chung sửa cả lô. Ví dụ `L-Z` ở lo6: trung vị (đáy box − mặt đất) là 0,518 m với Car (n = 128), 0,555 m với Cyclist (n = 59) và 0,873 m với Pedestrian (n = 5), trong khi 5 lô còn lại nằm trong 0,005–0,213 m. Ba class lệch **cùng chiều và cùng độ lớn** là dấu hiệu cả lô; nếu chỉ một box lệch 1,5 m thì đó là box ma (lo6 s05f41:p5). Người khác tái lập bằng `python src/batch_checks.py data` rồi đọc `median_z_car` trong `evidence`.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ phép sửa khi chỉ số đã canh về mức các lô sạch **và** không đẩy chỉ số khác ra ngoài ngưỡng. lo1 sửa dịch xy: lệch tâm Cyclist 0,29 → 0,03 m, Pedestrian 0,32 → 0,04 m, cờ E6 của lô 18 → 5; xác minh trên hai box không dùng khi chọn tham số (s04f15:p1, s03f49:p2). Ngược lại, khi tôi thấy `L-Z` bật lên ở chính lo1 sau sửa (Cyclist 0,209 → 0,314 m) thì tôi **không** hoàn tác phép sửa mà hoàn tác *kết luận*: đáy Car không đổi (0,07 → 0,08 m) và cờ E6 giảm, nên chỉ số đã bị vòng đo mặt đất làm nhiễu. Cách xác minh là so cùng một chỉ số của 5 lô còn lại: lo1 sau sửa 0,314 m chồng lấn lo4 0,213 m và lo6 (trước sửa) 0,555 m, nên không đủ tách khỏi nhiễu.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Chọn **Hold** với lô đó, vì 7 box dưới mức 8 box mỗi lô và mẫu quá nhỏ để kết luận Release. Ghi `qc_shortfall` trong `ket-qua/diagnosis.json` của lô, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause`; ghi số box thực tế và seed `CR7` vào `ket-qua/decision.md`. Lệnh `qc_sample.py draw` sẽ lấy hết box của lô đó rồi bù từ lô khác cho đủ 60. Giữ Hold đến lúc nộp; `labkit` cũng chặn việc đổi phán quyết lô này trong `verdict_revised.json` sau phản biện.

# Báo cáo cá nhân · Day 25 · Vũ Văn Long (03312) · P4

Nhóm CR7, lớp K5-L2. Vai P4: phụ trách QC (T1 `prelabel_report.md`, rút mẫu và chấm `qc.csv`, `decision.md`). Task CVAT tôi giữ: lo5 (`D25-CR7-lo5`, task 26); task T1 cho frame `s03f06` (task 27, job 27).

Cách làm: tôi xem box trực tiếp trong CVAT (3 khung Top/Side/Front và 7 ảnh camera), rồi đối chiếu với số đo từ script (`prelabel.py cost`, `batch_checks.py`, `qc_sample.py`).

## Phần việc và đầu ra

| Đầu ra | Kết quả |
| --- | --- |
| `ket-qua/prelabel_report.md` (T1) | Frame Day 24 `s03f06`. Pre-label PointPillars Day 14 với `best_config.json` có 14 box. Tôi sửa trong CVAT 10 box, xóa 3, thêm 4 box bị sót. Công sửa: pre-label → bản tôi sửa 9,9; pre-label → Day 24 v1 5,9; bản tôi sửa → v1 7,8. Tiết kiệm 34–61% so với vẽ lại. |
| `ket-qua/batch_report_sau_sua.json` | Chạy `batch_checks.py --fixed ket-qua` sau khi sửa lo1, lo4, lo6 để qua mốc `audit`. Bản này vẫn cảnh báo `L-Z` Cyclist ở lo1 (đáy −1,18 m so với tham chiếu −1,56, n = 69). Tôi báo P1/P2; P2 xác định đây là cảnh báo nhầm và sửa script. |
| `ket-qua/qc.csv` (rút mẫu) | `python scripts/qc_sample.py draw data --group CR7 --fixed ket-qua` lúc 16:09: 60 box (lo1 11, lo2 9, lo3 10, lo4 8, lo5 12, lo6 10). Tôi kiểm `lot_sha256` của cả 6 lô khớp tệp cuối, gồm `lo6_fixed.json` bản dz −0,45. |
| QC bằng mắt 12 box lo5 | Chấm trên task 26: 6 box E6 `nang`, 1 E3 `chinh`, 1 E2 `chinh`, 3 E3 `nhe`, 1 OK. Nhóm dùng đúng 12 dòng này cho lo5 trong `qc.csv` đã khóa ở `lock-d25` (reviewer P4). |

## QC lo5: hai cách chấm cho hai kết quả

Cùng 12 box lo5, P2 chấm bằng số đo script (đáy − mặt đất, số điểm trong box), tôi chấm bằng mắt trên CVAT và camera. Hai bản bị conflict khi push. Trước khi khóa, nhóm chọn bản của tôi cho lo5, vì chỉ xem camera mới phân biệt được box ma với box lơ lửng.

| Box lo5 | Tôi (camera) | P2 (số đo) |
| --- | --- | --- |
| s01f18:p29 | E6 nang, cây bị gán thành ô tô (score 0,16) | E2 chinh, đáy +0,87 m, 37 điểm |
| s02f33:p27 | E6 nang, bụi cây | E2 chinh, đáy −0,39 m, 34 điểm |
| s04f13:p2 | E6 nang, không có xe | OK, 77 điểm |
| s04f13:p13 | E6 nang, đè lên xe thu (cách 1,3 m) | OK, 536 điểm |
| s05f19:p7 | E6 nang, bụi cây bị gán thành người | E2 chinh, đáy +0,86 m |
| s05f19:p24 | E6 nang, box ma ở 46 m | OK, 12 điểm, không đo được mặt đất |
| s05f19:p25 | OK | E2 chinh, đáy −0,66 m |
| s05f19:p28 | E2 chinh | E2 chinh, đáy +0,48 m |

Tổng: tôi thấy 6/12 box ma, P2 thấy 5/12 E2 và 0 E6. Số đo hình học không phân biệt được "box lơ lửng" với "box không có vật": box ma trên bụi cây vẫn có điểm LiDAR (34–77 điểm), và p13 có 536 điểm chính là thân xe thu. Cả hai bản đều dẫn tới lo5 **Release**: box ma là lỗi chung của model ở nhiều lô. QC bằng camera của P3 ở lo4 cũng thấy 4/8 box ma trên bụi cây và vỉa hè; cờ E6 của script là lo1 18, lo3 4, lo4 9, lo5 10, lo6 8; T4 mở box thấy E6 ở lo3 4, lo5 4. Đây là lỗi lẻ, ghi vào phiếu TK, không phải lỗi cả lô.

## Phiếu cá nhân (đã điền)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm công nhưng không box nào dùng được nguyên trạng; model đúng vị trí và hướng ở Car gần, sai hướng ở xe xa | s03f06: 1/14 box giữ nguyên trong dung sai (p6); p8 và p12 ngược 180° (32 và 21 điểm, > 30 m); p14 là box ma trên xe thu; model sót 4 vật | Thống nhất quy ước "có bao gương không": tôi nới rộng để bao gương làm công sửa so với v1 tăng 5,9 → 9,0 |
| Lô của tôi ở vòng 1 (lo5) | `L-NONE`, đồng ý với script | `batch_report.json` không cảnh báo lo5; Pedestrian đáy − mặt đất +0,49 m (n = 10) nhưng đáy chỉ lệch tham chiếu 0,13 m | QC bằng mắt thấy 6/12 box ma; lỗi này lặp ở lo4 (4/8), nên là lỗi model, ghi vào báo cáo lỗi model |
| Lô của tôi ở vòng 2 (lo4) | `L-SIZE` Car, sửa ×1,16 hợp lý | Car 3,54 × 1,49 × 1,27 → 4,11 × 1,72 × 1,48 m; box trong Bảng 4.3 0% → 53%; cờ E3 49 → 2 | Tôi không mở box lo4 ở T4 (lượt mở do P3). QC lo4 (P3): 3/8 OK, 4 box ma, 1 E7, không box nào sai kích thước |
| Lô của tôi ở vòng 3 (lo3) | `L-NONE`, Release | QC 9/10 OK, 1 E2 chinh; đáy − mặt đất Car +0,05 m | Không mở thêm box vì ngân sách còn 1/40 |
| Một cảnh báo của script mà tôi cho là nhầm | `L-Z` Cyclist ở lo1 trong `batch_report_sau_sua.json` | Đáy Cyclist lo1 −1,18 m, nhưng lo4 (−1,14) cũng cao như vậy mà không bị cờ, nên đây là kiểu của model chứ không riêng lo1 | So với 5 lô còn lại trước khi cờ; P2 đã thêm điều kiện này |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | T1 s03f06:p2, p5 (score 0,94 và 0,92, gần, 906 và 1932 điểm) | Mở CVAT: đáy chưa sát đất, chưa bao gương; chiều rộng lệch 0,26 và 0,24 m sau khi sửa | Score cao không có nghĩa là kích thước sát; phải xem khung Side |

**Một điều tôi đổi sau khi mở box:** trước khi mở, tôi định ghi p2, p5, p6 là "3 box tôi tin" vì score cao và nhiều điểm. Mở ra thì cả 3 đều cần chỉnh, nên tôi chọn lại theo độ lệch đo được và ghi thẳng là không box nào dùng được nguyên trạng.

**Điều tôi vẫn phân vân:** QC nên chấm bằng mắt hay bằng số đo. Với lo5, chọn cách nào thì tỉ lệ box lỗi nặng thay đổi từ 0/12 đến 6/12. Nhóm nên ghi rõ cách chấm trong `decision.md` và cho hai người cùng chấm một số box để đo độ đồng thuận.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh.**

Lỗi một box chỉ có ở vài box, mỗi box một kiểu, và phải sửa từng box. Ví dụ lo5 s04f13:p13 là box ma đè lên xe thu (E6). Lỗi cả lô là cùng một sai lệch lặp trên gần như mọi box của một class, nên một phép biến đổi chung sửa được. Mã `L-SIZE` ở lo4: trung vị Car 3,54 × 1,49 × 1,27 m, trong khi 4 lô sạch là 4,05 × 1,73 × 1,49 m (tỉ số 0,88 / 0,86 / 0,85), và 0% Car lo4 nằm trong Bảng 4.3 so với 57% ở lô khác. Người khác tái lập bằng `python src/batch_checks.py data` rồi so trung vị l, w, h của Car theo lô.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ phép sửa khi chỉ số đã cảnh báo về gần các lô sạch, các cờ khác không tăng rõ, và box chưa dùng để đo cũng đúng. Lo4 ×1,16 (giữ đáy): Car trong Bảng 4.3 từ 0% lên 53% (lo3 61%, lo5 69%), cờ E3 từ 49 xuống 2, cờ E2 chỉ từ 52 lên 55. Xác minh trên box khác: nhóm mở lại s04f27:p1 và s03f52:p42 sau khi sửa (`fix_log.csv`), cả hai OK; QC sau đó không thấy box lo4 nào sai kích thước (3/8 OK, còn lại là 4 box ma và 1 box lệch tâm, đều là lỗi lẻ). Ngược lại, ở T1 tôi nới rộng box để bao gương thì công sửa so với Day 24 v1 tăng từ 5,9 lên 9,0. Phép sửa làm kết quả xa chuẩn hơn thì phải hoàn tác.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Chọn **Hold**, vì mẫu dưới 8 box không đủ bằng chứng. Lệnh rút mẫu lấy cả 7 box của lô đó và bù từ lô khác cho đủ 60. Nhóm xem hết 7 box, ghi `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"` và `root_cause` của lô trong `ket-qua/diagnosis.json`, rồi giữ Hold đến lúc nộp `submit-d25`.

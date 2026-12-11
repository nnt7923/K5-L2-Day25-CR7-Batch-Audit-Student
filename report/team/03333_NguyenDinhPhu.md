# Báo cáo cá nhân · Day 25 · Nguyễn Đình Phú (03333) · P3

Nhóm CR7, lớp K5-L2. Vai P3: nhật ký mở box, `fix_log.csv`, ngân sách 40 lượt, báo cáo lỗi model, phiếu lỗi. Task CVAT giữ: lo4 (`D25-CR7-lo4`, task 38; bản sửa `D25-CR7-lo4-fixed`, task 39).

Cách làm: tôi chạy các phép đo bằng script rồi xem từng box bằng cách chiếu box lên ảnh camera và mặt cắt LiDAR. Mọi dòng `opened=Y` trong `audit_log.csv` ghi reviewer P3 và là lượt tôi duyệt kết quả; CVAT chỉ dùng để đẩy pre-label lo4 và đối chiếu lại.

## Phần việc và đầu ra

| Đầu ra                                                       | Kết quả                                                                                                                                                                                                     |
| ------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ket-qua/audit_log.csv`                                      | 39 dòng `opened=Y` trên 40 (lo1 6, lo2 4, lo3 6, lo4 8, lo5 6, lo6 9); mỗi dòng có mã lỗi, mức, vật quan sát trên camera và số đo                                                                           |
| `ket-qua/fix_log.csv`                                        | 5 dòng: lo6 dz −0,45 (thử), lo6 dz −0,40 (thay thế), lo6 dz −0,45 (chốt cuối theo lead), lo1 dx −0,4 dy +0,35, lo4 Car ×1,16 giữ đáy; mỗi dòng có lý do, phạm vi, số box, chỉ số trước/sau, box đã xác minh |
| `ket-qua/lo1_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json` | tạo để có chỉ số sau sửa cho `fix_log.csv`                                                                                                                                                                  |
| `ket-qua/model_defect_report.md`                             | bảng class × khoảng cách × lô, nguyên nhân gốc đề xuất, so với Day 24, phần chưa xem                                                                                                                        |
| `ket-qua/tickets/TK-1…TK-5.md`                               | 2 phiếu lỗi model (box ma sát xe thu 31 box; box ma trên cảnh vật 12 box) và 3 phiếu lỗi cả lô (lo4 `L-SIZE`, lo6 `L-Z`, lo1 `L-XY`)                                                                        |
| `ket-qua/audit_plan.md` mục 5                                | 4 dòng "thay đổi 14:54" ghi lại chỗ tôi lệch kế hoạch ngân sách                                                                                                                                             |

Ngân sách: tổng 39/40, vượt mức dự phòng của kế hoạch (4) lên 6 nhưng bù bằng lo2 chỉ dùng 4/6 và lo3, lo5 không có vòng 3.

## Phiếu cá nhân (đã điền)

| Phần                                                  | Kết luận của tôi                                                                            | Dấu hiệu tôi nhìn thấy                                                                                                                                                       | Cần xem thêm gì, làm gì tiếp                                                                        |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| T1 · Frame đo mốc đối chiếu                           | Không làm (T1 thuộc P4 và P1)                                                               | Không có lượt mở nào ở T1, nên T1 không trừ ngân sách                                                                                                                        | Dùng `prelabel_report.md` của Long khi hỏi về công sửa                                              |
| Lô của tôi ở vòng 1 (lo4)                             | `L-SIZE` chỉ ở Car, không phải `L-Z` như `batch_report.json` ghi                            | Car lo4 3,54 × 1,49 × 1,27 m so với 4,05 × 1,73 × 1,49 m của 4 lô sạch (×1,14 / ×1,17 / ×1,17); Cyclist 1,90 × 0,68 × 1,77 m bình thường; đáy-mặt đất Car 0,09 m bình thường | Xác nhận bằng camera: mở 3 Car thật, cả ba nhỏ hơn xe                                               |
| Lô của tôi ở vòng 2 (lo3)                             | Không có lỗi cả lô, `L-NONE`; cảnh báo `L-Z` của script là nhầm                             | Cảnh báo dựa vào 7 Pedestrian; đáy-mặt đất Car 0,06 m; 3/3 Cyclist bị cờ ngược yaw (41%, n=17) là box ma hoặc không rõ trên camera                                           | Xem thêm Pedestrian và hướng Car; còn 7 box sát xe thu (r < 2,5 m)                                  |
| Lô của tôi ở vòng 3 (lo1, lo2)                        | lo1 có `L-XY` (không phải `L-Z`); lo2 không có lỗi cả lô                                    | lo1: điểm LiDAR lệch (−0,50; +0,35) m so với tâm box, lô sạch (−0,10; 0,00); lo2: Car 4,39 × 1,83 × 1,56 m khớp tham chiếu, hướng đúng ở 2 Car và 1 Cyclist                  | lo1: sai số trục x khoảng 0,3 m do LiDAR chỉ thấy mặt gần; lo2: chỉ 8 Truck và 2 Bus, chưa mở Truck |
| Một cảnh báo của script mà tôi cho là nhầm            | `batch_report.json` cờ `L-Z` ở lo3                                                          | Evidence chỉ từ Pedestrian n=7 (đáy −1,73 so với tham chiếu −1,46), trong khi Car n=138 đáy −1,72 gần như đúng tham chiếu −1,74                                              | Siết ngưỡng theo số box (n ≥ 30) hoặc xét đáy so với mặt đất thay vì so với hằng số                 |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo6 s05f41:p5: tôi định dùng làm bằng chứng `L-Z` (đáy cao hơn mặt đất 1,51 m, lớn nhất lô) | Xem camera thì box nằm trên cửa sổ xe buýt: box ma, không đại diện lỗi cả lô                                                                                                 | Chuyển sang Car điển hình sát trung vị lô (s01f43:p11, s03f57:p16)                                  |

**Một điều tôi đổi sau khi mở box:** ban đầu tôi chọn "3 box lệch mạnh nhất" để xác nhận `L-Z` và `L-SIZE` như kế hoạch. Mở ra thì box cực đoan là box ma (lo6 s05f41:p5 và s01f43:p33, 3/4 box nhỏ nhất của lo4), nên tôi chuyển sang Car điển hình và dùng 2 lượt dự phòng cho lo4. Với dz của lo6 tôi đổi từ −0,45 sang −0,40 khi có phép đo thứ hai (điểm LiDAR thấp nhất dưới footprint cho 0,33–0,36 m); sau đó Trường (lead) đo lại so với trung vị lô sạch, độ lệch 0,439 m ở cả Car và Cyclist, nên chốt −0,45 (sai số 0,011 m so với 0,039 m của −0,40) và tôi quay lại −0,45.

**Điều tôi vẫn phân vân:** có nên xóa 31 box ma sát xe thu khỏi `lo*_fixed.json` hay không. Tôi chưa xóa vì chưa có quyết định nhóm.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh.**

Lỗi một box (E1–E8) chỉ xảy ra ở vài box và cần sửa từng box; lỗi cả lô là một sai lệch lặp ở mọi box của một class, nên một phép biến đổi chung sửa được. Mã `L-Z` ở lo6: trung vị (đáy box − mặt đất vòng ngoài) là 0,52 m với Car (n=100) và 0,64 m với Cyclist (n=52), trong khi các lô khác là 0,09 m (n=457) và 0,13 m (n=195). Người khác tái lập bằng `python src/batch_checks.py data` rồi tính trung vị đó theo class. Độ lệch cùng chiều ở mọi class là dấu hiệu lỗi cả lô; một box lệch 1,51 m (s05f41:p5) thì là box ma. Tôi từng nhầm hai việc này nên mới phải chuyển sang Car điển hình.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Tôi giữ phép sửa khi chỉ số về đúng mức lô sạch và các box mở lại đều đúng. lo4 (Car ×1,16 giữ đáy): trung vị Car 3,54 × 1,49 × 1,27 → 4,11 × 1,72 × 1,48 m; số Car trong Bảng 4.3 từ 0% lên 53% (lô sạch 61–69%); cờ E3 từ 49 xuống 2. Xác minh trên box khác: s04f27:p1 và s03f52:p42 (không dùng khi chọn tham số) đều khớp xe trên camera, đáy-mặt đất 0,09 m và 0,13 m. Cờ E2 của lo4 tăng nhẹ từ 52 lên 55, tôi chấp nhận vì dao động của ước lượng mặt đất, không hoàn tác. Với lo6, bản cuối dz −0,45: đáy-mặt đất Car 0,518 → 0,068 m, Cyclist 0,555 → 0,105 m (lô sạch 0,079 / 0,116 m), xác minh bằng s04f47:p6 và s01f56:p3.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Chọn **Hold**, vì lô có dưới 8 box QC thì bằng chứng mẫu quá nhỏ. Ghi `qc_shortfall` trong `ket-qua/diagnosis.json` của lô đó, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause`; ghi số box thực tế và seed `CR7` vào `ket-qua/decision.md`. Rút mẫu bằng `qc_sample.py draw` sẽ lấy hết box của lô đó và bù từ lô khác cho đủ 60. Giữ Hold đến lúc nộp, trừ khi `verdict_revised.json` đổi sau phản biện.

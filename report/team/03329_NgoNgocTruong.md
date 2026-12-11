# Báo cáo cá nhân · Day 25 · Ngô Ngọc Trường (03329) · P1

Nhóm CR7, lớp K5-L2. Vai P1: lead, kế hoạch kiểm định, luật quyết định, nguyên nhân gốc, `diagnosis.json`, Git và máy chung (giữ đủ 6 lô). Task CVAT giữ: lo1 (`D25-CR7-lo1`, task 39; bản sửa `D25-CR7-lo1-fixed`), lo2 (`D25-CR7-lo2`, task 40).

Cách làm: tôi chia việc, viết `audit_plan.md` và push trước 15:00, đo số liệu sơ bộ cho cả 6 lô để nhóm viết rule, rồi duyệt các phép sửa và chốt quyết định. Phần đo số và soạn văn bản có dùng AI hỗ trợ, chỉ trên số liệu nhãn và kết quả script; QC 20 box lo1, lo2 tôi tự soi trong CVAT và tự quyết mã lỗi.

## Phần việc và đầu ra

| Đầu ra | Kết quả |
|---|---|
| `ket-qua/audit_plan.md` | 5 giả thuyết bác bỏ được (`L-Z`, `L-SIZE`, `L-XY`, `L-YAW`, `L-NONE`), bảng 7 chỉ số và ngưỡng, ngân sách 6 lượt/lô + 4 dự phòng; push trước 15:00 |
| `TEAM.md` | phân vai P1–P5, máy giữ task từng lô |
| Chốt lo6 dz −0,45 | đo so với trung vị 5 lô sạch: lo6 lệch 0,439 m ở cả Car và Cyclist; −0,45 sai số 0,011 m, −0,40 sai số 0,039 m |
| Phân tích lo1 sau sửa | cảnh báo `L-Z` sau sửa là do vòng đo mặt đất dịch theo box; đáy Cyclist lo1 −1,18 m bằng lo4 −1,14 m → lỗi model |
| QC lo1 (11 box), lo2 (9 box) | lo1: 6 OK, 4 E2 (Cyclist/Ped lơ lửng 0,50–0,87 m), 1 E6; lo2: 6 OK, 2 E2, 1 E3 (xe van gán Car) |
| `ket-qua/diagnosis.json`, `decision.md` | 6 lô Release; lo1 `L-XY`, lo4 `L-SIZE`, lo6 `L-Z`; lo2, lo3, lo5 `L-NONE` |
| Git | sửa `.gitignore`, khôi phục dòng QC bị ghi đè, tag `lock-d25` (commit `ed34914`, 17:11) |

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Không đo trực tiếp (P4 làm) | Công sửa pre-label 9,9 công, tiết kiệm 34% so với vẽ lại | Thống nhất quy ước "bao gương" trước khi sửa |
| Lô của tôi ở vòng 1 (lo1, lo2) | lo1 nghi `L-XY`; lo2 không có lỗi cả lô | lo1: tâm điểm lệch cùng hướng ở Cyclist và Ped; lo2: Car lệch ±1,9 m theo cả hai chiều | lo2: tách lệch theo hướng cảm biến |
| Lô của tôi ở vòng 2 (lo6) | `L-Z` mọi class | Đáy − mặt đất Car 0,518, Cyclist 0,555 m so với 0,079 / 0,116 m ở lô sạch | Chọn dz bằng so sánh với lô sạch, không dùng box cực đại (box ma) |
| Lô của tôi ở vòng 3 (lo5) | Không có lỗi cả lô | Không rule nào vượt ngưỡng; QC thấy nhiều box ma (6/12) | So tỉ lệ box ma với lo4 (4/8) |
| Một cảnh báo của script mà tôi cho là nhầm | `L-Z` của starter ở lo1, lo3, lo4 | So với mặt đất thật thì chỉ lo6 lệch rõ (lo1, lo3, lo4: 0,05–0,21 m) | So mỗi lô với trung vị 5 lô còn lại |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo1 s01f59 p41 (Car) | Số đo bình thường (đáy −0,07 m) nhưng chỉ 18 điểm, camera không có xe → box ma (E6) | Số đo bình thường chưa đủ, phải xem camera |

**Một điều tôi đổi sau khi mở box:** lo6 từ dz −0,40 về −0,45, và lo5 từ Hold sang Release khi QC lo4 cho thấy box ma cũng lặp ở lô khác (4/8), tức là lỗi lẻ của model chứ không riêng lo5.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box chỉ ở vài box và phải sửa từng box; lỗi cả lô là cùng một sai lệch lặp trên cả một class (hoặc mọi class), nên một phép biến đổi chung sửa được và độ lệch phải rõ so với các lô khác của cùng model. Ví dụ `L-Z` ở lo6: trung vị (đáy box − mặt đất quanh box) là 0,518 m với Car (n=128) và 0,555 m với Cyclist (n=59), trong khi trung vị 5 lô còn lại là 0,079 m và 0,116 m; hai class cùng lệch 0,439 m. Xác minh bằng `python src/batch_checks.py data` và xem `evidence` của lo6 trong `batch_report.json`.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ khi chỉ số về đúng mức lô sạch, `batch_report_sau_sua.json` hết cảnh báo, và box mở lại (không dùng khi chọn tham số) đều đúng. lo6 với dz −0,45: đáy − mặt đất Car 0,518 → 0,068 m, Cyclist 0,555 → 0,105 m, so với lô sạch 0,079 / 0,116 m; bản −0,40 để lại +0,039 m nên tôi không giữ. Xác minh trên s04f47:p6 và s01f56:p3: đáy box sát mặt đường, khớp xe trên camera. Ở lo1, chỉ số Cyclist tăng sau sửa (0,21 → 0,31 m) nhưng tôi vẫn giữ vì đáy box không đổi và lệch tâm giảm 0,28 → 0,03 m.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Chọn **Hold** và giữ đến lúc nộp. Ghi `qc_shortfall` trong `ket-qua/diagnosis.json` của lô đó (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) kèm `root_cause`, và ghi số box thực tế cùng seed vào `ket-qua/decision.md`.

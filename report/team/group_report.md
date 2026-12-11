# Báo cáo nhóm · Day 25 · CR7 (K5-L2)

- **Nhóm:** CR7 · **Level/Lớp:** K5-L2 · 5 thành viên: Trường (P1, lead) · Phúc (P2, script) · Phú (P3, nhật ký) · Long (P4, QC) · Hiếu (P5, giờ giấc và slide).
- **Phân công và chia vòng:** [TEAM.md](../../TEAM.md). Máy chung giữ đủ 6 lô để chạy script và QC; mỗi lô có một task gốc trên máy của người phụ trách.
- **Ngân sách soi:** 39/40 lượt (`python scripts/audit_report.py ket-qua/audit_log.csv`), 8 box được đánh dấu `fixed`. QC dùng 60 box, không tính vào ngân sách.

Script đo cả lô: `src/batch_checks.py` với 4 rule (`L-Z`, `L-SIZE`, `L-XY`, `L-YAW`). Nguyên tắc nhóm chốt trong [audit_plan.md](../../ket-qua/audit_plan.md): một lô chỉ bị gán `L-*` khi lệch **cả** mốc tham chiếu trong README **và** trung vị 5 lô còn lại; một class cần ≥ 5 box mới được coi là bằng chứng. Cả 6 lô có 516 cờ box (E2/E3/E6) ghi ở [flags.csv](../../ket-qua/flags.csv).

## Bảng 6 lô

| Lô | Chẩn đoán ban đầu | Phép sửa giữ lại | Kết quả QC | Quyết định |
|---|---|---|---|---|
| lo1 | `L-XY`: lệch tâm Cyclist 0,29 m và Pedestrian 0,32 m (2 class) | dịch `dx −0,4 · dy +0,35` | lệch tâm Cyclist 0,29 → 0,03 m, Pedestrian 0,32 → 0,04 m; cờ E6 18 → 5; 4/11 box QC còn cờ E2 | Release |
| lo2 | `L-NONE`. Car lệch tâm 1,23 m nhưng toàn bộ theo hướng cảm biến (u = −1,17 · v = 0,02) | không sửa | 2/9 box QC có cờ E2; kích thước Car khớp Bảng 4.3 | Release |
| lo3 | `L-NONE`: đáy − mặt đất 0,00–0,06 m; 51/183 box có cờ nhưng rải đều 6 frame | không sửa | 1/10 box QC có cờ E2 | Release |
| lo4 | `L-SIZE` chỉ ở Car: 3,54×1,49×1,27 m so với 4,04×1,74×1,50 m ở 5 lô còn lại | co giãn ×1,16 giữ đáy | 0% → 53% box Car trong Bảng 4.3; cờ E3 49 → 2 | Release |
| lo5 | `L-NONE`. Pedestrian +0,49 m nhưng n = 10, đáy − REF chỉ lệch 0,13 m | không sửa | 5/12 box QC có cờ E2, nằm ở 4 frame khác nhau | Release |
| lo6 | `L-Z` ở cả 3 class: Car +0,518 · Cyclist +0,555 · Pedestrian +0,873 m | `dz −0,45` | Car 0,518 → 0,068 m, Cyclist 0,555 → 0,105 m (lô sạch 0,079 / 0,116) | Release |

Bằng chứng chi tiết: [batch_report.json](../../ket-qua/batch_report.json) (trước sửa), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) (sau sửa — không còn cảnh báo nào), [fix_log.csv](../../ket-qua/fix_log.csv) (tham số, lý do, số trước/sau từng phép sửa), [qc.csv](../../ket-qua/qc.csv) (60 box, seed `CR7`), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json), 5 phiếu [tickets/](../../ket-qua/tickets/) và [model_defect_report.md](../../ket-qua/model_defect_report.md).

## Kết luận sau phản biện và điều nhóm bỏ sót

Cả 6 lô đều **Release**: ba lô lỗi cả lô (lo1, lo4, lo6) đã được sửa bằng một phép biến đổi và chỉ số về mức các lô sạch; ba lô còn lại vốn không có lệch hệ thống, chỉ có lỗi lẻ của model — loại lỗi này ghi vào phiếu, không hạ quyết định.

Điều nhóm bỏ sót và đã sửa trong lúc làm:

- **Báo nhầm `L-Z` ở lo1 ngay sau khi sửa.** Vòng đo mặt đất ôm quanh footprint nên dịch xy làm chỉ số nhảy 0,209 → 0,314 m, trong khi đáy Car không đổi. Nhóm thêm điều kiện so cùng chỉ số với 5 lô còn lại (ngưỡng 0,25 m) và ghi lại ở `audit_plan.md §5`.
- **`L-YAW` của lo3 không được kết luận.** Đo đúng metric kế hoạch (Car trong 8 m) chỉ còn n = 17, khoảng tin cậy ±12 điểm % nên không tách được khỏi lo1 (26%, n = 35) và lo6 (37%, n = 27); nhóm nâng mẫu tối thiểu lên 30 cặp thay vì kết luận sớm.
- **Bẫy "Rework" từ công cụ.** `qc_sample.py summary` gợi ý Rework cho lo1 (36%) và lo5 (42%) vì ngưỡng thô "> 1/3 box lỗi"; nhóm không dùng, vì `batch_report_sau_sua.json` không còn cảnh báo và tỉ lệ này nằm cùng dải với các lô đã xác nhận sạch.
- **Chưa dọn box ma.** Khoảng 43 box ma (sát xe thu, trên cảnh vật) được ghi trong phiếu nhưng chưa xoá khỏi `lo*_fixed.json` vì chưa thống nhất có nên làm trong phạm vi bài.
- **Giới hạn của cách chấm QC.** QC chấm theo số đo hình học trước, sau đó mở CVAT xác nhận các box bị cờ; các box "OK" không phải tất cả đều được nhìn tận mắt.

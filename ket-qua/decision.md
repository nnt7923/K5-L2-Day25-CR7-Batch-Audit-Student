# Quyết định cho 6 lô · Nhóm CR7

Seed QC: `random.seed("CR7")` · lệnh: `python scripts/qc_sample.py draw data --group CR7` · số box: 60/60 hợp lệ (lo1 11 · lo2 9 · lo3 10 · lo4 8 · lo5 12 · lo6 10).

| Lô | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---|---|
| lo1 | Release | `L-XY` đã sửa | 4/11 | 0 | cảm biến | Dịch xy −0,4 ; +0,35: lệch tâm Cyclist 0,29 → 0,03 m, Pedestrian 0,32 → 0,04 m; cờ E6 của lô 18 → 5; `batch_report_sau_sua.json` không cảnh báo |
| lo2 | Release | `L-NONE` | 2/9 | 0 | model | Không có lệch hệ thống: Car lệch tâm 1,23 m nhưng toàn bộ theo hướng cảm biến (u = −1,17 · v = 0,02) nên là "chỉ thấy mặt gần"; kích thước Car khớp Bảng 4.3 |
| lo3 | Release | `L-NONE` | 1/10 | 0 | model | Trung vị đáy − mặt đất: Car +0,05 · Cyclist +0,06 · Pedestrian 0,00 m; 51/183 box có cờ nhưng rải đều 6 frame (trung vị từng frame −0,09 … +0,09 m) |
| lo4 | Release | `L-SIZE` đã sửa | 2/8 | 0 | quy trình | Car ×1,16: 3,54×1,49×1,27 → 4,11×1,72×1,48 m; box trong Bảng 4.3 từ 0% lên 53%; cờ E3 49 → 2 |
| lo5 | Release | `L-NONE` | 5/12 | 0 | model | Không lệch hệ thống: Car 0,143 · Cyclist 0,026 · Pedestrian 0,494 m (n=10) — Pedestrian dưới ngưỡng bằng chứng và đáy − REF chỉ lệch 0,13 m; 5 box bị cờ nằm ở 4 frame khác nhau |
| lo6 | Release | `L-Z` đã sửa | 2/10 | 2 | cảm biến | `dz −0,45`: Car 0,518 → 0,068 m, Cyclist 0,555 → 0,105 m (lô sạch 0,079 / 0,116); xác minh s04f47:p6 và s01f56:p3 |

Luật quyết định nhóm dùng: giữ nguyên luật trong README — lô đã sửa xong thì **Release**, kể cả còn lỗi lẻ; lỗi lẻ ghi vào phiếu (TK-1…TK-5) chứ không hạ quyết định. Gợi ý `Rework` mà `qc_sample.py summary` in ra cho lo1 (36%) và lo5 (42%) là ngưỡng thô "> 1/3 box lỗi", không dùng vì: (a) `batch_report_sau_sua.json` không còn cảnh báo lô nào; (b) tỉ lệ lỗi lẻ của hai lô này nằm cùng dải các lô đã được xác nhận sạch (lo2 22%, lo6 40%); (c) các box bị cờ là lỗi cao độ rời rạc của model, không lặp cùng chiều trên cả một class.

# Báo cáo cá nhân · Day 25 · Đỗ Trung Hiếu (03340) · P5

Nhóm CR7, lớp K5-L2. Vai P5 (thành viên thứ 5): nhắc giờ, đổi vòng, soát tên tệp, `TEAM.md`, slide `present.pdf`. Task CVAT giữ: lo6 (`D25-CR7-lo6`, task 30, 6 frame, 192 box) và bản đã sửa `D25-CR7-lo6-fixed` (task 31, 192 box từ `lo6_fixed.json`).

Cách làm: tôi không viết rule. Tôi dùng `batch_report*.json`, `fix_log.csv`, `audit_log.csv` của nhóm làm nguồn số liệu, và chỉ kết luận từ số đo trên điểm LiDAR, không đoán từ score của model. Có dùng AI để dựng slide, soạn bảng và đo lại từng box QC. Tôi kiểm lại bằng cách chạy `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua`: lệnh nhận đủ 10/10 dòng lo6 hợp lệ. Mọi số trên slide đều đối chiếu lại với tệp nguồn trong `ket-qua/`.

## Phần việc và đầu ra

| Đầu ra | Kết quả |
|---|---|
| `TEAM.md` | Điền MSSV, họ tên, mã vai cả nhóm. Phát hiện `labkit` chỉ nhận MSSV toàn chữ số (`[0-9]+` trong `labkit/git_gate.py`) nên MSSV dạng `2A2026xxxxx` bị báo "điền MSSV…" ở mốc `lock` và `submit`. Nhóm bỏ tiền tố `2A2026` (vd `03340`) để qua kiểm, và báo lại cho lead |
| Task CVAT lo6 | `D25-CR7-lo6` (task 30): 192 cuboid, khớp 128 Car + 59 Cyclist + 5 Pedestrian |
| Task CVAT lo6 đã sửa | `D25-CR7-lo6-fixed` (task 31) tạo từ `data/lo6/cvat.zip`, đẩy `ket-qua/lo6_fixed.json` (192 box) để QC trên đúng bản cuối |
| QC lo6 trong `qc.csv` | 10 box, `reviewer` P5: 5 OK, 2 E2 (1 nang, 1 chinh), 2 E3 (1 chinh, 1 nhe), 1 E6 nang. Không mã nào lặp quá 2/10 nên là lỗi lẻ |
| Soát tên tệp | Báo xóa `ket-qua/verdict_revised.json` trước `lock-d25` (labkit: "chỉ tạo sau lock-d25"); báo đổi tên báo cáo cá nhân theo MSSV mới (`03333_NguyenDinhPhu.md`) |
| Slide `present.pdf` | 5 slide đúng khuôn, chỉ bảng và biểu đồ (không ảnh camera, CVAT, BEV); nguồn soạn ở `local/` vì sau `lock-d25` chỉ `present.pdf` được đổi |

## Phiếu cá nhân (đã điền)

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc đối chiếu | Không phụ trách (T1 thuộc P4, P3); hỗ trợ mở đồng hồ lab | T1 dùng frame Day 24, không thuộc 6 lô nên không trừ ngân sách | Dùng `prelabel_report.md` của Long khi cần số công sửa |
| Lô của tôi ở vòng 1 (lo6) | `L-Z`: cả lô bay cao | Trung vị (đáy − mặt đất) Car 0,518 m (n=128), Cyclist 0,555 m (n=59); 5 lô sạch Car 0,079 m, Cyclist 0,116 m. Hai class lệch cùng chiều 0,44 m; đáy Car −1,23 m so với tham chiếu −1,74 | Xem nhóm chọn `dz` bao nhiêu; kiểm lại sau sửa |
| Lô của tôi ở vòng 2 (lo5) | `L-NONE`, không sửa cả lô | Script không cảnh báo; Pedestrian đáy − mặt đất +0,49 m nhưng chỉ n=10 và đáy chỉ lệch tham chiếu 0,13 m. Ngân sách khi tới vòng 2 còn 1/40 lượt | Lỗi lẻ của lo5 để QC bắt (QC của Long: 6/12 box ma khi xem camera) |
| Lô của tôi ở vòng 3 (lo4) | Phép co giãn Car × 1,16 giữ được | Car 3,54 × 1,49 × 1,27 → 4,11 × 1,72 × 1,48 m; Car trong Bảng 4.3: 0% → 53% (lo3 61%, lo5 69%); cờ E3 49 → 2 | E2 tăng nhẹ 52 → 55 do đổi chiều cao khi giữ đáy; không đủ để hoàn tác |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ E2 của lo6 s04f47:p12 (pp_id 3) | Script gắn E2 vì đáy chìm −0,40 m, nhưng trong box chỉ có 17 điểm thành một vệt mỏng 0,13 m, cao < 1 m: không có thân xe. Đây là box ma (E6), không phải box sai độ cao | Script đúng chỗ cần xem nhưng sai mã; box ít điểm có score thấp (0,12) nên xem trước |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo6 s02f34:p14 (pp_id 49) | Script không gắn cờ nào, đáy sát đất (−0,05 m). Nhưng điểm trong khung cao tới khoảng 2,4 m (53/244 điểm trên 1,4 m) trong khi box chỉ cao 1,40 m: E3 chinh | Xem view bên trong CVAT: xe cao (van) hay cây che phía trên |

**Một điều tôi đổi sau khi tự đối chiếu:** slide ban đầu tôi ghi lo6 sửa bằng `dz −0,40` (Car còn 0,13 m) theo dòng thứ hai của `fix_log.csv`. Đối chiếu lại với `lo6_fixed.json` thì bản cuối là `dz −0,45`: Car còn 0,068 m, Cyclist 0,105 m, lệch lô sạch chỉ −0,011 m. Tôi sửa slide theo tệp cuối, vì Coach chấm trên `final_file`, không chấm trên bản thử.

**Điều tôi vẫn phân vân:** QC của tôi dựa trên số đo LiDAR (đáy − mặt đất, khung điểm, chiều cao). Long QC lo5 bằng camera thấy 6/12 box ma, còn bằng số liệu chỉ thấy 5/12 box E2. Vậy 5 box lỗi của tôi ở lo6 nên được xem lại trên camera, nhất là pp_id 49 và pp_id 348.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh.**

Lỗi một box chỉ nằm ở vài box và mỗi box sai một kiểu khác nhau, nên phải sửa từng box. Lỗi cả lô là cùng một sai lệch lặp trên cả class, nên một phép biến đổi chung sửa được cả lô. Ví dụ `L-Z` ở lo6: trung vị (đáy box − mặt đất) Car 0,518 m (n=128) và Cyclist 0,555 m (n=59), trong khi 5 lô sạch là 0,079 m và 0,116 m. Hai class cùng lệch khoảng 0,44 m nên đó là lỗi cả lô. Ngược lại, trong QC lo6 box pp_id 348 lơ lửng 2,5 m nhưng chỉ một box như vậy: đó là lỗi lẻ (E2 nang), ghi phiếu lỗi. Người khác tái lập bằng `python src/batch_checks.py data` rồi đọc `median_z_car` trong `evidence` của lo6.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Giữ khi chỉ số chính về đúng mức các lô sạch mà không làm chỉ số khác xấu đi. lo6 sau `dz −0,45`: đáy − mặt đất Car 0,518 → 0,068 m, Cyclist 0,555 → 0,105 m (lô sạch 0,079 / 0,116 m), cờ E2 135 → 73, đáy Car −1,23 → −1,68 m (tham chiếu −1,74). Xác minh trên box không dùng để chọn tham số: hai box nhóm mở lại sau sửa đều OK, và QC 10 box ngẫu nhiên (seed CR7) trên task `D25-CR7-lo6-fixed` có 5 OK, không lỗi nào lặp quá 2/10. Nếu sau sửa E2 tăng hoặc đáy xuống dưới mặt đất ở nhiều box thì hoàn tác.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Chọn **Hold** cho lô đó, vì dưới 8 box là mẫu quá nhỏ để Release. Ghi `qc_shortfall` trong `ket-qua/diagnosis.json`, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause`; ghi số box thực tế và seed `CR7` trong `ket-qua/decision.md`. Lệnh rút mẫu lấy hết 7 box rồi bù từ lô khác cho đủ 60. Giữ Hold đến lúc nộp.

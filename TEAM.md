# TEAM · Day 25

- Mã nhóm: CR7
- Lớp: K5-L2

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603329 | Ngô Ngọc Trường | P1 | Lead, phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc, diagnosis.json, Git; máy chung; task lo1, lo2 |
| 2A202603303 | Trần Nguyễn Hữu Phúc | P2 | Phụ trách script: batch_checks.py, fix_lot.py, batch_report, script_note; task lo3 |
| 2A202603333 | Nguyễn Đình Phú | P3 | Phụ trách nhật ký: audit_log, fix_log, ngân sách, báo cáo lỗi model, phiếu lỗi; task lo4 |
| 2A202603312 | Vũ Văn Long | P4 | Phụ trách QC: T1 prelabel_report, qc.csv, decision.md; task lo5 |
| 2A202603340 | Đỗ Trung Hiếu | P5 | Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide; task lo6 |

## Chia vòng

**Nhóm 3 người**

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

**Nhóm 4 người**

| Vòng | P1 | P2 | P3 | P4 |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

**Nhóm 5 người**

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Trường |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Phúc |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Phú |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Long |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P5 · Hiếu |

Task CVAT gốc: lo1, lo2 ở máy P1 (máy chung); lo3 máy P2; lo4 máy P3; lo5 máy P4; lo6 máy P5. Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.

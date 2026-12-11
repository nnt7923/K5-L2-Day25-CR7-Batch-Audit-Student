# Gửi Phú (P3): chốt lo6 dz = -0,45

Không mở thêm box nào. Bản -0,45 đã có 2 box xác minh OK trong audit_log (s04f47:p6, s01f56:p3).

## Vì sao -0,45 (đo trên box trong 50 m, trung vị đáy box − mặt đất vòng ngoài)

| | Car | Cyclist |
|---|---:|---:|
| Lô sạch (lo1 sau sửa, lo2, lo3, lo4, lo5), trung vị | 0,079 | 0,116 |
| lo6 gốc | 0,518 | 0,555 |
| → độ lệch cần gỡ | 0,439 | 0,439 |
| lo6 dz -0,40 (đang nộp) | 0,118 (+0,039) | 0,155 (+0,039) |
| **lo6 dz -0,45** | **0,068 (−0,011)** | **0,105 (−0,011)** |
| lo6 dz -0,50 | 0,018 (−0,061) | 0,055 (−0,061) |

Hai class cùng cho độ lệch 0,439 m → phép sửa đúng là khoảng -0,44; -0,45 sai số 0,01 m (dung sai chấm ±0,1 m), -0,40 sai số 0,04 m.
Đáy tuyệt đối Car: lo6 -1,23 so với trung vị lô sạch -1,70 → 0,47 m, cũng ủng hộ -0,45 hơn -0,40.

## 1. Chạy

```powershell
git pull
python scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.45 --force
```

## 2. Thêm 1 dòng cuối ket-qua/fix_log.csv

```
lo6,cả lô,all,dz,-0.45,"thay -0,40 bằng -0,45 (quay lại bản thử 1): so với trung vị lô sạch (lo1 sau sửa, lo2-lo5) Car 0,079 / Cyclist 0,116 m, độ lệch lo6 gốc là 0,439 m ở cả hai class; -0,45 để lại sai số -0,011 m, -0,40 để lại +0,039 m",192,"dz -0,40: Car 0,118 m, Cyclist 0,155 m (đáy − mặt đất); trung vị đáy Car -1,63 m","dz -0,45: Car 0,068 m, Cyclist 0,105 m; trung vị đáy Car -1,68 m (lô sạch -1,70)",s04f47:p6; s01f56:p3 (OK trên bản -0,45)
```

## 3. Thêm 1 dòng cuối mục 5 của ket-qua/audit_plan.md

```
- thay đổi 15:45: lo6 đổi dz từ -0,40 về -0,45. Lý do: so với trung vị đáy − mặt đất của 5 lô sạch (Car 0,079, Cyclist 0,116 m), lo6 gốc lệch 0,439 m ở cả Car và Cyclist; -0,45 để lại sai số 0,011 m so với 0,039 m của -0,40. Không mở thêm box: hai box xác minh s04f47:p6, s01f56:p3 đã OK trên bản -0,45.
```

## 4. Push, rồi báo Phúc chạy lại batch_report_sau_sua.json

```powershell
git add ket-qua/lo6_fixed.json ket-qua/fix_log.csv ket-qua/audit_plan.md
git commit -m "lo6: dz -0.45"
git push
```

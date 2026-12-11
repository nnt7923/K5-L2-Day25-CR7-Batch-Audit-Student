# Số đo sơ bộ (P1 chạy lúc 14:30, chưa mở box nào, chưa tốn lượt)

Script: src/batch_checks.py (starter) + local/explore.py. Chỉ box trong 50 m.
So mỗi lô với các lô còn lại. ĐÂY CHƯA PHẢI KẾT LUẬN: cần rule chính thức (P2) + mở box xác nhận.

| Lô | Tín hiệu | Số đo | Mức |
|---|---|---|---|
| lo6 | L-Z mọi class | đáy − mặt đất: Car +0,52 m, Cyclist +0,55, Ped +0,87 (các lô khác 0,03–0,21) | mạnh |
| lo4 | L-SIZE Car | trung vị Car 3,54 × 1,49 × 1,27 so với ~4,02 × 1,73 × 1,50 ở lô khác (≈ 0,87 lần); 0% Car trong Bảng 4.3 | mạnh |
| lo1 | L-XY? | tâm điểm − tâm box: Cyclist (−0,17; +0,23), Ped (−0,20; +0,25), Car (−0,20; +0,07); lô khác ≈ 0; số điểm trong box Car 56 so với 84–94 | trung bình |
| lo3 | L-YAW Cyclist? | 41% Cyclist ngược > 135° so với Car gần nhất (n=17); lô khác 0–26% (lo6 37%) | trung bình, phải xem camera |
| lo2 | Car lệch x? | Car dx −0,46 nhưng Cyclist/Ped ≈ 0; có thể do tâm điểm chỉ thấy mặt gần cảm biến | yếu |
| lo5 | Ped cao? | Ped đáy − mặt đất +0,49 (n=10) | yếu, mẫu nhỏ |

Ghi chú cho P2 (Phúc):
- Starter batch_rule_base báo L-Z cho lo1, lo3, lo4, lo6 vì so với REF_BASE ±0,25 trên class ít box: lo1/lo3/lo4 nhiều khả năng là báo nhầm. Nên đổi sang đáy − ground_z và so với các lô khác.
- Độ lệch tâm Car bị lệch tự nhiên về phía cảm biến (chỉ thấy một mặt xe). Nên chiếu độ lệch lên hướng từ cảm biến tới box, hoặc tin Cyclist/Ped hơn.

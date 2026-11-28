---
date: 2026-11-28
source: EM, via the lead (staging = main bad254d, PR #215 live)
topic: Vòng quay may mắn — viền vòng quay bị mờ
---

# EM: viền vòng quay bị mờ (2026-11-28)

Nguyên văn:

"cái vòng quay cảm giác cái viền nó bị mờ chứ không full 1 cái vòng rõ ràng đàng hoàng đúng không bạn check lại tôi với"

Lead đã xem trên máy EM: Chrome zoom 80 % trên màn 1920 × 1080 scale 125 % (DPR 1), viewport 1920 × 912; vòng quay rộng 639 × 660 px; ảnh khung 466 × 481 và mặt 376² nên đang bị phóng 1,37 lần (trình chiếu ~2 lần).

Ba nguyên nhân lead tìm được:
1. Ảnh khung có **quầng sáng nướng sẵn** quanh viền vàng: lớp cam nửa trong suốt (alpha ~30–70 %), vệt sáng cong hai bên, nền lốm đốm. Trên nền sân khấu tối, nó đọc thành mép nhòe.
2. Mask `--texture-wheel-fade` (`radial-gradient(closest-side, black 93%, transparent)`) làm mờ 7 % ngoài cùng, gồm cả mép viền và đầu cánh sen hai bên và đầu kim.
3. Ảnh nhỏ bị phóng to.

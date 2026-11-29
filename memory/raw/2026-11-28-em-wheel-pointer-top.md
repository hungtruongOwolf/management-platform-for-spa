---
date: 2026-11-28
source: EM, via the lead (staging = main 7ac459b, PR #217 live)
topic: Vòng quay may mắn — chóp kim nhìn như bị xén
---

# EM: phần trên chóp kim bị mất (2026-11-28)

Nguyên văn (kèm ảnh chụp sân khấu, khoanh đỏ vùng ngay trên đầu kim):

"nó bị mất cái phần trên chóp như này bạn xem thử tôi có khoanh vùng đó"

Lead đã kiểm tra:
- Chóp tròn của kim còn nguyên trong ảnh (viền vàng liền).
- Hai bên chóp còn hai mẩu quầng cam: quầng sát chóp đặc (alpha 255) như chính chóp, nên lần cắt theo alpha (#217) giữ lại chúng. Mép cửa sổ góc cắt chúng thẳng, nhìn như đầu kim bị xén.
- Bản gốc trong `vien-phuc-wheel.zip` của EM cùng kích thước 466 × 481 / 376² nhưng nén nhẹ hơn nhiều (268 / 161 KB, alpha 256 mức) so với bản 64 / 33 KB đang dùng.

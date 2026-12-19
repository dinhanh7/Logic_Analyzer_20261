# Bo bảo vệ — xem ảnh là hàn được

Hàn theo `bo-bao-ve.png` / `bo-bao-ve.svg`. Bài này chỉ ghi nối tới đâu.

## Mỗi kênh (lặp 8 lần, CH0–CH7)

`J1 → 470Ω → 5,1kΩ → 5,1kΩ → node A → 330Ω → U1 (A1–A8)`

- 100pF: nối điểm sau 470Ω tới node A.
- 1N4148 dưới: node A → GND. 1N4148 trên: node A → VCLAMP.
- 1MΩ: ngõ vào U1 (sau 330Ω) → GND.

## IC U1 — SN74HC245N

| Chân | Nối tới |
|---|---|
| 1 DIR | 3V3 |
| 20 VCC | 3V3 |
| 10 GND, 19 OE | GND |
| 2–9 (A1–A8) | 8 kênh, qua 330Ω |
| 11–18 (B8–B1) | J2.8–J2.1 |

## Nguồn — VCLAMP

- J2.11 (5V) → D9 SS34 → R5 820Ω → VCLAMP.
- U2 TL431: 1(K) → VCLAMP, 2(A) → GND, 3(REF) → điểm giữa R6 820Ω (VCLAMP–REF) và R7 10kΩ (REF–GND).
- C2 22µF: + → VCLAMP, – → GND. C3 100nF: VCLAMP–GND. C4 100nF: 3V3–GND.

## Header

- J1: 1–8 = CH0–CH7 vào, 10 = GND, còn lại trống.
- J2: 1–8 = OUT0–OUT7, 9 = 3V3, 10 = GND, 11 = 5V, 12 trống.

Cực tính: vạch diode dưới hướng lên node A, diode trên hướng lên VCLAMP, SS34 vạch hướng R5.

# Carrier — chân nối tới đâu

Xem `carrier.png` / `carrier.svg` để đặt linh kiện. Hàn dây theo bảng dưới.

## J4 (header sang bo bảo vệ) → Pico

| J4 | Nối tới |
|---|---|
| 1–8 | GP0–GP7 (CH0–CH7) |
| 9 | F2.1 |
| 10 | GND |
| 11 | F1.1 |
| 12 | trống |

## Pico (U1)

| Chân Pico | Nối tới |
|---|---|
| GP0–GP7 (1,2,4,5,6,7,9,10) | J4.1–8 |
| GP8 (11) | SW1.1 |
| GP9 (12) | SW2.1 |
| GP10 (14) | TFT SCK (J2.3) |
| GP11 (15) | TFT MOSI (J2.4) |
| GP12 (16) | SW3.1 |
| GP13 (17) | TFT CS (J2.7) |
| GP14 (19) | TFT DC (J2.6) |
| GP15 (20) | TFT RST (J2.5) |
| GP16 (21) | TFT BL (J2.8) |
| GP22 (29) | SW4.1 |
| RUN (30) | SW5.1 |
| GP27 (32) | để trống |
| 3V3 (36) | rail 3V3 |
| VBUS (40) | F1.2 |
| GND/AGND (3,8,13,18,23,28,33,38) | GND |
| Còn lại | không dùng |

## TFT (J2/M1, 1–8)

GND · 3V3 · SCK · MOSI · RST · DC · CS · BL — nối như bảng Pico ở trên.

## Nút, nguồn, LED

- SW1–SW5: chân 1 → GP8/GP9/GP12/GP22/RUN; chân 3 → GND.
- J5: để trống, firmware không dùng GP27.
- F1: 1 → J4.11, 2 → VBUS. F2: 1 → J4.9, 2 → 3V3.
- 3V3: Pico.36, TFT.2, C9.+, C10.+, F2.2, R41.2.
- GND: Pico GND, TFT.1, J4.10, C9.–, C10.–, SW*.3, D17.K.
- C9, C10 (22µF): + → 3V3, – → GND.
- D17 LED: A → R41 (1kΩ) → 3V3; K → GND.

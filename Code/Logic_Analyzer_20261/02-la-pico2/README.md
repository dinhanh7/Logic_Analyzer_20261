# 02 — Logic Analyzer trên Pico 2

Nguồn firmware C cho RP2350 (Pico 2): 8 kênh, snapshot 25 MS/s, trigger, decode
UART/I2C/SPI/CAN trên máy, màn hình TFT ST7735 1.8" (xoay ngang 160×128) và
4 nút nhấn.

- `firmware/` — mã nguồn firmware + `logic_capture.pio`.
- `protocol/` — `lar2.h` (khung USB CDC dùng chung với host) và `trigger_match.h`.
- `prebuilt/rp2350_la.uf2` — bản build sẵn của `firmware/`.

## Nạp (chạy từ repo root)

Có sẵn UF2 — giữ BOOTSEL, cắm USB, chép `prebuilt/rp2350_la.uf2` vào ổ `RP2350`.
Hoặc nạp qua phần mềm đang chạy (không cần giữ BOOTSEL):

```bash
python3 tools/flash_pico.py 02-la-pico2/prebuilt/rp2350_la.uf2
```

## Build lại (từ repo root)

```bash
bash scripts/build.sh firmware      # -> build/firmware-pico2/rp2350_la.uf2
```

Cần `third_party/pico-sdk` (đã fetch) hoặc đặt `PICO_SDK_PATH`.

## Chân (theo bo carrier)

| Pico 2 | Nối tới | Chức năng |
|---|---|---|
| GP0–GP7 | J4.1–J4.8 (từ bo bảo vệ) | CH0–CH7 vào |
| GP8 | SW1 | nút UP |
| GP9 | SW2 | nút DOWN |
| GP10 | TFT SCK | SPI clock |
| GP11 | TFT MOSI | SPI data |
| GP12 | SW3 | nút OK |
| GP13 | TFT CS | chọn màn hình |
| GP14 | TFT DC | data/command |
| GP15 | TFT RST | reset màn hình |
| GP16 | TFT BL | đèn nền (mức cao = sáng) |
| GP22 | SW4 | nút BACK |
| RUN | SW5 | reset |
| 3V3 | rail 3V3 | nguồn |
| VBUS | F1.2 | nguồn USB qua cầu chì |
| GND | GND chung | đất |

SW1–SW5: chân 1 → GPIO/RUN, chân 3 → GND (kéo lên nội bộ).
GP26/GP27 để trống — firmware không dùng.

## Nút

Giữ ngắn = bước/kéo; giữ ≥ 600 ms = hành động dài (BACK giữ 800 ms về STANDBY,
OK giữ ≥ 600 ms bắt đầu capture). Cùng chức năng có thể gõ phím qua USB:
`u d o b` (ngắn) và `U D O B` (dài).

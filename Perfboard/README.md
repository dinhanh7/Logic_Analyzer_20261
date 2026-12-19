# Perfboard — Logic Analyzer RP2350

- `01-bo-bao-ve/` — bo bảo vệ 8 kênh: xem `bo-bao-ve.md` + ảnh `bo-bao-ve.png`
- `02-carrier/` — bo Pico + TFT + nút: xem `carrier.md` + ảnh `carrier.png`

Hàn carrier trước, cắm Pico/TFT test; sau hàn bo bảo vệ, nối bus J2↔J4, đưa tín hiệu ESP32 (`../Code/01-esp32-test-gen`) vào J1.1–J1.8 + GND J1.10, UART TX ở J1.1 phải hiện trong PulseView. Chỉ test ≤12V.

# Code — Logic Analyzer RP2350

Repo duy nhất: `Logic_Analyzer_20261/`

- `01-esp32-test-gen/` — nguồn ESP32 phát tín hiệu test + `prebuilt/*.bin`
- `02-la-pico2/` — firmware Pico 2 (`firmware/`, `protocol/`) + `prebuilt/rp2350_la.uf2`, bảng chân ở `README.md`
- `03-desktop-ubuntu/` — driver sigrok `rp2350-la` + patch, build/chạy bằng `scripts/`
- `scripts/`, `tools/`, `tests/` — build, nạp, chạy, test

Xem `Logic_Analyzer_20261/README.md`. Bo perfboard: `../Perfboard/` (chỉ test ≤ 12 V).

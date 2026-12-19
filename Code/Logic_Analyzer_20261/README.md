# RP2350 Logic Analyzer

| Folder | Nội dung |
|---|---|
| `01-esp32-test-gen/` | nguồn ESP32 phát tín hiệu test + `prebuilt/*.bin` |
| `02-la-pico2/` | firmware RP2350 (`firmware/`, `protocol/`) + `prebuilt/rp2350_la.uf2` |
| `03-desktop-ubuntu/` | driver sigrok `rp2350-la` + patch ổn định libsigrokdecode |

Nạp ESP32: xem `01-esp32-test-gen/README.md`.
Nạp Pico 2: `python3 tools/flash_pico.py 02-la-pico2/prebuilt/rp2350_la.uf2` (hoặc giữ BOOTSEL chép UF2).
Chân GPIO: xem `02-la-pico2/README.md`.

```bash
bash scripts/install-deps-ubuntu.sh   # một lần; rồi thêm user vào group dialout
bash scripts/build.sh firmware        # build firmware -> build/firmware-pico2/rp2350_la.uf2
bash scripts/build.sh host            # build PulseView + driver -> .local/
bash scripts/run-pulseview.sh         # mở PulseView với board /dev/ttyACM0
bash scripts/run-sigrok-cli.sh --list-supported
python3 tools/stream_capture.py -t 5 -r 1000000 -o stream.sr   # streaming 1 MHz
bash scripts/test.sh                  # chạy test
```

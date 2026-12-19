# 03 — App desktop Ubuntu (PulseView + driver rp2350-la)

Phần chạy trên máy tính: driver sigrok `rp2350-la` đọc LA qua USB CDC, kèm
PulseView và sigrok-cli để xem/giải mã 8 kênh.

- `driver/` — nguồn driver sigrok (overlay vào libsigrok khi build).
- `patches/` — 3 patch cho libsigrokdecode/PulseView.

Build và các script chạy nằm ở repo root (`scripts/`, `tools/`).

## Cài phụ thuộc (Ubuntu 22.04/24.04, một lần)

```bash
bash scripts/install-deps-ubuntu.sh
sudo usermod -aG dialout "$USER"    # đăng xuất/đăng nhập lại
```

## Build (từ repo root)

```bash
bash scripts/build.sh host          # lần đầu cần mạng để fetch source
```

Kết quả trong `.local/`: `pulseview`, `sigrok-cli`, driver `rp2350-la`.

## Chạy (từ repo root)

```bash
bash scripts/run-pulseview.sh                 # mặc định /dev/ttyACM0
bash scripts/run-pulseview.sh /dev/ttyACM1
bash scripts/run-sigrok-cli.sh --list-supported
bash scripts/run-sigrok-cli.sh -d rp2350-la:conn=/dev/ttyACM0 --config samplerate=1m
```

Trong PulseView: chọn device **RP2350 Logic Analyzer**, sample rate 1 MHz cho
streaming, 25 MHz cho snapshot; gán decoder UART/I2C/SPI/CAN theo chân trong
`02-la-pico2/README.md`.

## Lỗi thường gặp

- `Cannot access /dev/ttyACM0`: chưa thêm user vào group `dialout`, hoặc board
  chưa chạy firmware LAR2 (nạp UF2 ở `02-la-pico2`).
- Không thấy device: `bash scripts/doctor.sh` để xem cổng và quyền.

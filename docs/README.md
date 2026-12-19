# Logic Analyzer 8 kênh — RP2350 (Pico 2)

## Trạng thái chốt
- **Firmware**: 8 kênh GP0–GP7; snapshot tối đa 25 MS/s; streaming RLE qua USB CDC tối đa 1 MHz (không trigger/decode khi stream).
- **Trigger/decode snapshot**: UART, I2C, SPI, CAN; lưu/so sánh phiên; UI tiếng Anh trên TFT ST7735 1.8" (160×128).
- **Phím**: 4 nút GP8/GP9/GP12/GP22 (kéo lên nội bộ, nhấn xuống GND), RUN reset. Giữ OK ≥600 ms để bắt. Tương đương phím USB `u d o b` (ngắn) / `U D O B` (dài).
- **Màn hình**: SCK GP10, MOSI GP11, CS GP13, DC GP14, RST GP15, BL GP16. GP26/GP27 để trống (đã bỏ CAL/LED STATUS).
- **Phần cứng**: bo perfboard bảo vệ S2.4 + carrier A10.5; không dùng bản KiCad cũ. Chỉ test ≤12 V; chưa nghiệm thu xung 200 V/1 ms (MPN điện trở chịu xung còn TBD).
- **Nguồn test ESP32**: `../Code/Logic_Analyzer_20261/01-esp32-test-gen/README.md` (UART/I2C/SPI/CAN/xung vuông 3,3 V).
- **BOM hiện tại**: `../Perfboard/LINHKIENCHINH.csv`; hướng dẫn hàn: `../Perfboard/README.md`.

## Build / chạy (từ `Code/Logic_Analyzer_20261`)
```bash
bash scripts/install-deps-ubuntu.sh   # một lần; thêm user vào group dialout
bash scripts/build.sh firmware        # -> build/firmware-pico2/rp2350_la.uf2
bash scripts/build.sh host            # PulseView + driver -> .local/
bash scripts/run-pulseview.sh         # mở PulseView với board /dev/ttyACM0
python3 tools/stream_capture.py -t 5 -r 1000000 -o stream.sr
bash scripts/test.sh                  # chạy test
```

Chi tiết mã nguồn/chân: `../Code/Logic_Analyzer_20261/README.md`.

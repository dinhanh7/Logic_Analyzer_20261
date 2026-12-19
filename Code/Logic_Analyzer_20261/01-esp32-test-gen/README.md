# 01 — ESP32 test signal generator

Nguồn tín hiệu 3,3 V đã biết trước nội dung, dùng để kiểm tra LA (Pico 2):
UART, I2C, SPI, CAN và xung vuông. Mọi mức là 3,3 V nên cắm thẳng vào LA.

## Nạp

Có sẵn `prebuilt/` (cùng bản với source trong folder này):

```bash
python3 -m esptool --chip esp32 -p /dev/ttyUSB0 -b 460800 \
  --before default_reset --after hard_reset \
  write_flash --flash_mode dio --flash_freq 40m --flash_size 2MB \
  0x1000 prebuilt/bootloader.bin 0x8000 prebuilt/partition-table.bin \
  0x10000 prebuilt/la-signal-gen.bin
```

Hoặc build lại từ source (ESP-IDF 6.0.1):

```bash
source ~/.espressif/tools/activate_idf_v6.0.1.sh
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor               # thoát: Ctrl + ]
```

## Nối dây

Tín hiệu đi vào **J1.1–J1.8 của bo bảo vệ** (hoặc thẳng GP0–GP7 của Pico 2
nếu test không qua bảo vệ). GND ESP32 phải nối chung với GND LA.

| ESP32 GPIO | Vào kênh | Tín hiệu |
|---|---|---|
| 26 | CH0 / J1.1 | UART TX 115200 8N1, `LA1234\n` mỗi 100 ms |
| 18 | CH1 / J1.2 | I2C SCL 100 kHz |
| 19 | CH2 / J1.3 | I2C SDA 100 kHz |
| 21 | CH3 / J1.4 | SPI CS, frame 8 byte mỗi 100 ms |
| 22 | CH4 / J1.5 | SPI SCK 1 MHz, mode 0 |
| 23 | CH5 / J1.6 | SPI MOSI `DE AD BE EF 00 01 02 03` |
| 25 | CH6 / J1.7 | SPI MISO (nối jumper ESP32 23→25 nếu muốn loopback) |
| 32 | CH7 / J1.8 | CAN logic 250 kbps, ID 0x123, data `DE AD BE EF` |
| GND | J1.10 | đất chung, bắt buộc |

## Console (USB serial 115200)

`help`, `status`, `freq <hz>`, `set uart <baud>`, `set i2c <khz>`,
`set spi <khz>`, `set can <kbps>`, `burst on|off`.

`freq` đổi tần số xung vuông để quét 100 kHz–5 MHz. `stress` chỉ là chẩn đoán
thông lượng, không phải nguồn tín hiệu thứ hai.

## Nội dung từng bus để đối chiếu

- **UART**: `LA1234\n` lặp mỗi 100 ms.
- **I2C**: `START → 0x68+W → reg 0x01 → 0x5A → STOP`, có ACK.
- **SPI**: `DE AD BE EF 00 01 02 03`, SCK 1 MHz.
- **CAN**: ID `0x123`, DLC 4, `DE AD BE EF`, không cần transceiver.

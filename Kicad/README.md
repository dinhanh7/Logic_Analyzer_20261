# Logic Analyzer 8 kênh · Carrier A10.5 FRONT và bảo vệ S2.4

Hai bo dùng linh kiện **chân cắm xuyên lỗ**. Bộ thử CH0 trên breadboard dùng cùng các mã bán dẫn với PCB bảo vệ. Mỗi kit vẫn dùng một Pico 2 cấp qua USB, một bó XH11 giữa hai bo và một cổng Dupont ngoài cho CH0–CH7 cùng GND REF.

| Hồ sơ | Carrier A10.5 FRONT | Bảo vệ S2.4 |
|---|---|---|
| KiCad | [Project carrier](carrier/pico2_carrier.kicad_pro) | [Project bảo vệ](protection/input_protection_vclamp.kicad_pro) |
| BOM | [BOM carrier](carrier/BOM.csv) | [BOM tám kênh](protection/BOM.csv) |
| Ướm cơ khí | [Bản 1:1](carrier/review/ueom-1-1.pdf) · [Mặt sau](carrier/review/mat-sau-1-1.pdf) | [Bản 1:1](protection/review/ueom-1-1.pdf) · [Mặt hàn](protection/review/mat-sau-1-1.pdf) |
| PCB mẫu | [Gerber và khoan](carrier/A10.5-prototype-gerber-drill.zip) | [Gerber và khoan](protection/S2.4-prototype-gerber-drill.zip) |
| Kiểm CAD | [ERC](carrier/review/erc.txt) · [DRC](carrier/review/drc.txt) | [ERC](protection/erc.txt) · [DRC](protection/review/drc.txt) |

[Đối chiếu QUYTACVEMACH.pdf và cấu hình đặt xưởng](DAT_PCB.md) · [Review khe hở và phiếu nghiệm thu lắp đặt](REVIEW_LAP_DAT.md) · [Bố trí hộp và bảng cáp TFT](LAP_HOP.md) · [Xem giao diện TFT ngang](carrier/review/tft-landscape-preview.png)

## Mua thử đúng một kênh

Dùng **SN74LVC245AN DIP-20**, **TI TL431BILP TO-92**, hai **1N4148-TAP**, một **1N5817-E3/54** và các trở/tụ chân cắm theo bảng CH0. S2.4 lặp tầng vào tám lần và dùng chung một khối VCLAMP cùng một IC buffer. [Danh sách mua CH0](protection/DANH_SACH_LINH_KIEN_CH0.md) · [Cách cắm và phiếu đo](protection/BREADBOARD_CH0.md)

## Nguồn và bó dây

| Cổng | Chân 1–8 | Chân 9 | Chân 10 | Chân 11 |
|---|---|---|---|---|
| J4 carrier | CH0–CH7 | 3,3 V qua F2 | GND | VBUS qua F1 |
| J2 bảo vệ | OUT0–OUT7 | 3,3 V cho U1 | GND | VBUS cho rail kẹp |
| J1 bảo vệ | CH0–CH7 | Bỏ hở | GND REF | Bỏ hở |

- **PANEL** có chín dây. Tám tín hiệu vào ô 1–8, GND ngoài vào ô 10. Ô 9 và 11 để trống. Dùng socket Dupont cái 1×9 bước 2,54 mm có gá chống kéo. **POD OUT** là một bó XH11 đủ 11 dây 1:1. [Bảng dây từng chân](DAY_VCLAMP.csv) · [Dưỡng gá Dupont](carrier/review/GA_CONG_DUPONT.pdf)
- **DIRECT** nối PANEL → J4. **PROTECTED** nối PANEL → J1 và J2 → J4. Ngắt USB và DUT khi đổi chế độ. Cả hai chế độ dùng cùng cổng đo ngoài. GND đo nối chung với GND USB.
- F1/F2 dùng **Bourns MF-R010** chân cắm, giữ 100 mA danh định ở 23 °C. Nhánh kẹp lấy khoảng 2,4 mA ở VBUS 5 V danh định với giả thiết D9 sụt 0,3 V. Đo tổng dòng USB khi TFT bật sáng và cả hai bo hoạt động. F1/F2 bảo vệ nhánh cấp cho pod, còn TFT lấy 3,3 V trực tiếp từ Pico. [Pico 2](https://datasheets.raspberrypi.com/pico/pico-2-datasheet.pdf) · [MF-R010](https://bourns.com/docs/product-datasheets/mf-r.pdf)

## Lắp trong hộp

- Carrier **86 × 69 mm**, lưới bắt vít **78 × 61 mm**. Socket TFT quay ngang phía trên. Pico và đầu XH giữ vị trí theo PCB. TFT nằm ngang bên trái, cùng trục với Pico ở mặt sau. Bốn phím nằm bên phải, RESET góc vuông hướng cạnh dưới. F1/F2 ở mặt sau, cạnh cụm J4. Module ST7735 V1.1 trong ảnh người bán có thứ tự chân khác J2, cần bó chuyển theo bảng và xác nhận nguồn trên module thật. Chừa chiều cao cho tụ, LED và PTC chân cắm khi đậy nắp. [Bảng đấu TFT](LAP_HOP.md)
- Pod **98 × 98 mm**, lưới lỗ **90 × 90 mm**, bốn lỗ Ø3,20 mm. Gắn trên khay tháo rời bằng trụ nylon M3. Hộp NM00222 200 × 150 × 100 mm là kích thước phủ bì. In 1:1, đo lại lưới lỗ và ướm thân phích/hướng rút trong lòng hộp thật trước khi khoan. J2 pod dịch sang trái để dễ nắm phích và chừa thao tác quanh đế DIP-20.
- Hàn theo bản lắp. Kiểm vạch cathode của từng diode, cực dương tụ hóa, mặt phẳng TO-92 và vết khuyết socket DIP theo bản vẽ chân. Giãn chân TO-92 đúng footprint 2,54 mm trước khi lắp. [Datasheet TL431 TI](https://www.ti.com/lit/ds/symlink/tl431.pdf) · [SN74LVC245AN](https://www.ti.com/product/SN74LVC245A/part-details/SN74LVC245AN)

## Nghiệm thu

1. Thử CH0 trên breadboard ở logic **0–3,3 V**. Đo VCLAMP khoảng 2,7 V, mức OUT0 và xung CAL 1 kHz. [Phiếu đo CH0](protection/BREADBOARD_CH0.md)
2. Sau khi lắp PCB, kiểm đo nguội các rail và thông cáp. Cấp USB cho carrier, rồi thử TFT và pod. Đo VCLAMP và 3,3 V tại U1 khi cả tám kênh hoạt động. Kiểm tín hiệu cả DIRECT và PROTECTED, USB CDC, màn hình và năm nút. [Firmware Pico 2](carrier/rp2350_la-pico2.uf2)
3. Hai bo dùng hai lớp, clearance nền 0,25 mm, GND đổ hai mặt, thermal 0,30 mm, teardrop và vùng chừa quanh lỗ gá. Carrier dùng 0,80 mm cho tín hiệu và 1,20 mm cho các tuyến nguồn chính. Pod dùng 0,80 mm cho CH0–CH7, với cổ OUT3 dài khoảng 1 mm ở 0,60 mm. Bảng bề rộng lấy trực tiếp từ PCB. [Quy tắc gốc](../QUYTACVEMACH.pdf) · [Carrier](carrier/review/track-widths.csv) · [Bảo vệ](protection/review/track-widths.csv)
4. Gerber dành cho mẫu logic 0–3,3 V. Mép xung, băng thông, ổn định rail và độ vừa hộp cần đo trên mẫu. Mô hình tại 1 MHz cho mức thấp cuối pha xấu nhất khoảng 0,34 V, mức cao thấp nhất khoảng 2,92 V và có trường hợp chuyển mức vượt giới hạn 10 ns/V của U1. 25 MS/s là tốc độ lấy mẫu của firmware. [Mô hình RC sàng lọc](protection/review/logic-rc-screen.csv)

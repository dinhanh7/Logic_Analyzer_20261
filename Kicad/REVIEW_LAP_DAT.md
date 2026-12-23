# Nghiệm thu trước khi lắp · Carrier A10.5 và Protection S2.4

**Hồ sơ CAD đạt ngưỡng đặt xưởng hai lớp để làm mẫu. Chưa duyệt khoét hộp, lắp hàng loạt hoặc công bố băng thông.** Cần xác nhận thao tác lắp với linh kiện thật và đo một kênh bảo vệ trước. Hai PCB và ZIP gia công hiện hành đã được cập nhật cho hàn tay tại các vị trí dưới đây.

## Khe hở theo QUYTACVEMACH.pdf

Chạy KiCad 10.0.8 trên bản sao, đổ lại đồng, kiểm ERC, DRC và đối chiếu PCB với schematic. Ở luật phát hành, cả hai có **0 ERC, 0 DRC, 0 mối chưa nối và 0 lỗi đối chiếu schematic**. Kiểm thêm trên bản sao với các mục DRC đang bỏ qua bật thành cảnh báo vẫn cho 0 vi phạm. Hai ZIP khớp dữ liệu xuất lại, với khác biệt ở dấu thời gian tạo. BOM khớp số hiệu và tên footprint của 28 vị trí carrier và 79 vị trí protection, kể cả lỗ gá.

| Kiểm tra | Carrier | Protection |
|---|---:|---:|
| Khe đồng nhỏ nhất đo bằng DRC tăng ngưỡng | 0,3480 mm | 0,2767 mm |
| Số cặp dưới 0,30 mm | 0 | 52, gồm 16 track–track và 36 track–pad |
| Số cặp dưới 0,40 mm | 79 | 92 |
| Số cặp dưới 0,50 mm | 141 | 124 |
| Mép lỗ gá tới mép track gần nhất | 2,518 mm | 3,835 mm |
| Track tín hiệu và nguồn/GND chính | 0,80 và 1,20 mm | 0,80 và 1,20 mm, cổ OUT3 0,60 mm dài 0,99 mm |

Trang 3 yêu cầu từ lỗ bắt vít tới track ≥2 mm. Trang 5 dùng clearance **0,25 mm** cho bo hai lớp đặt xưởng, vùng GND dùng thermal gap 0,30 mm. Cột tự ủi/ăn mòn một lớp đặt mục tiêu 0,50 mm, tối thiểu 0,40 mm. Hai bo phù hợp cột đặt xưởng. Track tín hiệu vượt 0,30 mm của bảng, nguồn chính 1,20 mm theo yêu cầu dự án. Tỷ lệ 1,20/0,80 bằng 1,5 theo trang 4. Vòng hàn và lỗ PTH chọn riêng theo chân linh kiện. Giữ lỗ gá Ø3,2 mm tách NPTH, GND hai mặt và teardrop. [Quy tắc gốc](../QUYTACVEMACH.pdf)

Các ngưỡng 0,30 đến 0,50 mm dùng để sàng lọc. Carrier A10.5 qua DRC ở 0,30 mm. Khi thử 0,35 mm, có một cặp TFT_CS và pad GND chân 18 của U9 với khe 0,348 mm. CSV ghi tọa độ từng cặp và chiều dài chồng hình chiếu cho các đoạn song song. [Carrier dưới 0,40 mm](carrier/review/clearance-under-0.40-mm.csv) · [Protection dưới 0,30 mm](protection/review/clearance-under-0.30-mm.csv)

## Các chỉnh sửa để dễ hàn tay

| Vị trí | Chỉnh sửa trên PCB hiện hành |
|---|---|
| Carrier | Bố trí lại toàn bộ layout A10.5. Các pad GND của socket Pico nối vùng đồng kiểu nan hoa. Tín hiệu 0,80 mm, nguồn chính 1,20 mm, via phủ mask hai mặt. |
| Protection C104 | Dời tuyến GND 1,20 mm ở mặt B.Cu, tăng khe với cả hai pad C104 từ **0,282 lên 0,620 mm**. Đoạn qua tụ chạy thẳng, chỗ vát nằm ngoài cụm pad. |
| Cả hai bo | Kiểm minimum web **0,10 mm** và khoảng cách cửa hàn đến đồng khác net **0,09 mm** trên thiết kế. Via vẫn phủ soldermask hai mặt. Vòng hàn, lỗ khoan và lớp mask trong hai ZIP đã đối chiếu với bản trước. [Khả năng gia công JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) · [Tài liệu KiCad](https://docs.kicad.org/10.0/tr/pcbnew/pcbnew.html) |

Cần phân biệt pad trần và track đã có soldermask. Hai pad trần kề nhau dễ bắc cầu thiếc hơn. Track chạy sát pad vẫn cần khoảng dự phòng để chịu lệch lớp mask và thao tác hàn lại. Nơi còn chỗ, ưu tiên **0,40 mm trở lên từ pad đến track khác net trên mặt tiếp cận mỏ hàn**, cho track cùng net vào giữa pad theo một đoạn thẳng và đặt góc vát bên ngoài cụm pad. Xem cả hai mặt vì socket Pico và cổng J4 gắn sau carrier. Với J2/J4, DIP-20 và hàng Pico, giữ lỗ khoan khớp đúng chân để cắm dễ. Nếu cần thêm vòng đồng, ưu tiên pad oval kéo dài ra hướng trống. Hàn đế DIP trước và cắm IC sau khi kiểm nguội.

## Ưu tiên nới dây trước lần đặt tiếp theo

| Bo, lớp | Cặp tín hiệu hoặc nguồn | Khe hở × chiều dài chạy kề |
|---|---|---:|
| Carrier F.Cu, mép trái | OUT4–OUT5 | 0,3518 mm × 11,32 mm |
| Carrier F.Cu, từ Pico lên TFT | BTN_OK–TFT_MOSI | 0,3518 mm × 9,26 mm |
| Protection F.Cu, trước U1 | BUF_IN0–BUF_IN1 | 0,2775 mm × 26,46 mm |
| Protection F.Cu, trước U1 | BUF_IN1–BUF_IN2 | 0,2886 mm × 15,10 mm |
| Protection B.Cu, sau U1 | OUT4–OUT5 | 0,2767 mm × 7,73 mm |

1. Ở carrier mới, kiểm lại tại bo thật khả năng hàn và hàn lại ở socket Pico. Khe hẹp nhất nằm ở cặp TFT_CS–U9 GND. 12 via và các vùng GND đã qua DRC.
2. Trên protection, ưu tiên nới nhóm BUF_IN, chân diode dãy CLAMP2–4 và đầu DIP U1. Sát chân 11 U1, OUT6 còn cách pad OUT7 khoảng 0,277 mm. Ướm khoảng thao tác khi cắm và rút phích XH với đế DIP thật.
3. Soát tụ lọc khi đi lại đường nguồn. C4 100 nF trên protection có tâm pad 3,3 V cách tâm chân VCC U1 khoảng **10,2 mm theo đường thẳng**. Ưu tiên đưa C4 về phía chân 20, nối 3,3 V ngắn và cho pad GND xuống vùng GND liên tục. Đối chiếu vòng cấp nguồn và đường về GND sau khi đi dây.
4. Sau khi chỉnh, đổ lại đồng, chạy ERC/DRC/parity ở luật phát hành, kiểm các đoạn dài ở ngưỡng mục tiêu và xuất lại Gerber, khoan, báo cáo cùng bản in 1:1. In thử chữ ở hai mặt. Kiểm xem nhãn cổng vẫn đọc được khi đã cắm phích.

## Nghiệm thu lắp đặt và điện

| Thứ tự | Việc cần làm | Qua bước khi |
|---|---|---|
| 1. Màn hình | Ảnh module ST7735 V1.1 cho thấy đầu đực ở cạnh ngắn và dãy chân có VCC/GND ngược với thứ tự đầu carrier, cùng thứ tự SPI khác. Làm cáp đực → cái chuyển chân theo tên. Xác nhận module chạy với VCC 3,3 V và kiểm chân LED. | Dây thông đúng 8 chân, màn hiển thị đủ bốn góc và đúng hướng/màu, mặt nắp giữ được module. [Bảng cáp TFT](LAP_HOP.md) |
| 2. Hộp và nút | Ướm tỷ lệ 1:1 với NM00222 và đo trực tiếp vùng hữu dụng. Carrier gá mặt nắp, Pico phía sau, protection trên khay tháo rời. Lắp mẫu nút và chốt dẫn hướng. Ướm trụ, cáp USB, chân RESET góc vuông, dây cuộn và luồng rút J2 trước khi lấy dấu. | Nắp đóng tự nhiên, USB cắm hết hành trình, 4 phím và RESET ấn thuận tay, khay và phích rút được, nhãn cổng dễ đọc. [Bản in và bố trí hộp](LAP_HOP.md) |
| 3. Cáp và panel | XH ở trong hộp là **2,50 mm**, panel Dupont là **2,54 mm**. PANEL có các dây CH0–7 vào ô 1–8 và GND REF vào ô 10, bỏ crimp ở ô 9/11. POD OUT nối 11 chân 1:1. Đánh dấu CH0, GND REF trên vỏ và cố định thân socket vào gá chịu kéo. Bó PANEL và POD OUT dùng cùng dạng phích, cần nhãn rõ tại cả hai đầu và trên cổng. | Kiểm thông bảng dây, panel đủ chín chân và không có dây cấp 3V3/VBUS ra ngoài, cắm/rút dây ngoài không xê dịch socket. PANEL → J4 ở DIRECT. PANEL → J1, J2 → J4 ở PROTECTED. Đổi chế độ khi đã rút USB và DUT. [Bảng dây](DAY_VCLAMP.csv) · [JST XH](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf) |
| 4. CH0 trước | Dựng một kênh theo BOM và đo với logic 0–3,3 V. Xác nhận đúng mặt vỏ, pin và vạch cực trên TL431BILP, các diode và tụ. Kiểm VCLAMP xấp xỉ 2,7 V và dạng sóng khi có C2/C3. | OUT0 đổi mức đúng, CAL 1 kHz đi qua, VCLAMP ổn định khi đo bằng oscilloscope. [Phiếu CH0](protection/BREADBOARD_CH0.md) · [TI TL431](https://www.ti.com/lit/ds/symlink/tl431.pdf) |
| 5. Cấp USB | Dùng đồng hồ kiểm chập giữa GND, 3V3 và VBUS khi chưa cấp nguồn. Khởi động carrier trước. Sau đó nối protection qua một bó XH11. Đo dòng USB với TFT sáng, điện áp ở hai phía PTC và 3V3 tại U1. | Pico không tự reset, TFT/USB CDC hoạt động, các rail ổn định khi tải hoạt động. Xác nhận dòng từng nhánh qua F1/F2 với nhiệt độ trong hộp. Hai nhánh PTC giữ dòng danh định 100 mA ở 23 °C theo datasheet. [Pico 2](https://datasheets.raspberrypi.com/pico/pico-2-datasheet.pdf) · [MF-R010](https://bourns.com/docs/product-datasheets/mf-r.pdf) |
| 6. Tám kênh | Chạy lần lượt CAL vào CH0–CH7 ở cả hai chế độ. Sau đó kiểm nhiều kênh cùng lúc, cả chiều lên/xuống, trigger và kênh bên cạnh đang giữ mức cố định. Kiểm độ rộng xung ở dải tần cần dùng cùng độ dài cáp thực tế. | Kênh hiển thị đúng số, không có trigger ma, số biên và độ rộng xung phù hợp. Duyệt dải tần theo kết quả đo, bao gồm kiểm sườn ở U1. [Datasheet U1](https://www.ti.com/lit/ds/symlink/sn74lvc245a.pdf) |

Firmware Pico 2 khớp pinout nút, SPI, CAL và tám kênh. UF2 trong thư mục carrier khớp bản build Pico 2 theo SHA-256. Bộ test phần mềm chạy qua, gồm 11 ca tích hợp driver. Hộp, TFT, phím và bo lắp hoàn chỉnh chưa được thử trên bàn.

Chỉ dùng nguyên mẫu với tín hiệu đo **0–3,3 V**, GND đo chung với USB. Sàng lọc RC cho thấy trường hợp khoảng **25,4 ns/V ở 1 MHz** tại đầu vào buffer, vượt mức 10 ns/V của SN74LVC245A. Vì vậy, kể cả ở tần số này vẫn cần đo sườn và kiểm lỗi bắt mẫu. Tốc độ lấy mẫu 25 MS/s của firmware là một thông số riêng. [Mô hình RC](protection/review/logic-rc-screen.csv) · [Giới hạn đầu vào của TI](https://www.ti.com/lit/ds/symlink/sn74lvc245a.pdf)

## Kiểm tham khảo CH0 trước khi có mẫu

- Với 820 Ω / 10 kΩ ở cầu chia, VCLAMP tính được khoảng **2,70 V** theo VREF danh định. Giả thiết VBUS 5,0 V và tổng sụt nối tiếp 0,30 V cho dòng qua R5 khoảng **2,44 mA**, trong đó khoảng **2,19 mA** qua TL431 sau khi trừ cầu chia và khi chưa tính dòng từ các kênh. Ở kịch bản 4,75 V và sụt nối tiếp 0,45 V, dòng qua TL431 ước tính còn **1,70 mA**. Phương án lấy nguồn nhánh kẹp từ USB qua Pico hợp lý. Khi chạy đủ tải, kiểm VBUS, 3V3 và dòng USB thực. [Datasheet TL431](https://www.ti.com/lit/ds/symlink/tl431.pdf) · [Datasheet Pico 2](https://datasheets.raspberrypi.com/pico/pico-2-datasheet.pdf)
- Chạy lại mô hình với **CAL 1 kHz** và đo thời gian qua 0,8–2,0 V trực tiếp từ nghiệm số. Mức cuối pha ở điểm B xấp xỉ 0 V và 3,05 V, đủ biên logic theo ngưỡng của U1. Sườn xuống ước tính **6,6–7,6 ns/V ở 5,5 pF**, **11,8–13,3 ns/V ở 12 pF**, và **28,5–31,7 ns/V ở 25 pF** với nguồn 20–100 Ω. Đây là sàng lọc điện dung giả định. CAL 1 kHz kiểm được mức và chiều kênh, vẫn cần đo hai sườn và rà cạnh thừa ở đầu ra. Dùng đầu đo điện dung thấp tại B nếu có, vì chính đầu đo có thể làm kết quả chậm thêm. [Datasheet U1](https://www.ti.com/lit/ds/symlink/sn74lvc245a.pdf)
- C2 22 µF hiện chưa có mã linh kiện và ESR cụ thể. Chốt tụ thật rồi đo dao động/ripple VCLAMP lúc bật nguồn và lúc đổi tải trước khi duyệt protection. Mô hình RC giả định rail kẹp cố định. [Hướng dẫn ổn định TL431 của TI](https://www.ti.com/lit/an/slva482a/slva482a.pdf)

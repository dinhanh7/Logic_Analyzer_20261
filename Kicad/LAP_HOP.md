# Bố trí hệ thống A10.5 và S2.4

[Bản tổng thể mặt nắp và khay đáy](carrier/review/lap-hop-a10.5.pdf) · [Carrier 1:1](carrier/review/ueom-1-1.pdf) · [Pod 1:1](protection/review/ueom-1-1.pdf)

## Hướng màn và số lỗ khoét

Mặt nắp nhìn từ ngoài có **TFT nằm ngang bên trái**, bốn phím gom phía phải. Pico nằm sau carrier, cổng USB hướng ra cạnh dưới. Reset góc vuông dùng lỗ lõm bên vách dưới hoặc chốt dẫn hướng ngắn nếu có khoảng từ linh kiện đến thành hộp. Đèn PWR/STATUS có thể kiểm khi mở nắp. Bản mặc định dùng một cửa TFT và bốn lỗ phím trên nắp, một khe USB, một lỗ RESET và một khe Dupont trên vách.

Socket J2 quay ngang ở mép trên carrier. Pin 1 có pad vuông ở bên trái khi nhìn mặt linh kiện, các pin tiếp theo sang phải. Gá TFT trên mặt trong nắp, vùng sáng ngang. Ảnh mặt sau của module ST7735 1.8 inch V1.1 người dùng gửi cho thấy đầu đực nằm cạnh ngắn và có thứ tự khác J2. Dùng bó chuyển ngắn **đực 1×8 ở đầu J2, cái 1×8 ở đầu TFT**, bước 2,54 mm. Đấu theo chữ in trên module thật, kiểm thông từng dây khi chưa cấp nguồn. [Ảnh mặt sau và bản vẽ của module](https://shopee.vn/M%C3%A0n-h%C3%ACnh-TFT-LCD-1.8-inch-ST7735-SPI-i.301200659.46567359087)

| J2 carrier | Chân TFT theo ảnh sản phẩm |
|---|---|
| 1 GND | GND |
| 2 3V3 | VCC, sau khi xác nhận module chạy được khi cấp 3,3 V |
| 3 SCK | SCK |
| 4 MOSI | SDA |
| 5 RST | RESET |
| 6 DC | A0 |
| 7 CS | CS |
| 8 BL | LED |

Bản vẽ của người bán ghi PCB khoảng **58 × 34 mm** và vùng sáng khoảng **35,04 × 28,03 mm** khi đặt ngang. Đặt đầu cáp TFT về phía có chỗ bẻ dây và ướm cả phích đã cắm. Căn tâm PCB TFT tại X = 33 mm, trùng trục Pico. Vùng ướm TFT từ X = 4–62 mm và Y = 8–42 mm tính từ góc trên trái carrier. Thân phím trái cách biên TFT 3 mm theo phương ngang, hoặc 2 mm nếu dùng nắp phím Ø8 mm. Ướm đầu cáp TFT phía mặt trong nắp và kiểm chiều cao C10 trong vùng chồng lên PCB màn. Gá màn bằng các lỗ của module để dây khỏi chịu lực. Khi thử firmware 160 × 128, kiểm đủ bốn góc, chiều nhìn, màu và độ sáng ở cấu hình nguồn 3,3 V. Lấy dấu khoét theo kính và PCB thật. [Ảnh kích thước của người bán](https://down-vn.img.susercontent.com/file/vn-11134207-81ztc-msp5cql1k4cp1e)

## Đầu nối và PTC

- Khi kiểm trên bàn, có thể lấy CAL 1 kHz từ GP27 (pin vật lý 32) trên Pico với dây thử và GND tham chiếu. Vỏ hộp chỉ đưa CH0–CH7 và GND REF ra ổ Dupont ngoài.
- **F1** là PTC tự phục hồi trên nhánh USB 5 V đi pod, **F2** cùng loại trên nhánh 3,3 V đi pod. Cả hai cấp vào **chung J4 XH11**. Giá trị 100 mA là dòng giữ danh định ở 23 °C. Tính riêng từng nhánh để lỗi cáp 5 V hoặc lỗi cáp 3,3 V có đường hạn dòng tương ứng. USB dữ liệu, nguồn Pico và cấp màn vẫn đi theo đường riêng trên carrier. [Bourns MF-R010](https://bourns.com/docs/product-datasheets/mf-r.pdf)
- **J1 pod** nối cổng đo ngoài, **J2 pod** nối J4 carrier. Dịch đầu J2 về góc dưới trái của pod. Hai courtyard U1/J2 cách **2,01 mm** theo phương dọc và tâm đầu J2 dịch 19,5 mm sang trái. Phích cắm thẳng đứng. Chừa không gian phía trên để nắm thân phích. Đổi DIRECT/PROTECTED bằng đúng cáp hiện có sau khi ngắt USB và DUT. [Bảng dây](DAY_VCLAMP.csv)

## Chọn vỏ hộp

**Chọn NM00222 200 × 150 × 100 mm phủ bì cho mẫu đầu.** Carrier 86 × 69 mm gắn vào mặt trong nắp, pod 98 × 98 mm gắn khay đáy và dịch về phía cổng đo. Dùng trụ nylon, neo bó PANEL vào vách và POD OUT vào khay. Giữ một vòng dây mở nắp. Trang sản phẩm chưa có bản vẽ kích thước lòng hộp, vùng gân/trụ và mép ghép. Dùng **110 × 110 × 65 mm hữu dụng** làm mốc ướm ban đầu tại vùng xếp tầng, rồi kiểm chỗ uốn dây bên cạnh. [Hộp NM00222](https://linhkienchatluong.vn/hop-nhua-khong-tai/hop-nhua-200x150x100mm-chong-am_sp2410_ct17276.aspx)

| Vỏ | Đánh giá theo khoảng trống |
|---|---|
| 200 × 150 × 100 mm | Phủ bì chừa 52 mm theo cạnh 150 so với pod. Ưu tiên cho mẫu đầu, có chỗ bố trí khay và đổi cáp. |
| 165 × 125 × 75 mm | Ứng viên gọn hơn sau khi đo chiều cao cụm TFT có cáp, pod và gân nắp. |
| 140 × 105 × 45 mm | Phủ bì cạnh 105 chỉ còn tổng 7 mm so với pod 98 mm, trước khi trừ hai vách và gân. Chiều cao thấp hơn ngân sách xếp tầng mẫu đầu. |

Ngân sách ướm **65 mm** gồm khoảng 22 mm từ mặt trong nắp đến carrier cho cụm màn và phích đã cắm, 18 mm phía sau carrier cho Pico và dây, 20 mm từ đáy đến đỉnh cụm pod và 5 mm khe hở. Các giá trị này dùng dựng mẫu cơ khí. Đo lại theo hướng dây thực, kể cả phần dây nhô trên XH. XH đứng cao 9,8 mm khi ghép phích, chưa tính khoảng uốn dây. [JST XH](https://www.jst-mfg.com/product/pdf/eng/eXH.pdf)

Tâm bốn phím có bước **11 mm ngang × 13 mm dọc** trên carrier. Chọn chốt/nắp phím có dẫn hướng theo khoảng cách bo–nắp đã đo, vì nút 6×6 thấp nằm dưới mặt nắp. Theo footprint, đầu nhấn RESET lùi khoảng **0,35 mm** so với cạnh dưới carrier. Căn cạnh này sát vùng vách hợp lệ, dùng chốt ngắn nếu vách hoặc mép ghép làm nút nằm sâu. Giữ lỗ RESET lõm, tránh cấn mép ghép khi tháo nắp. Ướm cả thân phích micro-USB để phích cắm tới đáy. Có thể đặt một đoạn nối micro-USB gắn vách trong chính cửa USB nếu gân hộp cản phích. [Datasheet nút Omron](https://components.omron.com/us-en/datasheet_pdf/A070-E1.pdf)

Kiểm thực tế bằng bìa 1:1 và hai bo đặt song song theo từng tầng. Lắp thử một phím 6×6 mm với nắp phím hoặc chốt dẫn hướng đúng chiều cao để kiểm thao tác qua mặt nắp. Thử đóng nắp, cắm USB, nhấn RESET cạnh dưới, rút khay và chuyển mode qua hai phích. Dán nhãn hai đầu bó dây và ba cổng trong hộp, kiểm hướng rút J2 khi U1 đã cắm socket. Sau đó lấy dấu mép vùng sáng, tâm nút và cửa cắm theo linh kiện thật. [Phiếu nghiệm thu](REVIEW_LAP_DAT.md)

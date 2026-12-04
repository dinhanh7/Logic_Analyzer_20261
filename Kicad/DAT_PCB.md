# Đặt PCB mẫu A10.5 và S2.4

## Kích thước đã kiểm trên Gerber

| Bo | Bản trước | Bản hiện hành | Giảm diện tích | Lưới tâm vít mới |
|---|---:|---:|---:|---:|
| Carrier | 115 × 83 mm | **86 × 69 mm** | 37,8% | 78 × 61 mm |
| Bảo vệ | 117 × 120 mm | **98 × 98 mm** | 31,6% | 90 × 90 mm |
| Tổng diện tích một bộ | 23.585 mm² | **15.538 mm²** | **34,1%** | |

Carrier dồn TFT, phím và RESET vào trong, giữ bố trí Pico sau nắp. Pod xoay đế DIP-20 để xếp gọn tám kênh và vẫn chừa chân diode nằm ngang, dùng mỏ hàn từ mặt đáy. Hai outline chữ nhật đều dưới 100 × 100 mm. Giữ kích thước này để có lỗ gá riêng, khoảng cho các đầu XH đứng và linh kiện xuyên lỗ. Bộ dưỡng khay/nắp cần lấy dấu theo hai bản 1:1 mới. [Bản in carrier](carrier/review/ueom-1-1.pdf) · [Bản in bảo vệ](protection/review/ueom-1-1.pdf)

## Đối chiếu tài liệu

| Nội dung | PDF | Kết quả bố trí mới |
|---|---|---|
| Phân khối, pinout và cực tính | Trang 1–2 | Giữ sơ đồ điện và BOM chân cắm. Đối chiếu lại cả tám kênh, rail cấp qua cáp, chân NC, cực diode/tụ, và pinout LP của TI TL431. |
| Bố trí và lỗ gá | Trang 3 | Cả hai dùng bốn lỗ NPTH Ø3,2 mm. Mép lỗ tới mép track gần nhất đo được 2,52 mm trên carrier và 3,84 mm trên bo bảo vệ, đạt mục tiêu ≥2 mm. Các lỗ có vùng cấm đổ đồng. |
| Độ rộng, bo góc và gia cố | Trang 4 | Tín hiệu chủ yếu 0,80 mm, nguồn chính và GND rời 1,20 mm. Cổ OUT3 trên bo bảo vệ dùng 0,60 mm trong khoảng 1 mm. Đường đồng đi theo các đoạn ngang, dọc và vát 45° khi đổi hướng. Pad xuyên lỗ có teardrop tại các vị trí KiCad chèn được. |
| Clearance và thermal | Trang 5, cột đặt xưởng hai lớp | Clearance ≥0,25 mm, đồng cách mép PCB ≥0,50 mm. Đổ GND hai mặt, thermal gap 0,30 mm. Lỗ linh kiện theo chân và footprint thực. Via mạ Ø0,60/khoan 0,30 mm, riêng hai via carrier Ø0,80/khoan 0,40 mm. Lỗ gá NPTH tách riêng. |
| Kiểm cuối | Trang 5 | Hai ERC/DRC và parity sạch ở luật phát hành. Có Gerber và hai file khoan PTH/NPTH riêng. In theo Actual Size, đo lưới lỗ bằng thước và ướm TFT, chân IC, switch, phích và hộp thật trước khi gửi file. |

[QUYTACVEMACH.pdf](../QUYTACVEMACH.pdf) · [DRC carrier](carrier/review/drc.txt) · [DRC bảo vệ](protection/review/drc.txt)

## Cấu hình báo giá

Tải **hai ZIP riêng cho hai thiết kế**, chọn **5 PCB mỗi loại**, FR-4 hai lớp, dày 1,6 mm, đồng ngoài 1 oz, soldermask xanh, chữ trắng, **HASL không chì**, cắt biên chữ nhật. Đặt PCB trần để hàn tay. Để xưởng giữ lỗ PTH và NPTH theo Gerber, kiểm tra outline đúng 86 × 69 mm và 98 × 98 mm trên preview. Chọn giao chung nếu rẻ hơn sau khi cộng phí. [Gerber carrier](carrier/A10.5-prototype-gerber-drill.zip) · [Gerber bảo vệ](protection/S2.4-prototype-gerber-drill.zip)

- **JLCPCB** công bố giá mẫu từ **US$2 cho 5 PCB 2 lớp đến 100 × 100 mm** với cấu hình được áp dụng. Đây là mức khởi điểm, chưa gồm giao hàng, thuế và tuỳ chọn bề mặt. Chạy báo giá cả hai ZIP để so tổng về Việt Nam. [Giá mẫu JLCPCB](https://jlcpcb.com/ads/pcb-prototype)
- **Thiên Lam PCB** có nhóm giá cho PCB hai lớp dưới 10 × 10 cm. Dùng hai kích thước mới để hỏi giá cùng phí giao, VAT và HASL không chì. [Trang đặt PCB mẫu](https://thienlampcb.com/san-pham/dat-mach-in-tphcm-2-lop-kich-thuoc-nho-hon-1010cm/)
- Nếu tính **riêng phần tiền diện tích** theo mức công bố 1.850.000 ₫/m² của Đặt Mạch In PCB, 5 bo mỗi loại tương ứng khoảng **144.000 ₫** cả hai mẫu, so với khoảng **218.000 ₫** cho kích thước cũ. Khoản giảm theo diện tích khoảng **74.000 ₫**, chưa tính phí tối thiểu theo file, VAT, gia công thêm và vận chuyển. [Công cụ tham khảo giá diện tích](https://datmachinpcb.com/)

Chưa có báo giá giao tận nơi. Hai ZIP đủ thông tin CAD để đưa vào bước báo giá. Bo mẫu dùng để thử logic 0–3,3 V, cần ướm linh kiện thật và thử CH0 trước khi nhân bản. [Phiếu thử CH0](protection/BREADBOARD_CH0.md)

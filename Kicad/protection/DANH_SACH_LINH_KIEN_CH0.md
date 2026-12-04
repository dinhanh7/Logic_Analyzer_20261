# Danh sách mua linh kiện · Mạch bảo vệ CH0

Số lượng cho **một kênh CH0 và một khối VCLAMP**. Các mã và quy cách dưới đây đều cắm trực tiếp lên breadboard, dùng cho thử logic 0–3,3 V.

| Linh kiện | SL | Mua |
|---|---:|---|
| Buffer U1 | 1 | **Texas Instruments SN74LVC245AN**, PDIP-20, hai hàng cách 7,62 mm. [Mouser Việt Nam](https://www.mouser.vn/vi/ProductDetail/Texas-Instruments/SN74LVC245AN) · [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/SN74LVC245AN/377483) |
| Rail kẹp U2 | 1 | **Texas Instruments TL431BILP**, TO-92-3. [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/TL431BILP/1905975) |
| Diode kẹp CH0 | 2 | **1N4148-TAP** DO-35, hai diode rời giống PCB S2.4. [DigiKey](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N4148-TAP/3104296) |
| Diode cấp rail | 1 | **1N5817-E3/54** DO-41, Schottky chân cắm như PCB S2.4. [DigiKey](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N5817-E3-54/1023533) |
| Trở CH0 | 5 | **470 Ω ×1, 5,1 kΩ ×2, 330 Ω ×1, 1 MΩ ×1**, chân trục ¼ W, ưu tiên 1%. |
| Trở rail kẹp | 3 | **820 Ω ×2, 10 kΩ ×1**, chân trục ¼ W, 1%. S2.4 dùng 820 Ω ở cả R5 và R6. |
| Tụ bù CH0 | 1 | **100 pF C0G/NP0** chân cắm. Mã dùng cho mẫu logic **C317C101J2G5TA**. [DigiKey](https://www.digikey.com/en/products/detail/kemet/C317C101J2G5TA/817975) |
| Tụ nguồn | 3 | **22 µF 16 V ×1** loại tụ hóa có cực và **100 nF X7R ×2** (mã in 104), tất cả chân cắm. |
| Dụng cụ | 1 bộ | Breadboard 830 lỗ, jumper **đực–đực**, Pico 2 có chân cắm và cáp micro-USB. Nếu đặt Pico bên ngoài breadboard, dùng jumper **cái–đực** nối với header Pico. |

Giá tham khảo đã thấy là **US$1,83 cho U1** và **US$0,98 cho U2**, trước phí và thuế. Kiểm tồn và giá giao Việt Nam tại giỏ mua.

[Sơ đồ cắm và các bước đo](BREADBOARD_CH0.md) · [BOM dạng CSV](BOM_BREADBOARD_CH0.csv)

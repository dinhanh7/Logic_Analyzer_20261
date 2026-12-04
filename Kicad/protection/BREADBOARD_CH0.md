# Mua và cắm thử mạch bảo vệ CH0

Bộ này dựng **một kênh CH0 và một rail VCLAMP**. Tất cả linh kiện trong bảng đều có chân cắm trực tiếp lên breadboard. [Danh sách mua dạng CSV](BOM_BREADBOARD_CH0.csv) · [Sơ đồ S2.4 để đối chiếu](input_protection_vclamp.pdf)

[Danh sách linh kiện và link mua](DANH_SACH_LINH_KIEN_CH0.md)

Mẫu này dùng để kiểm mức logic, VCLAMP và xung chậm ở **0–3,3 V**. Dây breadboard ảnh hưởng dạng sóng. Đánh giá băng thông và mức chịu quá áp cần thực hiện trên mẫu PCB phù hợp.

## Sơ đồ cắm

```text
CH0 IN ── 470Ω ── X ── 5,1k ── M ── 5,1k ── A ── 330Ω ── B ── U1 pin 2
                  │                           │             │
                  └────────── 100pF ──────────┘             1MΩ
                                                            │
                                                           GND

GND ── anode D thấp   |>|   cathode/vạch ── A
A   ── anode D cao    |>|   cathode/vạch ── VCLAMP

VBUS 5V ── anode 1N5817  |>|  cathode/vạch ── 820Ω R5 ── VCLAMP
                                                       │
                         TL431 pin 1 (K) ──────────────┤
                                                       ├── 820Ω R6 ── REF ── 10k ── GND
                                                       ├── 22µF (+ ở VCLAMP) ── GND
                                                       └── 100nF ── GND
```

**U2 TL431BILP của TI (LP, TO-92)** dùng **pin 1 cathode K → VCLAMP**, **pin 2 anode → GND**, **pin 3 REF → giữa R6/R7**. Đối chiếu vị trí từng chân theo hình vỏ LP của đúng hãng khi đặt IC lên breadboard. PCB S2.4 dùng đúng phiên bản LP này. [Datasheet TI, bảng 5-1 và hình vỏ LP](https://www.ti.com/lit/ds/symlink/tl431.pdf)

**U1 SN74LVC245AN** cắm bắc qua khe giữa breadboard. Nhìn từ trên, đặt vết khuyết lên trên, pin 1 ở góc trái trên. [Datasheet TI](https://www.ti.com/lit/ds/symlink/sn74lvc245a.pdf)

| Chân | Nối vào |
|---|---|
| 1 DIR và 20 VCC | 3V3, chọn chiều A → B |
| 10 GND và 19 /OE | GND, bật ngõ ra |
| 2 A1 | B, sau 330 Ω |
| 18 B1 | OUT0, điểm đo ngõ ra |
| 3–9 A2–A8 | GND cho bảy đầu vào chưa dùng |
| 11–17 B8–B2 | Bỏ hở |
| C4 100 nF | Giữa pin 20 và GND, đặt sát U1 với dây GND ngắn |

## Thứ tự thử trên bàn

1. Rút USB trước khi cắm dây. Dùng **một Pico 2 cấp bằng USB**. Pico **pin vật lý 40 VBUS** cấp nhánh 1N5817/R5. **Pin vật lý 36 3V3(OUT)** cấp U1. **Pin vật lý 38 GND** nối GND breadboard và GND nguồn tín hiệu. Nếu thanh nguồn breadboard chia đôi, đo thông mạch rồi nối cầu từng rail. Đo nguội VBUS–GND, 3V3–GND và VBUS–3V3 trước khi cắm USB. [Pinout Pico 2](https://datasheets.raspberrypi.com/pico/pico-2-datasheet.pdf)
2. Cấp USB. Đo U1 nhận khoảng 3,3 V và VCLAMP khoảng 2,7 V. Nếu lệch rõ, ngắt USB để kiểm pinout TL431, vạch 1N5817, cực tụ hóa và GND. Nếu có oscilloscope, kiểm VCLAMP có dao động với C2/C3 đã lắp.
3. Lần lượt nối CH0 IN với GND rồi 3V3, rút USB trước khi đổi dây. Đo OUT0 tại U1 pin 18. Mức thấp gần 0 V và mức cao gần 3,3 V khi chỉ nối đồng hồ hoặc oscilloscope.
4. Nếu dùng firmware đi kèm, nối **GP27 (pin vật lý 32)** phát CAL 1 kHz vào CH0 IN. So IN và OUT0 bằng oscilloscope. Có thể nối OUT0 về **GP0 (pin vật lý 1)** để xem CH0 trên Pico. [Firmware Pico 2](../carrier/rp2350_la-pico2.uf2)

## Phiếu ghi kết quả CH0

| Phép đo | Kỳ vọng | Số đo thực tế |
|---|---|---|
| Pin 40 Pico so với GND | Khoảng 5 V từ USB | |
| U1 pin 20 so với GND | Khoảng 3,3 V | |
| Cực dương C2 so với GND | Khoảng 2,7 V. Nếu có scope, ghi dao động quan sát được. | |
| OUT0 khi IN nối GND | Gần 0 V | |
| OUT0 khi IN nối 3V3 | Gần 3,3 V | |
| OUT0 khi IN nhận CAL | Xung khoảng 1 kHz, OUT0 cùng chiều với IN | |

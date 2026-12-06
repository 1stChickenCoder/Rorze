# Projects

Mỗi project nằm trong thư mục riêng, có README (tiếng Anh), ảnh/GIF demo, và hướng dẫn chạy. Đây là phần quan trọng nhất của CV.

## Kit phần cứng (đặt mua ngày đầu tiên 07/12, khoảng 500–900 nghìn đồng tùy nơi mua)

| Món | Dùng cho |
|---|---|
| Arduino Uno hoặc Nano (bản clone được) | Firmware điều khiển |
| Driver động cơ bước A4988 hoặc TMC2208 + động cơ NEMA17 | Project 2 |
| Nguồn 12V 2A + tụ 100µF | Cấp nguồn động cơ |
| Công tắc hành trình (limit switch) x2 | Home + giới hạn |
| Module USB-TTL (CH340/CP2102) | Giao tiếp UART |
| Module RS485 MAX485 x2 | Modbus RTU (W11) |
| Module relay, LED, nút nhấn, biến trở, breadboard, dây | Thực hành I/O |
| (Tùy chọn) Logic analyzer 8 kênh giá rẻ | Xem tín hiệu UART |

Chưa có phần cứng thì dùng Wokwi (mô phỏng Arduino online) và socat (cặp cổng serial ảo trên Mac, xem `docs/setup-macos.md`).

---

## Project 1 · SerialTool (W08–W09)

**Mục đích:** chứng minh viết được app desktop .NET giao tiếp thiết bị qua cổng serial.

- Avalonia + MVVM (CommunityToolkit.Mvvm), .NET 8, chạy trên Mac (code XAML/MVVM gần như dùng lại được cho WPF)
- Chọn cổng COM, baud, parity, stop bit; kết nối/ngắt
- Gửi/nhận dạng text và hex; tùy chọn ký tự kết thúc (CR, LF, CRLF)
- Log có timestamp, phân biệt TX/RX, lưu ra file
- Macro lệnh, gửi lặp theo chu kỳ
- Tách lớp `ITransport` khỏi UI; unit test cho parser
- **Câu chuyện phỏng vấn:** xử lý dữ liệu đến không trọn khung (frame) ở `DataReceived`, cập nhật UI từ luồng nền

## Project 2 · Mini Robot Controller (W12–W13) ⭐

**Mục đích:** project chính chứng minh "lập trình điều khiển phần cứng". Mô phỏng cách robot công nghiệp nhận lệnh từ PC.

**Firmware (Arduino, C/C++):**
- Lệnh text kết thúc bằng CR: `HOME`, `MOV <pos>`, `MVR <delta>`, `SPD <v>`, `STOP`, `STAT?`, `POS?`, `RST`
- Phản hồi: `ACK` / `NAK <mã lỗi>` ngay lập tức; `END` khi chuyển động xong; `ALM <mã>` khi có lỗi
- State machine: `IDLE → HOMING → IDLE → MOVING → IDLE`, bất kỳ → `ALARM`, `RST` về `IDLE`
- Giới hạn mềm, công tắc hành trình, tăng/giảm tốc

**App PC (C# Avalonia):**
- Phân lớp: `UI → RobotService → RobotDriver → ITransport (SerialTransport | SimTransport)`
- `Task<Response> SendAsync(string cmd, TimeSpan timeout)`, chờ `END`, retry có giới hạn
- Xử lý: timeout, mất kết nối, tự kết nối lại, lệnh khi đang bận, alarm
- Recipe JSON: chạy chuỗi lệnh, tạm dừng/tiếp tục/hủy
- Log có mã lỗi; xUnit test dùng `SimTransport`
- **Câu chuyện phỏng vấn:** "project khó nhất", thiết kế giao thức, xử lý lỗi và race condition

## Project 3 · PLC + HMI qua Modbus TCP (W14)

**Mục đích:** cho thấy hiểu phía tự động hóa (PLC, HMI) và nối được phần mềm PC với PLC.

- OpenPLC Editor: băng tải phân loại 2 loại sản phẩm, viết bằng ladder + Structured Text, có timer/counter/sequence
- Chạy OpenPLC Runtime bằng Docker, Modbus TCP server ở cổng 502, ánh xạ %IX/%QX/%IW/%QW sang coil/register
- HMI Avalonia: đèn trạng thái, Start/Stop/Reset, bộ đếm, đồ thị đơn giản, ghi log
- Kèm 1 trang ghi chú tiếng Việt về biến tần và servo

## Project 4 · EFEM Simulator (W15–W17) ⭐

**Mục đích:** nói được ngôn ngữ của Rorze. Đây là demo mở laptop ra trong buổi phỏng vấn.

- Thiết bị: 2 Load Port (FOUP 25 slot), 1 Robot 2 tay (hoặc 1 tay), 1 Aligner
- Mỗi thiết bị là một state machine, lệnh bất đồng bộ, thời gian chạy giả lập
- Mapping wafer → wafer map hiển thị màu (có / trống / lỗi)
- Sequence: lấy wafer từ LP1 → Aligner → đặt vào LP2, có interlock
- Lõi C++ (thư viện động `.dylib` trên Mac, `.dll` trên Windows): tính profile vận tốc hình thang và thời gian di chuyển, gọi qua P/Invoke
- Alarm (mất chân không, lỗi mapping, timeout) + màn hình Recovery
- Tùy chọn: trục robot nối với phần cứng của Project 2
- Tài liệu: `DESIGN.md`, hướng dẫn vận hành (song ngữ), báo cáo kỹ thuật
- **Lưu ý:** đây là project tự học, mô phỏng khái niệm chung của ngành; không sao chép tài liệu hay giao thức nội bộ của hãng nào

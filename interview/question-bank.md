# Ngân hàng câu hỏi phỏng vấn

Cách dùng: viết câu trả lời của **chính bạn** ngay dưới mỗi câu (gạch đầu dòng `> `). Đánh `[x]` khi trả lời trôi chảy không nhìn. Từ W18 ôn mỗi ngày.

## C
- [ ] Khác nhau giữa `const int *p`, `int * const p`, `const int * const p`?
- [ ] `volatile` dùng khi nào? Cho ví dụ với thanh ghi phần cứng hoặc biến dùng trong ngắt.
- [ ] `static` có mấy nghĩa (biến cục bộ, biến toàn cục, hàm)?
- [ ] Viết hàm kiểm tra máy là little-endian hay big-endian.
- [ ] Viết hàm đếm số bit 1 của một `uint32_t`. Kiểm tra số có phải lũy thừa của 2.
- [ ] Set bit 3, clear bit 5, toggle bit 7 của một byte.
- [ ] Khác nhau giữa mảng và con trỏ? `sizeof` của mảng truyền vào hàm là bao nhiêu?
- [ ] `malloc` vs `calloc`? Memory leak là gì, phát hiện bằng cách nào?
- [ ] Struct padding là gì? `sizeof(struct {char a; int b; char c;})` thường bằng bao nhiêu và vì sao?
- [ ] Viết ring buffer. Làm sao phân biệt đầy và rỗng?
- [ ] Đảo ngược linked list.
- [ ] Macro vs inline function, nguy hiểm của macro.
- [ ] Stack vs heap.

## C++
- [ ] Class vs struct trong C++?
- [ ] RAII là gì? Cho ví dụ trong project của bạn.
- [ ] Vì sao destructor của lớp cơ sở nên là `virtual`?
- [ ] Virtual function hoạt động thế nào (vtable)?
- [ ] Rule of 3/5/0.
- [ ] Copy vs move. `std::move` thực sự làm gì?
- [ ] unique_ptr vs shared_ptr vs weak_ptr; vòng tham chiếu.
- [ ] Reference vs pointer.
- [ ] Overloading vs overriding.
- [ ] `vector` vs `list`; `map` vs `unordered_map`.
- [ ] Race condition, deadlock là gì; cách tránh.
- [ ] mutex vs atomic; condition_variable dùng khi nào.
- [ ] Làm sao gọi hàm C++ từ C#?

## C# / .NET
- [ ] Value type vs reference type; struct vs class.
- [ ] `async/await` hoạt động thế nào? Vì sao không dùng `.Result` trên luồng UI?
- [ ] Task vs Thread.
- [ ] Delegate vs event.
- [ ] `IDisposable`, `using`, GC.
- [ ] Interface vs abstract class.
- [ ] Cập nhật UI (WPF/WinForms/Avalonia) từ luồng nền thế nào?
- [ ] Avalonia khác WPF ở đâu? Chuyển sang WPF cần đổi gì?
- [ ] MVVM là gì, lợi ích?
- [ ] Đọc dữ liệu từ `SerialPort` thế nào để không bị mất/cắt frame?
- [ ] Làm sao test code giao tiếp phần cứng khi không có phần cứng?

## OOP / thiết kế
- [ ] 4 tính chất OOP, cho ví dụ từ project.
- [ ] SOLID.
- [ ] State pattern và state machine; vì sao phần mềm thiết bị hay dùng?
- [ ] Observer, Command, Singleton (và nhược điểm của Singleton).

## Giao tiếp thiết bị
- [ ] RS232 vs RS485? Vì sao RS485 dùng trong công nghiệp?
- [ ] Baud rate 9600 8N1 nghĩa là gì?
- [ ] Checksum vs CRC.
- [ ] Modbus RTU vs Modbus TCP. Holding register vs coil. FC03 và FC16 làm gì?
- [ ] Thiết bị không phản hồi: phần mềm nên xử lý thế nào (timeout, retry, alarm)?
- [ ] TCP vs UDP.
- [ ] SECS/GEM là gì, dùng để làm gì trong nhà máy bán dẫn?

## Điện / tự động hóa (có thể bị hỏi kể cả vị trí phần mềm)
- [ ] Contactor vs rơ le? Rơ le nhiệt bảo vệ gì?
- [ ] Vẽ mạch khởi động động cơ tự giữ.
- [ ] Động cơ bước vs servo.
- [ ] Biến tần dùng để làm gì?
- [ ] PLC chu kỳ quét là gì?
- [ ] Cảm biến NPN vs PNP.
- [ ] Interlock là gì? Cho ví dụ ở robot vận chuyển wafer.

## Về Rorze và ngành
- [ ] Bạn biết gì về Rorze?
- [ ] EFEM gồm những gì? Luồng của một wafer?
- [ ] Vì sao thiết bị vận chuyển wafer phải sạch và chính xác?

## Hành vi (xem `behavioral-star.md`)
- [ ] Giới thiệu bản thân (VN, EN, JP).
- [ ] Vì sao bỏ web React để chuyển sang phần mềm điều khiển thiết bị?
- [ ] Project khó nhất bạn từng làm?
- [ ] Bạn tự học thế nào? (Chỉ vào repo này.)
- [ ] Làm việc dưới áp lực cao?
- [ ] Mục tiêu 3–5 năm?
- [ ] Mức lương mong muốn? (Tìm hiểu mặt bằng trước, nói khoảng.)
- [ ] Bạn có câu hỏi gì cho chúng tôi?

# Checklist kỹ năng: Phần mềm (vị trí chính)

Đánh dấu `[x]` khi **tự giải thích được cho người khác và viết được code không tra cứu**. Biết lơ mơ thì để trống và ghi `(~)`.

## C
- [ ] Kiểu dữ liệu, `stdint.h`, signed/unsigned, tràn số, ép kiểu
- [ ] Thao tác bit: set/clear/toggle/test, mask, shift, đếm bit
- [ ] Endianness, chuyển đổi byte order
- [ ] Con trỏ, pointer arithmetic, con trỏ và mảng, con trỏ tới con trỏ
- [ ] `malloc/free`, rò rỉ bộ nhớ, dangling pointer, dùng AddressSanitizer / `leaks`
- [ ] struct, union, enum, padding, `#pragma pack`
- [ ] Con trỏ hàm, callback, bảng lệnh
- [ ] `static`, `const`, `volatile`, `extern`: ý nghĩa và khi nào dùng
- [ ] Preprocess/compile/link, header guard, Makefile/CMake cơ bản
- [ ] Linked list, stack, queue, ring buffer
- [ ] Sắp xếp, tìm kiếm nhị phân, Big-O
- [ ] State machine (switch-case và bảng chuyển trạng thái)

## C++
- [ ] class, ctor/dtor, initializer list, RAII
- [ ] Rule of 3/5/0, copy vs move
- [ ] Kế thừa, `virtual`, pure virtual, vtable, virtual destructor
- [ ] Operator overloading, template cơ bản
- [ ] STL: vector, map, unordered_map, queue; iterator; `<algorithm>`
- [ ] Lambda, capture
- [ ] unique_ptr, shared_ptr, weak_ptr
- [ ] Exception vs error code, `noexcept`
- [ ] std::thread, mutex, condition_variable, atomic; deadlock, race condition
- [ ] Export thư viện động (`.dylib`/`.dll`) với `extern "C"`

## C# / .NET
- [ ] Value type vs reference type, struct vs class, boxing
- [ ] Property, interface, abstract, generic
- [ ] Collections, LINQ
- [ ] Delegate, event, Action/Func
- [ ] Task, async/await, CancellationToken, timeout
- [ ] `IDisposable`, `using`, GC cơ bản
- [ ] Exception handling, logging (Serilog/NLog)
- [ ] Avalonia: XAML, binding, MVVM, ICommand, Dispatcher
- [ ] WPF/WinForms: biết mặt, chỉ ra được khác biệt với Avalonia (máy ảo Windows, tùy chọn)
- [ ] `SerialPort`: cấu hình, DataReceived, ghép frame
- [ ] TCP: `TcpClient`/`TcpListener`/`Socket`
- [ ] P/Invoke, marshaling struct/string/callback
- [ ] Unit test xUnit, mock/fake
- [ ] Dependency injection cơ bản

## Giao tiếp thiết bị
- [ ] UART/TTL vs RS232 vs RS485
- [ ] Thiết kế giao thức: framing, checksum/CRC, ACK/NAK, timeout, retry
- [ ] Modbus RTU: function code, CRC16, exception
- [ ] Modbus TCP: MBAP header
- [ ] TCP/IP: socket, client/server, xử lý mất kết nối
- [ ] SECS/GEM: biết SECS-II, HSMS, GEM state model ở mức khái niệm
- [ ] E84: biết mục đích và các tín hiệu chính

## Kỹ năng chung
- [ ] CMake: build project C/C++ nhiều file và thư viện
- [ ] Git: branch, merge, rebase cơ bản, pull request
- [ ] Debug bằng VS Code/Rider (hoặc Visual Studio): breakpoint, watch, call stack, debug đa luồng
- [ ] OOP/SOLID, design pattern: State, Observer, Command, Singleton, Factory
- [ ] Đọc bản vẽ CAD cơ bản (lợi thế theo JD)
- [ ] Viết tài liệu kỹ thuật, README

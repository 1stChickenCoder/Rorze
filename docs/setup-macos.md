# Cài đặt trên macOS

Lộ trình gốc viết cho Windows. File này ghi lại cách làm tương đương trên Mac. Hướng dẫn giả định **Mac chip Apple (M1–M4)**; Mac Intel cũng làm được y hệt, chỉ khác phần máy ảo.

## Tóm tắt: cái gì đổi

| Lộ trình gốc (Windows) | Trên Mac | Ghi chú |
|---|---|---|
| Visual Studio 2022 | **VS Code** + C# Dev Kit, hoặc **JetBrains Rider** / **CLion** | Rider và CLion miễn phí cho mục đích phi thương mại (tự học) |
| MSVC (`cl`) | **clang** (Xcode Command Line Tools) + **CMake** | Mọi bài C/C++ dùng clang |
| WPF / WinForms | **Avalonia UI** | XAML + MVVM gần như giống hệt WPF, chạy được trên Mac. Biết Avalonia thì chuyển sang WPF mất 1–2 ngày |
| Cổng `COM3` | `/dev/cu.usbserial-*` hoặc `/dev/cu.usbmodem*` | `System.IO.Ports.SerialPort` của .NET chạy được trên macOS |
| com0com (cổng COM ảo) | **socat** | `socat -d -d pty,raw,echo=0 pty,raw,echo=0` tạo 2 cổng nối với nhau |
| Valgrind | **AddressSanitizer** + lệnh `leaks` | Valgrind không hỗ trợ Mac Apple Silicon |
| Modbus Poll / diagslave | **pymodbus** (Python) | Viết slave/master giả lập vài dòng |
| CODESYS | **OpenPLC Editor** + **OpenPLC Runtime** (Docker) | Ladder, ST theo chuẩn IEC 61131-3; runtime có sẵn Modbus TCP server |
| ScreenToGif | **Kap** | Quay màn hình ra GIF |
| `.dll` C++ + P/Invoke | `.dylib` + P/Invoke | Cùng code C#, .NET tự tìm `libten.dylib` |
| AutoCAD | **AutoCAD for Mac** | Có bản Education miễn phí nếu đủ điều kiện, hoặc trial |

## Có cần máy ảo Windows không?

**Không bắt buộc.** Toàn bộ lộ trình làm được trên Mac. Nhưng nên có nếu máy bạn có **từ 16 GB RAM**, vì Rorze là nhà máy dùng Windows và JD ghi .NET, nên biết mặt Visual Studio, WinForms, WPF sẽ tự tin hơn khi phỏng vấn.

- **Parallels Desktop** (trả phí, có dùng thử): cách dễ nhất, Microsoft cho phép chính thức chạy Windows 11 ARM trên Mac chip Apple.
- **UTM** (miễn phí): chậm và khó cài hơn một chút.
- Trong Windows 11 ARM: Visual Studio 2022 và WPF chạy được (.NET hỗ trợ WPF trên ARM64). CODESYS cài được và có người dùng ổn, nhưng hãng **không hỗ trợ chính thức** cấu hình này.

Dùng máy ảo cho: tuần 8 (làm quen WinForms/WPF), và nếu muốn thử CODESYS. Còn lại làm trên Mac.

## Cài đặt từng bước (tuần 0)

```bash
# 1. Công cụ dòng lệnh của Apple: clang, make, git
xcode-select --install

# 2. Homebrew (nếu chưa có): xem https://brew.sh

# 3. Công cụ chính
brew install cmake python git socat
brew install --cask dotnet-sdk visual-studio-code

# 4. Kiểm tra
clang --version
cmake --version
dotnet --version     # 8.x trở lên
python3 --version
```

Trong VS Code, cài extension: **C/C++** (Microsoft), **CMake Tools**, **C# Dev Kit**.
Muốn IDE đầy đủ hơn: `brew install --cask rider clion` (chọn giấy phép Non-commercial khi mở lần đầu).

Các công cụ cài khi tới tuần cần dùng:

```bash
# Tuần 4: Arduino
brew install --cask arduino-ide

# Tuần 7: PLC
brew install --cask openplc-editor

# Tuần 8: Avalonia
dotnet new install Avalonia.Templates

# Tuần 9: quay GIF
brew install --cask kap

# Tuần 11: Modbus giả lập
python3 -m pip install pymodbus

# Tuần 14: OpenPLC Runtime chạy trong Docker (cần Docker Desktop hoặc OrbStack)
brew install --cask orbstack
```

## Arduino và cổng serial trên Mac

- Cắm Arduino rồi chạy `ls /dev/cu.*` để thấy tên cổng.
- Arduino clone dùng chip **CH340**: macOS bản mới thường nhận sẵn. Nếu không thấy cổng thì cài driver CH34x từ trang của hãng WCH.
- Dùng tên `cu.*` chứ không dùng `tty.*` khi mở cổng từ chương trình.
- Test không cần phần cứng:
  ```bash
  socat -d -d pty,raw,echo=0 pty,raw,echo=0
  # in ra 2 tên kiểu /dev/ttys004 và /dev/ttys005: app mở một cổng, terminal mở cổng còn lại
  ```

## Lệnh C/C++ tương đương

| Windows (MSVC) | Mac (clang) |
|---|---|
| `cl /P main.c` | `clang -E main.c -o main.i` |
| `cl /c main.c mathx.c` | `clang -c main.c mathx.c` |
| `link main.obj mathx.obj` | `clang main.o mathx.o -o main` |
| `main.exe` | `./main` |
| `/fsanitize=address` | `clang -fsanitize=address -g main.c -o main` |

Chú ý: trên Mac 64-bit `sizeof(long)` = **8**, trên Windows = 4. Đó là lý do nên dùng `stdint.h`.

## Lúc đi phỏng vấn

Mang Mac theo để demo là được, vì app Avalonia chạy trực tiếp trên Mac. Trong CV ghi: "C#/.NET desktop (Avalonia, XAML/MVVM theo kiểu WPF)". Nếu đã làm tuần 8 trên máy ảo thì ghi thêm WPF/WinForms.

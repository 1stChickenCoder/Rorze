# Lộ trình 5 tháng: 03/12/2026 → 02/05/2027

**Đích:** đủ năng lực phỏng vấn vị trí **Lập trình viên / Kỹ sư thiết kế phần mềm (C/C++/.NET, điều khiển thiết bị)** tại Rorze Robotech Hải Phòng vào tháng 4/2027, đồng thời có nền tảng tự động hóa để làm phương án dự phòng (vị trí Nhân viên tự động hóa).

Lý do chọn vị trí phần mềm làm chính: xem `docs/rorze-research.md` mục 2.

## Nguyên tắc

1. **Từ thấp lên cao:** C → C++ → C#/.NET → giao tiếp thiết bị → hệ thống hoàn chỉnh. Song song: điện cơ bản → thiết bị điện → PLC → servo/biến tần.
2. **Học bằng project có phần cứng thật.** Nhà tuyển dụng ghi "ưu tiên kinh nghiệm lập trình điều khiển phần cứng". Bạn chưa có kinh nghiệm đi làm mảng này, nên portfolio phải chứng minh thay.
3. **Mọi thứ đều để lại dấu vết trên GitHub:** log mỗi ngày, code mỗi tuần, review mỗi Chủ nhật.
4. **Máy học là Mac:** mọi công cụ đã đổi sang bản chạy trên Mac, xem [`docs/setup-macos.md`](docs/setup-macos.md).
5. **Thời lượng giả định:** bạn vẫn đi làm React. T2–T6 khoảng 2–2,5h/ngày, T7–CN 5–6h/ngày, tổng ~20h/tuần, ~400h cả lộ trình. Nếu có ít thời gian hơn, cắt phần tự động hóa trước, giữ phần phần mềm.

## 6 giai đoạn

| Giai đoạn | Tuần | Thời gian | Nội dung chính | Sản phẩm |
|---|---|---|---|---|
| 0 · Chuẩn bị | W00 | 03–06/12 | Công cụ, tự chấm đầu vào, mua kit | Repo, checklist lần 1 |
| 1 · Nền tảng | W01–W04 | 07/12–03/01 | C (bit, con trỏ, struct, state machine), điện cơ bản, thiết bị đóng cắt, động cơ, bản vẽ điện, AutoCAD 2D, Arduino UART | Bộ tách lệnh C, ring buffer, mô phỏng băng tải |
| 2 · C++ & .NET | W05–W10 | 04/01–14/02 | C++ OOP/RAII/STL/đa luồng, C# OOP/async/event, Avalonia (XAML/MVVM kiểu WPF), SerialPort, PLC lý thuyết + ladder đầu tiên. Tết ở W09–W10 | **Project 1: SerialTool** |
| 3 · Điều khiển thiết bị | W11–W15 | 15/02–21/03 | RS232/485, thiết kế giao thức, Modbus RTU/TCP, động cơ bước, PLC OpenPLC, HMI, biến tần/servo, ngành bán dẫn, SECS/GEM, C++ ↔ C# | **Project 2: Mini Robot Controller**, **Project 3: PLC + HMI**, **nộp CV (W14)** |
| 4 · Capstone | W16–W17 | 22/03–04/04 | EFEM Simulator (C# + lõi C++), tài liệu vận hành, báo cáo kỹ thuật, CV v2 | **Project 4: EFEM Simulator** |
| 5 · Phỏng vấn | W18–W21 | 05/04–02/05 | Ôn kỹ thuật, điện/PLC, test logic, tiếng Anh/Nhật, 3 buổi mock | Sẵn sàng phỏng vấn |

Chi tiết từng ngày: [`weeks/_index.md`](weeks/_index.md).

## Ngoại ngữ (chạy song song mỗi ngày)

| Thời gian | Tiếng Anh (20'/ngày) | Tiếng Nhật (15'/ngày, từ W05) |
|---|---|---|
| W00–W08 | Từ vựng TOEIC 600 từ (Anki), Listening Part 1–2, Reading Part 5. Đích: TOEIC thử ≥ 500 | W05–W08: thuộc hiragana, katakana |
| W09–W15 | Đọc tài liệu kỹ thuật tiếng Anh (datasheet, Microsoft Learn), viết README bằng tiếng Anh | Chào hỏi, số đếm, câu cơ bản (Minna no Nihongo bài 1–5) |
| W16–W21 | Nói: tự giới thiệu, giải thích project, trả lời câu hỏi phỏng vấn, ghi âm | 自己紹介 (tự giới thiệu), từ công sở: 報連相, 5S, 改善, よろしくお願いします |

Mục tiêu thực tế cho tiếng Nhật: không cần chứng chỉ, chỉ cần tự giới thiệu được và cho thấy thiện chí học. Công ty có đào tạo tiếng Nhật sau khi vào.

## Portfolio cuối lộ trình

1. **SerialTool** (W08–W09): terminal serial Avalonia, hex view, macro, log, test.
2. **Mini Robot Controller** (W12–W13): firmware Arduino + động cơ bước nhận lệnh text như robot công nghiệp; app Avalonia phân lớp, xử lý lỗi, chế độ mô phỏng, recipe.
3. **PLC + HMI** (W14): chương trình OpenPLC (ladder + ST) + HMI C# qua Modbus TCP.
4. **EFEM Simulator** (W16–W17): mô phỏng load port, robot, aligner, wafer map, alarm/recovery; lõi C++ gọi qua P/Invoke; tài liệu vận hành + báo cáo kỹ thuật.

Spec chi tiết: [`projects/README.md`](projects/README.md).

## Mốc kiểm tra

| Ngày | Mốc | Đạt khi |
|---|---|---|
| 03/01 | Hết GĐ1 | Viết C có con trỏ/struct/state machine không tra cứu; đọc được mạch khởi động động cơ |
| 14/02 | Hết GĐ2 | Project 1 trên GitHub; giải thích được virtual, RAII, async/await |
| 14/03 | **Nộp CV** | Project 1–3 xong, CV v1 |
| 04/04 | Hết GĐ4 | Capstone + tài liệu, CV v2 |
| 25/04 | Sẵn sàng | 3 mock interview, question bank có câu trả lời |

Nếu trễ hơn 1 tuần ở một mốc: dùng tuần dự phòng W21, rồi cắt theo thứ tự: AutoCAD 3D → SECS/GEM chi tiết → phần C++ trong capstone. Không cắt Project 2.

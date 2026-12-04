Nếu chạy trong HĐH MacOS

```bash
clang -E main.c -o main.i       # chỉ preprocess -> main.i
clang -c main.c mathx.c         # compile -> main.o, mathx.o (chưa link)
clang main.o mathx.o -o main    # link -> file chạy tên "main"
./main                          # chạy chương trình
```

`clang -E main.c -o main.i`

- Tạo file `main.i`. Code đã được xử lý qua quá trình tiền xử lý, là Code mà trình biên dịch thực sự thấy.

- Preprocessor đã làm gì với file `main.c`
  - Dán nội dung header vào chỗ #include. Mỗi dòng #include <stdio.h> được thay bằng toàn bộ nội dung file stdio.h, cùng các header mà nó lại include tiếp. Đó là lý do file .i dài hàng trăm đến hàng nghìn dòng, dù main.c chỉ có vài dòng.
  - Thay thế macro. Mọi #define biến mất, và chỗ nào dùng macro đều được thay bằng nội dung của macro đó.
  - Xử lý điều kiện biên dịch. Với #if, #ifdef, #ifndef, chỉ phần code thỏa điều kiện được giữ lại, phần còn lại bị bỏ đi.
  - Xóa comment. Các comment // và /\* \*/ không còn nữa.
  - Thêm dòng đánh dấu vị trí, có dạng # 3 "main.c". Những dòng này cho trình biên dịch biết đoạn code tiếp theo đến từ file nào, dòng nào, để khi báo lỗi nó chỉ đúng số dòng trong file gốc của bạn.

- Cuối file có đoạn

```c
int add(int a, int b);
# 4 "main.c" 2
int main(void) {
    printf("add=%d square=%d\n", add(2, 3), ((4) * (4)));
    return 0;
}
```

`clang -c main.c mathx.c`

- Khác với file .i, file .o là file nhị phân, mở bằng trình soạn thảo chỉ thấy ký tự lạ. Nó chứa:
  - Mã máy của các hàm được viết trong chính file đó. Ví dụ main.o chứa mã máy của main(), còn mathx.o chứa mã máy của add().
  - Bảng ký hiệu (symbol table), liệt kê:
    - các hàm và biến mà file này định nghĩa và cho file khác dùng;
    - các hàm và biến mà file này dùng nhưng chưa có, cần tìm ở nơi khác.
  - Thông tin chỗ cần sửa địa chỉ (relocation). Tại những chỗ gọi add() hay printf(), địa chỉ hàm tạm thời được để trống, chờ linker điền vào.

`clang main.o mathx.o -o main `

- Khi chạy lệnh này, linker làm gì:
  - Gom mã máy của main.o và mathx.o vào chung một file.
  - Nối các ký hiệu. main.o cần \_add và linker tìm thấy nó trong mathx.o. main.o cũng cần \_printf, và linker tìm thấy nó trong thư viện C của hệ thống (libSystem).
  - Điền địa chỉ thật vào những chỗ gọi hàm mà file .o còn để trống.
  - Thêm phần khởi động để hệ điều hành biết chạy chương trình từ hàm main.

`./main`

- Trả về kết quả `add=5 square=16`

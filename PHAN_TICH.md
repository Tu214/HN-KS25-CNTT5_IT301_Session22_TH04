# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Trường hợp bẫy |
|---|---|---|---|
| 1. Xem mã đã nhập | Không có; đọc stock: list[str] | In từng mã theo vị trí từ 1, sau đó Có n mã | Danh sách rỗng vẫn in Có 0 mã |
| 2. Kiểm tra lô | Chuỗi mã phân tách bằng dấu phẩy | In số mã và kết luận không lặp hoặc vị trí lặp đầu tiên | Chuẩn hóa chữ thường/khoảng trắng; bỏ token rỗng; lô rỗng báo Lỗi: Lô không có mã nào; mã sai báo Lỗi: Mã đơn không hợp lệ: ...; không thay đổi hệ thống |
| 3. Nhập lô | Chuỗi mã phân tách bằng dấu phẩy | Thêm mã mới vào cuối; in số thêm và số bỏ | Trùng hệ thống hoặc trùng trong lô bị bỏ; danh sách bỏ giữ thứ tự gặp; lô rỗng/mã sai báo lỗi và không nhập mã nào |
| 4. Tra một mã | Một chuỗi mã | In mã chuẩn hóa và vị trí từ điển, hoặc thông báo chưa có | Không phân biệt hoa thường; mã sai báo lỗi; không tìm thấy trả Chưa có mã ... |
| 5. Thoát | Lựa chọn 5 | In tổng số mã và lời chào tạm biệt | Lựa chọn khác 1-5 báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi tiếp tục |

## 2. Luồng chương trình

1. Khởi tạo stock = make_stock() theo thứ tự nhập ban đầu.
2. Tạo known = set(stock) để kiểm tra mã đã tồn tại trong thời gian trung bình O(1).
3. Tạo positions ánh xạ mã sang vị trí từ 1.
4. Lặp menu đến khi người dùng chọn 5. Mỗi thao tác dữ liệu đặt trong try/except ValueError, vì vậy lỗi chỉ kết thúc thao tác hiện tại.
5. Chức năng 2 gọi parse_batch, sau đó first_duplicate; không sửa kho.
6. Chức năng 3 phân tích toàn bộ lô trước, rồi mới gọi import_batch; cập nhật vị trí cho các mã mới.
7. Chức năng 4 chuẩn hóa mã và tra trực tiếp positions.

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

### Thuật toán

- B1: Tạo từ điển rỗng seen, lưu mã đã gặp và vị trí xuất hiện đầu tiên.
- B2: Duyệt từng mã từ trái sang phải, vị trí bắt đầu từ 1.
- B3: Nếu mã đã có trong seen, trả về (vị trí đầu tiên, vị trí hiện tại) ngay lập tức.
- B4: Nếu chưa có, ghi seen[code] = index.
- B5: Duyệt hết mà không gặp mã lặp thì trả về None.

~~~mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo seen rỗng, index = 1]
    B --> C{Còn mã tiếp theo?}
    C -- Không --> H[Trả về None]
    C -- Có --> D[Đọc mã tại index]
    D --> E{Mã có trong seen?}
    E -- Có --> F[Trả vị trí đầu và vị trí hiện tại]
    E -- Không --> G[Lưu seen mã = index; tăng index]
    G --> C
    F --> I([Kết thúc])
    H --> I
~~~

### Bảng chạy tay với lô 201, 202, 203, 202, 201

| Mã thứ | Mã | Đã gặp chưa? | seen sau bước |
|---:|---|---|---|
| 1 | AH000201 | Chưa | AH000201 → 1 |
| 2 | AH000202 | Chưa | AH000201 → 1; AH000202 → 2 |
| 3 | AH000203 | Chưa | AH000201 → 1; AH000202 → 2; AH000203 → 3 |
| 4 | AH000202 | Rồi, lần đầu ở 2 | Dừng và trả (2, 4) |

Kết quả là mã thứ 4 lặp lại mã thứ 2. Thuật toán dừng ngay tại lần lặp đầu tiên, không xét mã thứ 5.

## 4. Vì sao giữ ba cấu trúc dữ liệu song song?

| Cấu trúc | Lưu gì? | Trả lời câu hỏi nào? | Cập nhật khi nào? |
|---|---|---|---|
| stock (list) | Toàn bộ mã theo thứ tự nhập | Cần in danh sách và thêm mã vào cuối | Khi nhập một mã mới |
| known (set) | Các mã đã tồn tại, không cần thứ tự | Mã này đã có chưa? | Cùng lúc thêm mã mới vào stock |
| positions (dict) | Ánh xạ mã → vị trí từ 1 | Mã này ở vị trí nào? | Cùng lúc thêm mã mới; vị trí mới là độ dài kho sau khi thêm |

Không thể chỉ dùng một cấu trúc cho cả ba việc: list giữ thứ tự nhưng kiểm tra thành viên O(n); set tra tồn tại nhanh nhưng không giữ thứ tự để in; dict cho phép tra vị trí trực tiếp. Cả ba phải được đồng bộ mỗi khi thêm mã. Khi kiểm tra lô, seen là từ điển tạm riêng, không làm thay đổi dữ liệu hệ thống.

## 5. Số phép so và Big-O

### Bản cũ

Nếu kiểm tra từng mã mới với mọi mã đứng trước bằng vòng lặp lồng nhau, lô 200.000 mã không lặp cần:

0 + 1 + 2 + ... + 199,999 = 200,000 × 199,999 / 2 = 19,999,900,000

phép so sánh cặp mã. Nếu còn dùng code in stock để tra list kho, mỗi lần tra có thể cần O(m) phép so với m mã đã có.

### Bản mới

| Thao tác | Cách cũ | Cách mới |
|---|---|---|
| Kiểm tra lô n mã | O(n²) do so với mọi mã trước | O(n) trung bình: mỗi mã tra/thêm trong dict một lần |
| Nhập lô n mã, kho có m mã | O(n(m+n)) nếu tra list và dò lặp | O(n) trung bình nhờ set; mỗi mã mới cập nhật list/set/dict O(1) trung bình |
| Tra một mã | O(m) nếu duyệt list | O(1) trung bình nhờ dict |

Bảng băm có thể có va chạm nên O(1) là độ phức tạp trung bình; trường hợp xấu có thể cao hơn. Bộ nhớ phụ của kiểm tra lô là O(n); các cấu trúc lưu kho dùng O(m).

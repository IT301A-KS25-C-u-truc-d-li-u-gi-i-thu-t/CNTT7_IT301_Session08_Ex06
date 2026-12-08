
# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lệnh chờ | Lựa chọn 1 | Danh sách lệnh và tổng số tiền | Tổng: 0 lệnh, 0đ nếu rỗng |
| Nhập lệnh | Tài khoản (str), số tiền (str) | Đã nhập LC0005: 5.000.000đ. Còn 5 lệnh chờ. | Số tài khoản hoặc số tiền không hợp lệ |
| Xử lý lệnh | k (str) | In các lệnh đã xử lý và số lệnh còn lại | k không hợp lệ hoặc không còn lệnh |
| Đo so sánh | Lựa chọn 4 | Bảng thời gian và bộ nhớ mỗi phần tử | Không có |
| Thoát | Lựa chọn 5 | Agribank cảm ơn quý khách! | Không có |

### Các trường hợp dữ liệu sai

- Tài khoản không đủ 13 chữ số:
  Lỗi: Số tài khoản phải gồm 13 chữ số

- Số tiền âm, thập phân hoặc ngoài giới hạn:
  Lỗi: Số tiền phải là số nguyên từ 10.000 đến 500.000.000

- k không phải số nguyên dương:
  Lỗi: Số lệnh phải là số nguyên dương

- Không còn lệnh:
  Lỗi: Không có lệnh chờ xử lý

- Menu sai:
  Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

- Nếu k lớn hơn số lệnh hiện tại:
  Xử lý toàn bộ lệnh đang chờ.

- Nếu xử lý hết danh sách:
  head = None, tail = None, size = 0.
  issued giữ nguyên để không cấp lại mã cũ.

## 2. Luồng chương trình

Bước 1: Khởi tạo danh sách mẫu gồm 4 lệnh.

Bước 2: Hiển thị menu chính.

Bước 3: Nhập lựa chọn.

- Chọn 1:
  Duyệt từ head, in từng lệnh.
  Tính tổng tiền và in số lệnh.

- Chọn 2:
  Nhập tài khoản và số tiền.
  Kiểm tra dữ liệu.
  Tăng issued, tạo mã lệnh.
  Thêm node mới vào cuối.

- Chọn 3:
  Nhập k.
  Kiểm tra k là số nguyên dương.
  Kiểm tra danh sách có rỗng không.
  Lấy min(k, size) lệnh từ đầu.
  In các lệnh đã xử lý.

- Chọn 4:
  Dựng dữ liệu list và danh sách liên kết.
  Đo thời gian lấy hết phần tử.
  Đo bộ nhớ mỗi phần tử.
  In bảng kết quả.

- Chọn 5:
  In lời cảm ơn và thoát.

- Lựa chọn khác:
  Thông báo menu không hợp lệ.

Bước 4: Nếu có lỗi, bắt ngoại lệ và in thông báo.

Bước 5: Quay lại menu nếu chưa chọn thoát.

### Sơ đồ thêm lệnh

Trước:

head -> A -> B -> C -> None
                  ^
                 tail

Thêm D:

self.tail.next = node
self.tail = node
self.size += 1

Sau:

head -> A -> B -> C -> D -> None
                       ^
                      tail

### Sơ đồ xử lý lệnh

Trước:

head -> A -> B -> C -> None

Thực hiện:

node = self.head
self.head = node.next
self.size -= 1

Sau:

head -> B -> C -> None

Nếu head là None thì cập nhật tail = None.

## 3. Thời gian

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | O(n) | O(1) | List phải dịch các phần tử còn lại, danh sách liên kết chỉ đổi head |
| Lấy hết n phần tử | O(n²) | O(n) | List phải dịch nhiều lần, danh sách liên kết lấy mỗi node trong O(1) |

### Giải thích pop(0)

Khi xóa phần tử đầu tiên của list có n phần tử,
phải dịch n - 1 tham chiếu.

Khi tiếp tục xóa, số lượt dịch lần lượt là:

(n - 1) + (n - 2) + ... + 1 + 0

Tổng số lượt dịch:

n * (n - 1) / 2

Do đó độ phức tạp là O(n²).

Với 40.000 phần tử:

40000 * 39999 / 2 = 799980000 lượt dịch.

### Giải thích remove_first

Mỗi lần lấy phần tử đầu chỉ cần:

- Lưu node đầu.
- Chuyển head sang node tiếp theo.
- Giảm size.
- Cập nhật tail nếu danh sách rỗng.

Mỗi lần mất O(1).

Lấy hết n phần tử mất O(n).

### Kết quả đo

Phiên bản Python: 3.13.5.
Máy đo: môi trường Linux x86-64.

| n | pop(0) (ms) | remove_first (ms) |
|---|---|---|
| 10.000 | 6.979 | 4.338 |
| 20.000 | 22.775 | 2.717 |
| 40.000 | 85.556 | 6.583 |

### Tỉ lệ tăng khi n gấp đôi

| Số phần tử | pop(0) | remove_first |
|---|---|---|
| 10.000 lên 20.000 | 3,26 lần | 0,63 lần |
| 20.000 lên 40.000 | 3,76 lần | 2,42 lần |

Theo lý thuyết:

- pop(0) lấy hết n phần tử có O(n²),
  khi n gấp đôi thời gian tăng gần 4 lần.

- remove_first lấy hết n phần tử có O(n),
  khi n gấp đôi thời gian tăng gần 2 lần.

Kết quả thực tế có thể dao động do CPU,
bộ nhớ đệm và tải của hệ thống.

Nên đo nhiều lần và lấy trung bình để
kết quả ổn định hơn.

Dữ liệu được dựng trước khi bắt đầu tính giờ.
Chỉ đo thời gian lấy hết phần tử.

## 4. Bộ nhớ

Sử dụng sys.getsizeof để đo bộ nhớ thực tế.

### Bộ nhớ mỗi ô list

Công thức:

slot = (sys.getsizeof([0] * 1000)
        - sys.getsizeof([])) / 1000

Kết quả: 8 byte.

### Bộ nhớ mỗi node

Công thức:

sample = Node(0)

node = sys.getsizeof(sample) \
       + sys.getsizeof(sample.__dict__)

Kết quả: 136 byte.

Node tốn nhiều bộ nhớ hơn vì:

- Node là một đối tượng Python.
- Node chứa thuộc tính value.
- Node chứa thuộc tính next.
- Node có __dict__ để lưu thuộc tính.

List chỉ cần một ô tham chiếu cho mỗi phần tử.

Các số đo trên không tính bộ nhớ của
chính giá trị được lưu trữ.

### So sánh với 40.000 lệnh

List:

40000 * 8 = 320000 byte
320000 / 1024 = 312,5 KiB

Danh sách liên kết:

40000 * 136 = 5440000 byte
5440000 / 1024 = 5312,5 KiB

Chênh lệch:

(136 - 8) * 40000 = 5120000 byte

5120000 / 1024 = 5000 KiB

Danh sách liên kết tốn thêm khoảng
5000 KiB, tương đương 4,88 MiB.

Đây là ước tính theo công thức của đề,
không phải tổng bộ nhớ toàn bộ chương trình.

## 5. Kết luận

Agribank xử lý lệnh theo nguyên tắc FIFO:
lệnh nhập trước được xử lý trước.

Danh sách liên kết đơn phù hợp với yêu cầu
vì thêm cuối và lấy đầu đều có O(1).

List Python tiết kiệm bộ nhớ hơn nhưng
pop(0) phải dịch chuyển nhiều phần tử.

Với số lượng lệnh lớn, danh sách liên kết
giúp giảm đáng kể thời gian xử lý,
đổi lại phải sử dụng nhiều bộ nhớ hơn.

Vì vậy, trong hai cách triển khai của đề bài,
nên sử dụng danh sách liên kết đơn có
head, tail và size.

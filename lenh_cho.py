
"""Nghiệp vụ lệnh chuyển tiền chờ xử lý tại Agribank."""

import sys
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    """Danh sách liên kết đơn có head, tail, size."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        """Thêm value sau tail, tăng size."""
        node = Node(value)

        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self.size += 1

    def remove_first(self):
        """Lấy và trả về giá trị ở head."""
        if self.head is None:
            raise IndexError(
                "danh sách rỗng, không có phần tử để lấy"
            )

        node = self.head
        self.head = node.next
        self.size -= 1

        # Nếu đã lấy hết lệnh
        if self.head is None:
            self.tail = None

        return node.value


def money(value):
    """Có sẵn. 2500000 -> "2.500.000đ"."""
    return f"{value:,}".replace(",", ".") + "đ"


def submit(line, account_text, amount_text):
    """Kiểm tra dữ liệu và nhập lệnh mới."""
    account = account_text.strip()

    # Kiểm tra tài khoản
    if (
        len(account) != 13
        or not account.isascii()
        or not account.isdigit()
    ):
        raise ValueError(
            "Số tài khoản phải gồm 13 chữ số"
        )

    # Kiểm tra số tiền
    error_message = (
        "Số tiền phải là số nguyên từ 10.000 đến 500.000.000"
    )

    try:
        amount = int(amount_text.strip())
    except ValueError:
        raise ValueError(error_message)

    if not 10000 <= amount <= 500000000:
        raise ValueError(error_message)

    # Chỉ cấp mã khi dữ liệu hợp lệ
    line.issued += 1
    code = f"LC{line.issued:04d}"

    order = (code, account, amount)

    line.add_last(order)

    return order


def make_line():
    """Có sẵn. Danh sách mẫu 4 lệnh."""
    line = OrderLine()
    for account, amount in [
        ("1500201234567", "2500000"),
        ("3100205551234", "15000000"),
        ("1500209876543", "750000"),
        ("5400201112223", "120000000")
    ]:
        submit(line, account, amount)

    return line


def pending_total(line):
    """Tính tổng số tiền đang chờ."""
    total = 0
    current = line.head

    while current is not None:
        total += current.value[2]
        current = current.next

    return total


def process(line, k_text):
    """Xử lý tối đa k lệnh theo thứ tự FIFO."""
    try:
        k = int(k_text)
    except ValueError:
        raise ValueError("Số lệnh phải là số nguyên dương")

    if k <= 0:
        raise ValueError("Số lệnh phải là số nguyên dương")

    if line.size == 0:
        raise ValueError("Không có lệnh chờ xử lý")

    result = []

    # Nếu k lớn hơn size thì xử lý hết
    for i in range(min(k, line.size)):
        result.append(line.remove_first())

    return result


def bench_drain(sizes, number=1):
    """Đo thời gian lấy hết phần tử từ đầu."""
    if number <= 0:
        raise ValueError("Số lần đo phải lớn hơn 0")

    rows = []

    for n in sizes:
        list_time = 0
        linked_time = 0

        for i in range(number):

            # Dựng dữ liệu ngoài thời gian đo
            data = list(range(n))

            line = OrderLine()
            for value in range(n):
                line.add_last(value)

            # Đo list
            start = timeit.default_timer()

            while data:
                data.pop(0)

            list_time += timeit.default_timer() - start

            # Đo danh sách liên kết
            start = timeit.default_timer()

            while line.size > 0:
                line.remove_first()

            linked_time += timeit.default_timer() - start

        # Đổi giây sang mili giây và lấy trung bình
        list_ms = list_time * 1000 / number
        linked_ms = linked_time * 1000 / number

        rows.append((n, list_ms, linked_ms))

    return rows


def memory_per_item():
    """Đo bộ nhớ mỗi ô list và mỗi node."""
    slot = (
        sys.getsizeof([0] * 1000)
        - sys.getsizeof([])
    ) / 1000

    sample = Node(0)

    node = (
        sys.getsizeof(sample)
        + sys.getsizeof(sample.__dict__)
    )

    return slot, node

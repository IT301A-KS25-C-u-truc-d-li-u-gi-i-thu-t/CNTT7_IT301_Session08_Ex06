
"""Chương trình menu dòng lệnh Agribank."""

from lenh_cho import (
    make_line,
    money,
    submit,
    pending_total,
    process,
    bench_drain,
    memory_per_item
)

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    line = make_line()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            match choice:

                case "1":
                    current = line.head

                    while current is not None:
                        code, account, amount = current.value

                        print(
                            f"{code} | {account} | {money(amount)}"
                        )

                        current = current.next

                    total = pending_total(line)

                    print(
                        f"Tổng: {line.size} lệnh, {money(total)}"
                    )

                case "2":
                    account = input("Tài khoản nhận: ")
                    amount_text = input("Số tiền: ")

                    code, account, amount = submit(
                        line, account, amount_text
                    )

                    print(
                        f"Đã nhập {code}: {money(amount)}. "
                        f"Còn {line.size} lệnh chờ."
                    )

                case "3":
                    k_text = input("Số lệnh cần xử lý: ")

                    orders = process(line, k_text)

                    for code, account, amount in orders:
                        print(
                            f"Đã xử lý {code}: {money(amount)}"
                        )

                    print(f"Còn {line.size} lệnh chờ.")

                case "4":
                    rows = bench_drain(SIZES)

                    print("n | pop(0) (ms) | remove_first (ms)")

                    for n, list_ms, linked_ms in rows:
                        print(
                            f"{n} | {list_ms:.1f} | {linked_ms:.1f}"
                        )

                    slot, node = memory_per_item()

                    print(
                        f"Bộ nhớ mỗi phần tử: "
                        f"list {slot:g} byte, node {node} byte"
                    )

                case "5":
                    print("Agribank cảm ơn quý khách!")
                    break

                case _:
                    print(
                        "Lựa chọn không hợp lệ, "
                        "vui lòng nhập số từ 1 đến 5."
                    )

        except (ValueError, IndexError) as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()

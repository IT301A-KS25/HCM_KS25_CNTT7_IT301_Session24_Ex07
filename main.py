"""Chương trình menu dòng lệnh đếm cách ghép sản phẩm theo mã giảm giá Sendo. Chạy: python main.py"""
from dem_cach_ghep import make_prices, check_voucher, choose, count_many, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SENDO - ĐẾM CÁCH DÙNG HẾT MÃ GIẢM GIÁ =====")
    print("1. Xem giá sản phẩm")
    print("2. Chọn giải pháp")
    print("3. Đếm cho một mã giảm giá")
    print("4. Đếm cho nhiều mã")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    count = choose("2")

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                print("Giá (nghìn đồng):", ", ".join(str(price)
                      for price in prices))
                print(f"Có {len(prices)} sản phẩm")

            case "2":
                solution = input("Chọn giải pháp (1 hoặc 2): ")
                try:
                    count = choose(solution)
                    print(f"Đang dùng giải pháp {solution.strip()}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                try:
                    voucher = check_voucher(
                        input("Mã giảm giá (nghìn đồng): "))
                    result = count(prices, voucher)
                    print(f"Mã {voucher}: {result} cách ghép")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "4":
                text = input("Nhập các mã giảm giá: ")
                try:
                    results = count_many(count, prices, text)
                    for voucher, total in results:
                        print(f"Mã {voucher}: {total} cách ghép")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "5":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                for size, time1, time2 in benchmark():
                    print(f"n={size} | {time1:.2f} | {time2:.2f}")

            case "6":
                print("Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()

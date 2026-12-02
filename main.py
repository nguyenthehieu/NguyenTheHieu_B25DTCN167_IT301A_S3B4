from doanh_so import (
    make_staff, format_staff, find_staff, add_sales,
    remove_staff, ranking, best_and_worst,
    count_kpi, average_sales
)

def show_menu():
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")

def show_board(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        result = staff
    elif choice == "2":
        result = ranking(staff)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    for index, person in enumerate(result, start=1):
        print(f"{index}. {format_staff(person)}")

def update_staff(staff):
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        code = input("Mã nhân viên: ")
        amount = input("Doanh số đơn mới (triệu): ")

        try:
            person = add_sales(staff, code, amount)
            print(f"Đã cập nhật: {format_staff(person)}")
        except ValueError as error:
            print(f"Lỗi: {error}")

    elif choice == "2":
        code = input("Mã nhân viên: ")

        try:
            person = remove_staff(staff, code)
            print(
                f"Đã xóa {person[0]} - {person[1]}. "
                f"Còn {len(staff)} nhân viên."
            )
        except ValueError as error:
            print(f"Lỗi: {error}")

    else:
        print("Lựa chọn không hợp lệ.")

def show_best_worst(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    best, worst = best_and_worst(staff)

    print(f"Cao nhất: {format_staff(best)}")
    print(f"Thấp nhất: {format_staff(worst)}")

def show_statistics(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()

    if choice == "1":
        threshold = input("Ngưỡng KPI (triệu): ")

        try:
            count = count_kpi(staff, threshold)
            print(f"Đạt KPI {int(threshold)} triệu: {count}/{len(staff)} nhân viên.")
        except ValueError as error:
            print(f"Lỗi: {error}")

    elif choice == "2":
        average = average_sales(staff)
        print(f"Doanh số trung bình: {average:.1f}".replace(".", ",") + " triệu.")

    else:
        print("Lựa chọn không hợp lệ.")

def main():
    staff = make_staff()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_board(staff)

        elif choice == "2":
            update_staff(staff)

        elif choice == "3":
            show_best_worst(staff)

        elif choice == "4":
            show_statistics(staff)

        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()
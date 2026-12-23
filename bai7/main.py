
"""Chương trình menu dòng lệnh lịch hẹn khám Vinmec. Chạy: python main.py"""
from lich_hen import make_schedule, switch, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINMEC - LỊCH HẸN KHÁM =====")
    print("1. Xem lịch hẹn")
    print("2. Thêm lịch hẹn")
    print("3. Gọi bệnh nhân tiếp theo")
    print("4. Chọn giải pháp")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    schedule = make_schedule()
    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:
            break

        if choice == "1":
            # Xem danh sách lịch hẹn
            items = schedule.snapshot()

            if not items:
                print("Không còn lịch hẹn")
            else:
                for i, (time, code) in enumerate(items, start=1):
                    print(f"{i}. {time} | {code}")

        elif choice == "2":
            # Thêm lịch hẹn mới
            try:
                code = input("Mã hẹn: ")
                time = input("Giờ khám (HH:MM): ")

                position = schedule.add(code, time)
                print(f"Đã thêm, đứng thứ {position} trong lịch")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "3":
            # Gọi bệnh nhân có giờ hẹn sớm nhất
            try:
                time, code = schedule.pop_next()
                print(f"Mời bệnh nhân {code} (hẹn {time})")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "4":
            # Chọn giải pháp sắp xếp
            try:
                which = input("Chọn giải pháp (1 hoặc 2): ").strip()
                schedule = switch(schedule, which)
                print(f"Đang dùng giải pháp {which}")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "5":
            # Đo thời gian thực hiện hai giải pháp
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

            rows = benchmark()
            for n, ms_v1, ms_v2 in rows:
                print(f"{n} | {ms_v1:.3f} | {ms_v2:.3f}")

        elif choice == "6":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()

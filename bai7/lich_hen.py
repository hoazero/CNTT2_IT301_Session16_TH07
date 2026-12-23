
"""Lịch hẹn khám trong ngày của Vinmec: hai giải pháp cùng giao diện, đổi giải pháp giữa chừng, đo so sánh."""
import random
import timeit


def check_code(code):
    """Có sẵn. Mã hẹn dạng VM và 4 chữ số; trả mã viết hoa."""
    c = code.strip().upper()
    if len(c) != 6 or c[:2] != "VM" or not c[2:].isdigit():
        raise ValueError("Mã hẹn phải có dạng VM và 4 chữ số")
    return c


def check_time(text):
    """Có sẵn. Giờ khám HH:MM từ 07:00 đến 17:00."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "07:00" <= t <= "17:00":
        raise ValueError("Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00")
    return t


class ScheduleV1:
    """Giải pháp 1: thêm vào cuối rồi xếp lại cả lịch. Lỗi: mã sai, mã trùng ("Mã hẹn đã có: <mã>"), giờ sai, lịch trống ("Không còn lịch hẹn")."""

    def __init__(self, items=()):
        # Lưu lịch theo danh sách các cặp (giờ, mã).
        self._items = list(items)

        # Lưu toàn bộ mã đã sử dụng, kể cả lịch đã được gọi.
        self._used_codes = {code for time_text, code in self._items}

    def add(self, code, time_text):
        """Thêm lịch hẹn; trả vị trí (đếm từ 1) của lịch hẹn trong lịch đã xếp."""
        # Chuẩn hóa và kiểm tra dữ liệu.
        code = check_code(code)

        if code in self._used_codes:
            raise ValueError(f"Mã hẹn đã có: {code}")

        time_text = check_time(time_text)

        # Thêm lịch mới vào cuối danh sách.
        new_item = (time_text, code)
        self._items.append(new_item)
        self._used_codes.add(code)

        # Insertion Sort: sắp xếp lại toàn bộ lịch.
        for i in range(1, len(self._items)):
            key = self._items[i]
            j = i - 1

            while j >= 0 and self._items[j] > key:
                self._items[j + 1] = self._items[j]
                j -= 1

            self._items[j + 1] = key

        # Tìm vị trí của lịch vừa thêm.
        return self._items.index(new_item) + 1

    def pop_next(self):
        """Lấy ra lịch hẹn sớm nhất; trả (giờ, mã)."""
        if not self._items:
            raise ValueError("Không còn lịch hẹn")

        # Lấy và xóa lịch ở đầu danh sách.
        return self._items.pop(0)

    def snapshot(self):
        """List (giờ, mã) theo thứ tự khám (bản chép)."""
        return self._items.copy()


class ScheduleV2(ScheduleV1):
    """Giải pháp 2: cùng giao diện ScheduleV1, dùng Binary Search để tìm vị trí chèn."""

    def add(self, code, time_text):
        """Thêm lịch hẹn; trả vị trí (đếm từ 1) của lịch hẹn trong lịch đã xếp."""
        # Kiểm tra dữ liệu giống ScheduleV1.
        code = check_code(code)

        if code in self._used_codes:
            raise ValueError(f"Mã hẹn đã có: {code}")

        time_text = check_time(time_text)

        new_item = (time_text, code)

        # Binary Search tìm vị trí chèn đầu tiên phù hợp.
        left = 0
        right = len(self._items)

        while left < right:
            mid = (left + right) // 2

            if self._items[mid] < new_item:
                left = mid + 1
            else:
                right = mid

        # Chèn đúng vị trí, không sắp xếp lại toàn bộ lịch.
        self._items.insert(left, new_item)
        self._used_codes.add(code)

        return left + 1


def switch(schedule, which):
    """Tạo lịch của giải pháp which ("1" hoặc "2") với đúng dữ liệu hiện có."""
    if str(which) not in ("1", "2"):
        raise ValueError("Giải pháp phải là 1 hoặc 2")

    # Chọn lớp tương ứng.
    new_kind = ScheduleV1 if str(which) == "1" else ScheduleV2

    # Tạo đối tượng mới với lịch hiện tại.
    new_schedule = new_kind(schedule.snapshot())

    # Giữ cả mã đã dùng của những lịch đã được gọi trước đó.
    new_schedule._used_codes = schedule._used_codes.copy()

    return new_schedule


def make_schedule(kind=ScheduleV2):
    """Có sẵn. Lịch mẫu 4 lịch hẹn."""
    s = kind()
    for code, time in (("VM1001", "08:30"), ("VM1002", "07:45"), ("VM1003", "10:15"), ("VM1004", "08:30")):
        s.add(code, time)
    return s


def benchmark(sizes=(100, 200, 400)):
    """Mỗi n một dòng (n, ms giải pháp 1, ms giải pháp 2): thêm n lịch hẹn ngẫu nhiên (hạt giống 7)."""
    rng = random.Random(7)
    rows = []

    for n in sizes:
        # Tạo dữ liệu giống nhau cho cả hai giải pháp.
        data = []

        for i in range(n):
            hour = rng.randint(7, 16)
            minute = rng.randint(0, 59)
            time_text = f"{hour:02d}:{minute:02d}"
            code = f"VM{i:04d}"
            data.append((code, time_text))

        # Đảo thứ tự để tạo dữ liệu có nhiều vị trí cần chèn.
        rng.shuffle(data)

        def run_v1():
            schedule = ScheduleV1()
            for code, time_text in data:
                schedule.add(code, time_text)

        def run_v2():
            schedule = ScheduleV2()
            for code, time_text in data:
                schedule.add(code, time_text)

        # Đo thời gian thực hiện một lần, đổi sang mili giây.
        time_v1 = timeit.timeit(run_v1, number=1) * 1000
        time_v2 = timeit.timeit(run_v2, number=1) * 1000

        rows.append((n, round(time_v1, 3), round(time_v2, 3)))

    return rows

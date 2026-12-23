# PHÂN TÍCH VÀ THIẾT KẾ: LỊCH HẸN VINMEC

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các trường hợp lỗi |
|---|---|---|---|
| 1. Xem lịch hẹn | Không có | In danh sách lịch theo giờ khám tăng dần, nếu trùng giờ thì mã hẹn tăng dần. | Nếu lịch trống: thông báo lịch chưa có lịch hẹn. |
| 2. Thêm lịch hẹn | `code` (str), `time` (str) | Thêm lịch hẹn và in `Đã thêm, đứng thứ <k> trong lịch`. | Mã sai định dạng: `Mã hẹn không hợp lệ`. Mã trùng: `Mã hẹn đã có: <code>`. Giờ sai định dạng hoặc ngoài khoảng: `Giờ khám phải có dạng HH:MM từ 07:00 đến 17:00`. |
| 3. Gọi bệnh nhân tiếp theo | Không có | Lấy và xóa lịch hẹn sớm nhất khỏi lịch. | Nếu lịch trống: thông báo không có lịch hẹn tiếp theo. |
| 4. Chọn giải pháp | Số nguyên `1` hoặc `2` | Chuyển sang ScheduleV1 hoặc ScheduleV2, giữ nguyên dữ liệu lịch hẹn và mã đã sử dụng. | `Giải pháp phải là 1 hoặc 2`. |
| 5. Đo so sánh hai giải pháp | Không có | Đo thời gian thêm 100, 200 và 400 lịch hẹn của hai giải pháp, in kết quả theo mili giây. | Nếu dữ liệu đo không hợp lệ hoặc có lỗi, không làm ảnh hưởng lịch hẹn đang sử dụng. |
| 6. Thoát | Lựa chọn `6` | Kết thúc chương trình. | Lựa chọn ngoài khoảng 1–6: thông báo lựa chọn không hợp lệ và hiển thị lại menu. |

**Các trường hợp dữ liệu đặc biệt:**

- Mã hẹn phải có dạng `VM` theo sau bởi đúng 4 chữ số.
- Không phân biệt chữ hoa và chữ thường khi nhập mã. Ví dụ `vm1005` được chuẩn hóa thành `VM1005`.
- Không được thêm mã hẹn đã tồn tại.
- Giờ khám phải đúng định dạng `HH:MM`, trong khoảng từ `07:00` đến `17:00`.
- Khi có nhiều lịch cùng giờ, lịch có mã hẹn nhỏ hơn được xếp trước.
- Khi đổi giải pháp, lịch hiện tại và các mã đã sử dụng không bị mất.
- Khi gọi bệnh nhân, lịch hẹn đầu tiên sẽ được lấy ra và xóa khỏi lịch.

## 2. Luồng chương trình

**Bước 1: Khởi tạo**

- Tạo lịch hẹn mẫu bằng `make_schedule()`.
- Khởi tạo giải pháp mặc định là `ScheduleV1`.
- Hiển thị menu chính.

**Bước 2: Nhận lựa chọn**

Người dùng nhập một lựa chọn từ 1 đến 6.

**Bước 3: Xử lý chức năng**

- Nếu chọn 1: Gọi `snapshot()` để lấy bản sao lịch hiện tại và hiển thị.
- Nếu chọn 2:
  - Nhập mã hẹn và giờ khám.
  - Kiểm tra mã hợp lệ.
  - Kiểm tra mã đã tồn tại hay chưa.
  - Kiểm tra giờ khám hợp lệ.
  - Gọi `add(code, time)`.
  - Thông báo vị trí lịch hẹn vừa được thêm.
- Nếu chọn 3:
  - Gọi `pop_next()`.
  - Nếu có lịch, hiển thị thông tin bệnh nhân tiếp theo.
  - Nếu không có lịch, thông báo lỗi.
- Nếu chọn 4:
  - Hiển thị menu chọn giải pháp.
  - Gọi `switch(schedule, which)`.
  - Giữ nguyên các lịch hẹn đang có.
- Nếu chọn 5:
  - Tạo dữ liệu thử nghiệm riêng.
  - Đo thời gian thêm lần lượt 100, 200 và 400 lịch hẹn.
  - Hiển thị bảng so sánh hai giải pháp.
- Nếu chọn 6: Kết thúc chương trình.

**Bước 4: Lặp lại**

Sau mỗi thao tác, quay lại menu chính cho đến khi người dùng chọn thoát.

## 3. Hai giải pháp: ý tưởng, hình, mã giả

### Giải pháp 1: ScheduleV1 – Thêm cuối và sắp xếp bằng Insertion Sort

**Ý tưởng:**

- Khi thêm lịch hẹn, đưa lịch mới vào cuối danh sách.
- Sử dụng thuật toán Insertion Sort để sắp xếp lại toàn bộ danh sách.
- So sánh lần lượt theo giờ khám và mã hẹn.
- Nếu giờ bằng nhau, mã hẹn nhỏ hơn được xếp trước.

**Hình minh họa:**

Lịch ban đầu:

```text
07:45 | VM1002
08:30 | VM1001
08:30 | VM1004
10:15 | VM1003
```

Thêm `VM1005` lúc `07:00`:

```text
Trước khi sắp xếp:

07:45 | VM1002
08:30 | VM1001
08:30 | VM1004
10:15 | VM1003
07:00 | VM1005

Sau khi sắp xếp:

07:00 | VM1005
07:45 | VM1002
08:30 | VM1001
08:30 | VM1004
10:15 | VM1003
```

**Mã giả:**

```text
HÀM add(code, time):
    KIỂM TRA mã và giờ hợp lệ
    KIỂM TRA mã đã tồn tại

    THÊM lịch hẹn vào cuối danh sách

    CHẠY INSERTION SORT:
        FOR i từ 1 đến cuối danh sách:
            key = phần tử tại i
            j = i - 1

            WHILE j >= 0 VÀ phần tử j lớn hơn key:
                DỊCH phần tử j sang phải
                j = j - 1

            ĐẶT key vào vị trí j + 1

    TRẢ VỀ vị trí của lịch hẹn mới
```

**Đặc điểm:**

- Dễ hiểu, dễ triển khai.
- Phải sắp xếp lại danh sách sau mỗi lần thêm.
- Khi số lượng lịch hẹn tăng, thời gian xử lý tăng nhanh.

### Giải pháp 2: ScheduleV2 – Tìm vị trí bằng Binary Search

**Ý tưởng:**

- Danh sách luôn được duy trì theo đúng thứ tự.
- Khi thêm lịch hẹn, sử dụng Binary Search để tìm vị trí cần chèn.
- Chỉ dịch chuyển các phần tử phía sau vị trí chèn.
- Không sắp xếp lại toàn bộ danh sách sau mỗi lần thêm.

**Hình minh họa:**

Lịch ban đầu:

```text
07:45 | VM1002
08:30 | VM1001
08:30 | VM1004
10:15 | VM1003
```

Thêm `VM1005` lúc `07:00`.

Tìm vị trí chèn bằng Binary Search:

```text
07:45 | VM1002
08:30 | VM1001
08:30 | VM1004
10:15 | VM1003
```

Vị trí chèn là đầu danh sách.

Kết quả:

```text
07:00 | VM1005
07:45 | VM1002
08:30 | VM1001
08:30 | VM1004
10:15 | VM1003
```

**Mã giả:**

```text
HÀM add(code, time):
    KIỂM TRA mã và giờ hợp lệ
    KIỂM TRA mã đã tồn tại

    left = 0
    right = số phần tử

    WHILE left < right:
        mid = (left + right) // 2

        NẾU lịch tại mid nhỏ hơn lịch mới:
            left = mid + 1
        NGƯỢC LẠI:
            right = mid

    CHÈN lịch mới tại vị trí left

    TRẢ VỀ vị trí left + 1
```

**Đặc điểm:**

- Tìm vị trí chèn nhanh bằng Binary Search.
- Không cần sắp xếp lại toàn bộ danh sách.
- Vẫn phải dịch chuyển phần tử khi chèn vào giữa hoặc đầu danh sách.
- Phù hợp với hệ thống thường xuyên nhận lịch hẹn mới.

## 4. Số phép so sánh mỗi lần thêm

Gọi `n` là số lịch hẹn hiện có trước khi thêm một lịch mới.

| Nội dung | ScheduleV1 | ScheduleV2 |
|---|---|---|
| Tìm vị trí | Không tìm riêng, sắp xếp toàn bộ | Binary Search |
| Số phép so sánh | O(n) đến O(n²) tùy trạng thái dữ liệu | O(log n) |
| Dịch chuyển phần tử | Có thể O(n) mỗi lượt, tổng thể O(n²) | Có thể O(n) |
| Tổng thời gian thêm | O(n²) trung bình và xấu nhất | O(n) do dịch chuyển phần tử |
| Trường hợp tốt nhất | O(n) nếu lịch đã có thứ tự | O(log n) nếu chèn cuối |

**Giải thích:**

- ScheduleV1 sử dụng Insertion Sort. Khi dữ liệu ngược thứ tự, thuật toán phải thực hiện nhiều lần so sánh và dịch chuyển, dẫn đến độ phức tạp O(n²).
- ScheduleV2 sử dụng Binary Search để tìm vị trí chèn trong O(log n) phép so sánh. Tuy nhiên, thao tác chèn vào Python list vẫn cần dịch chuyển phần tử, có độ phức tạp O(n).
- Vì vậy, tổng thời gian thêm của ScheduleV2 là O(n), mặc dù số phép so sánh để tìm vị trí chỉ là O(log n).

## 5. So sánh 5 tiêu chí và số đo

| Tiêu chí | Giải pháp 1 – ScheduleV1 | Giải pháp 2 – ScheduleV2 |
|---|---|---|
| Tốc độ | Chậm hơn khi số lượng lịch tăng vì phải sắp xếp lại toàn bộ. | Nhanh hơn vì chỉ tìm vị trí bằng Binary Search và dịch chuyển phần tử cần thiết. |
| Bộ nhớ | O(1) bộ nhớ phụ nếu sắp xếp trực tiếp trên danh sách. | O(1) bộ nhớ phụ ngoài vùng dịch chuyển của list. |
| Độ dễ đọc | Dễ hiểu, thuật toán Insertion Sort quen thuộc. | Dễ hiểu nhưng cần xử lý chính xác giới hạn Binary Search. |
| Dễ bảo trì | Dễ sửa đổi nhưng phải duy trì logic sắp xếp sau mỗi lần thêm. | Dễ bảo trì khi tách riêng hàm tìm vị trí và hàm chèn. |
| Phù hợp bối cảnh | Phù hợp lịch hẹn ít thay đổi và số lượng nhỏ. | Phù hợp hệ thống có hàng nghìn lịch hẹn và thường xuyên nhận lịch mới. |

**Phiên bản Python, máy đo:**

- Phiên bản Python: Ghi phiên bản Python thực tế đang sử dụng (`python --version`).
- Máy đo: Ghi tên CPU, RAM và hệ điều hành của máy tính thực hiện benchmark.
- Đơn vị đo: mili giây (ms).

**Bảng kết quả đo thực tế:**

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 100 | Ghi kết quả đo | Ghi kết quả đo |
| 200 | Ghi kết quả đo | Ghi kết quả đo |
| 400 | Ghi kết quả đo | Ghi kết quả đo |

*Lưu ý: Kết quả benchmark phụ thuộc vào phần cứng, phiên bản Python và dữ liệu đầu vào. Cần chạy chương trình đo trên máy thực tế để điền số liệu, không sử dụng số liệu giả định.*

## 6. Lựa chọn

**Lựa chọn ScheduleV2 làm giải pháp chính.**

Lý do:

1. Sử dụng Binary Search giúp giảm số phép so sánh khi tìm vị trí chèn từ O(n) hoặc O(n²) xuống O(log n).
2. Không cần sắp xếp lại toàn bộ lịch hẹn sau mỗi lần thêm.
3. Tổng thời gian thêm chỉ còn O(n), phù hợp với số lượng lớn lịch hẹn.
4. Vẫn đảm bảo thứ tự giờ khám tăng dần và mã hẹn tăng dần khi trùng giờ.
5. Phù hợp với bối cảnh Vinmec có hàng nghìn lịch hẹn và thường xuyên nhận lịch mới.

Mặc dù thao tác chèn vào Python list vẫn có thể cần dịch chuyển O(n) phần tử, ScheduleV2 vẫn hiệu quả hơn đáng kể so với việc sắp xếp lại toàn bộ lịch sau mỗi lần thêm.

**Kết luận:** ScheduleV2 là lựa chọn phù hợp hơn cho hệ thống quản lý lịch hẹn Vinmec vì tối ưu thời gian tìm vị trí, duy trì thứ tự lịch và đáp ứng tốt khi số lượng lịch hẹn tăng.
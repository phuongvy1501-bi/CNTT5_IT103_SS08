# Phân tích và thiết kế: nút "Nghe lại bài cách đây k lượt"

Nhật ký nghe dùng cho mọi ví dụ bên dưới (5 lượt nghe, node 1 là bài nghe sớm nhất, node 5 là bài vừa nghe xong):

```text
head
 |
 v
[n1] ZM001 --> [n2] ZM002 --> [n3] ZM003 --> [n4] ZM002 --> [n5] ZM004 --> None
              (Mưa đêm)                      (Mưa đêm, lần 2)
```

`k = 1` là `n5`, `k = 2` là `n4`, `k = 3` là `n3`, `k = 5` là `n1`. Với nhật ký n node, bài thứ k từ cuối chính là node thứ n - k + 1 tính từ đầu (đi n - k bước kể từ `head`).

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_from_end_v1(head, k)` | `head`: `Node` hoặc `None` (node đầu của nhật ký); `k`: `int` | `str`: `value` của node thứ k từ cuối, ví dụ `k = 2` trả `"ZM002 - Mưa đêm"` | Bẫy 1, `k` lớn hơn số lượt nghe: `None`. Bẫy 2, `k <= 0`: `None`. Bẫy 3, `head` là `None`: `None` với mọi `k`; nhật ký một lượt: `k = 1` trả bài đó, `k = 2` trả `None`. Bẫy 4: không đổi nhật ký (chỉ đọc `next` và `value`). Bẫy 5, `k` bằng số lượt nghe: trả node đầu |
| `kth_from_end_v2(head, k)` | như trên | như trên | như trên (hai hàm cho cùng kết quả với mọi dữ liệu) |
| `replay_message(head, k)` | `head`: `Node` hoặc `None`; `k`: `int` | `str`: `Bài cách đây 2 lượt nghe: ZM002 - Mưa đêm` | `head` là `None` (kiểm tra **trước**, kể cả `k` không hợp lệ): `Nhật ký nghe đang trống.`. `k <= 0` (nhật ký không trống): `Số lượt phải từ 1 trở lên.`. `k` lớn hơn số lượt nghe: `Không có bài cách đây 6 lượt nghe.` |

Cả ba hàm không chép nhật ký sang list, tuple, dict hay chuỗi, không thêm thuộc tính vào `Node` và không sửa liên kết.

## 2. Giải pháp 1

Ý tưởng: **đếm rồi đi** (hai lượt). Lượt 1 duyệt hết nhật ký để biết số node n. Bài thứ k từ cuối là node thứ n - k + 1 từ đầu, nên lượt 2 đi n - k bước kể từ `head` là tới nơi. Nếu `k > n` thì trả `None` ngay sau lượt 1.

Hình minh họa (`k = 2`, n = 5, đi n - k = 3 bước):

```text
Lượt 1: đếm  n1 -> n2 -> n3 -> n4 -> n5 -> None      count = 5

Lượt 2: đi 3 bước từ head
   head
    |
   [n1] --> [n2] --> [n3] --> [n4] --> [n5]
    0 bước   1 bước   2 bước   3 bước (dừng) ==> n4: "ZM002 - Mưa đêm"
```

Mã giả:

```text
kth_from_end_v1(head, k):
    nếu k < 1: trả về None
    count = 0; current = head
    khi current khác None: count += 1; current = current.next        # lượt 1
    nếu k > count: trả về None                                       # gồm cả nhật ký trống
    current = head; steps = count - k
    khi steps > 0: current = current.next; steps -= 1                # lượt 2
    trả về current.value
```

## 3. Giải pháp 2

Ý tưởng: **hai con trỏ cách nhau k node** (một lượt). Cho con trỏ nhanh `fast` đi trước k bước từ `head` (hết nhật ký giữa chừng thì `k` lớn hơn số lượt nghe, trả `None`). Sau đó cho `slow` (xuất phát từ `head`) và `fast` cùng đi từng bước; khoảng cách giữa hai con trỏ luôn là k node. Khi `fast` chạy khỏi cuối nhật ký (`None`) thì `slow` đang đứng đúng node thứ k từ cuối.

Hình minh họa (`k = 2`):

```text
Sau khi fast đi trước 2 bước:
   slow
    v
   [n1] --> [n2] --> [n3] --> [n4] --> [n5] --> None
                      ^
                     fast

Cùng đi từng bước (giữ khoảng cách 2 node):
   slow = n2, fast = n4
   slow = n3, fast = n5
   slow = n4, fast = None   <- fast chạy khỏi cuối, dừng:  slow = n4: "ZM002 - Mưa đêm"
```

Mã giả:

```text
kth_from_end_v2(head, k):
    nếu k < 1: trả về None
    fast = head
    lặp k lần:
        nếu fast là None: trả về None            # k lớn hơn số lượt nghe
        fast = fast.next
    slow = head
    khi fast khác None: slow = slow.next; fast = fast.next
    trả về slow.value
```

## 4. So sánh

n là số lượt nghe trong nhật ký.

| Tiêu chí | Giải pháp 1 (đếm rồi đi) | Giải pháp 2 (hai con trỏ) |
|---|---|---|
| Thời gian (Big-O) | O(n): đếm n node rồi đi n - k bước | O(n): `fast` đi n bước, `slow` đi n - k bước |
| Bộ nhớ dùng thêm (Big-O) | O(1): hai biến số nguyên (`count`, `steps`) và một con trỏ | O(1): hai con trỏ (`fast`, `slow`) |
| Số lượt duyệt qua nhật ký | 2 lượt: lượt 1 đọc hết nhật ký, rồi quay về `head` đọc lại n - k node | 1 lượt: `fast` đọc hết nhật ký đúng một lần, `slow` đi theo sau trên các node đã đọc. (Tổng số lần đọc liên kết `next` của hai giải pháp như nhau, khoảng 2n - k.) |
| Dễ đọc, dễ bảo trì | Dễ đọc nhất: đếm rồi đi, đúng như cách nghĩ thông thường; khó sai lệch một đơn vị (đi `n - k` bước). Phụ thuộc việc nhật ký không đổi giữa hai lượt | Cần hiểu "khoảng cách k giữa hai con trỏ" nên khó hiểu hơn lúc đầu; phải xử lý riêng trường hợp `fast` hết nhật ký khi đi trước (bẫy 1, bẫy 5). Không cần đếm độ dài |
| Phù hợp với bối cảnh | Dùng được, nhưng đọc nhật ký hàng nghìn lượt hai lần; nếu máy chủ nối thêm lượt nghe vào nhật ký giữa hai lượt thì số đã đếm không còn khớp | Hợp với nhật ký "không biết trước dài bao nhiêu": chỉ một lượt của con trỏ đi đầu, không cần số node, độ dài nhật ký không phải là thông tin cần giữ |

Giải pháp được chọn cho `replay_message` và lý do: **giải pháp 2 (hai con trỏ)**. Dựa trên bảng: hai giải pháp bằng nhau về thời gian O(n) và bộ nhớ O(1), nên lý do chọn nằm ở hai tiêu chí còn lại. Nhật ký của một phiên nghe dài có thể tới hàng nghìn lượt và ứng dụng không biết trước độ dài, nên chọn cách chỉ cần **một lượt** đi đầu qua nhật ký và không cần giữ lại số node: giải pháp 2 không phụ thuộc vào con số đã đếm từ trước (con số này có thể không còn đúng nếu nhật ký được nối thêm giữa hai lượt, còn hai con trỏ thì luôn lấy bài cách đúng k node tính từ cuối ở thời điểm `fast` chạm cuối). Điểm trừ chấp nhận được: khó đọc hơn giải pháp 1, nên có chú thích nêu ý tưởng ở đầu hàm; giải pháp 1 vẫn được giữ làm cách kiểm chứng chéo (test so hai hàm với mọi n từ 0 đến 7).

## 5. Chạy tay

Ký hiệu node: `n1` = ZM001, `n2` = ZM002, `n3` = ZM003, `n4` = ZM002 (lần nghe thứ hai), `n5` = ZM004.

### Giải pháp 1, k = 2

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `k = 2`, `count = 0`, `current = n1` |
| Lượt 1, đọc n1 | `count = 1`, `current = n2` |
| Lượt 1, đọc n2 | `count = 2`, `current = n3` |
| Lượt 1, đọc n3 | `count = 3`, `current = n4` |
| Lượt 1, đọc n4 | `count = 4`, `current = n5` |
| Lượt 1, đọc n5 | `count = 5`, `current = None` (hết lượt 1) |
| Kiểm tra | `k = 2 <= count = 5` nên tiếp tục; `steps = 5 - 2 = 3` |
| Lượt 2, bắt đầu | `current = n1`, `steps = 3` |
| Lượt 2, bước 1 | `current = n2`, `steps = 2` |
| Lượt 2, bước 2 | `current = n3`, `steps = 1` |
| Lượt 2, bước 3 | `current = n4`, `steps = 0` (dừng) |
| Kết quả | `n4.value` = `"ZM002 - Mưa đêm"` |

### Giải pháp 1, k = 6

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `k = 6`, `count = 0`, `current = n1` |
| Lượt 1, đọc n1 đến n5 | `count` tăng từ 1 đến 5, `current` đi từ `n2` tới `None` |
| Kiểm tra | `k = 6 > count = 5` |
| Kết quả | trả `None` (không có lượt 2); `replay_message` trả `"Không có bài cách đây 6 lượt nghe."` |

(Chạy tay thêm `k = 5`: `steps = 5 - 5 = 0`, không đi bước nào, trả `n1` = `"ZM001 - Bình minh trên phố"`, đúng bẫy 5; `k = 4`: `steps = 1`, trả `n2`.)

### Giải pháp 2, k = 2

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `k = 2`, `fast = n1` |
| Đi trước, lần 1 | `fast` khác `None` nên `fast = n2` |
| Đi trước, lần 2 | `fast` khác `None` nên `fast = n3` |
| Đặt con trỏ chậm | `slow = n1`, `fast = n3` |
| Cùng đi, lần 1 | `fast` khác `None`: `slow = n2`, `fast = n4` |
| Cùng đi, lần 2 | `slow = n3`, `fast = n5` |
| Cùng đi, lần 3 | `slow = n4`, `fast = None` (dừng) |
| Kết quả | `slow.value` = `n4.value` = `"ZM002 - Mưa đêm"` |

### Giải pháp 2, k = 6

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `k = 6`, `fast = n1` |
| Đi trước, lần 1 đến 4 | `fast = n2`, `n3`, `n4`, `n5` |
| Đi trước, lần 5 | `fast = n5` khác `None` nên `fast = None` |
| Đi trước, lần 6 | `fast` là `None` |
| Kết quả | trả `None`; `replay_message` trả `"Không có bài cách đây 6 lượt nghe."` |

(Chạy tay thêm `k = 5`: đi trước 5 lần, `fast = None` đúng sau lần 5 (không trả `None` sớm), `slow = n1`, vòng cùng đi không chạy, trả `n1`, đúng bẫy 5. `k = 4`: đi trước 4 lần, `fast = n5`; cùng đi một lần: `slow = n2`, `fast = None`; trả `n2`.)

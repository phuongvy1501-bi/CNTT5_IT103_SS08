"""Nghe lại bài cách đây k lượt: nhật ký nghe là danh sách liên kết đơn, chỉ có node đầu (bài nghe sớm nhất)."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build_log(values):
    """Có sẵn: tạo nhật ký nghe từ một list chuỗi, trả về node đầu (None nếu list rỗng)."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def kth_from_end_v1(head, k):
    """Giải pháp thứ nhất của bạn. Trả về value của node thứ k tính từ cuối, hoặc None (xem đề, mục 2.1)."""
    # Ý tưởng (hai lượt): lượt 1 đếm số node n; node thứ k từ cuối chính là node thứ n - k + 1 từ đầu,
    # lượt 2 đi n - k bước kể từ head là tới nơi.
    if k < 1:
        return None
    # Lượt 1: đếm số lượt nghe n
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    # k lớn hơn n (kể cả nhật ký trống, n = 0) thì không có bài như vậy
    if k > count:
        return None
    # Lượt 2: đi count - k bước từ head
    current = head
    steps = count - k
    while steps > 0:
        current = current.next
        steps -= 1
    return current.value


def kth_from_end_v2(head, k):
    """Giải pháp thứ hai của bạn, khác cách làm với giải pháp thứ nhất. Trả về như mục 2.1."""
    # Ý tưởng (hai con trỏ, một lượt): cho con trỏ nhanh đi trước k node; sau đó cho cả hai con trỏ cùng đi
    # từng bước. Khi con trỏ nhanh chạy khỏi cuối (None) thì con trỏ chậm đang đứng đúng node thứ k từ cuối.
    if k < 1:
        return None
    fast = head
    for _ in range(k):
        # Hết nhật ký trước khi đi đủ k bước nghĩa là k lớn hơn số lượt nghe
        if fast is None:
            return None
        fast = fast.next
    slow = head
    # Giữa hai con trỏ luôn cách nhau đúng k node
    while fast is not None:
        slow = slow.next
        fast = fast.next
    return slow.value


def replay_message(head, k):
    """Trả về thông báo cho nút "Nghe lại" (xem đề, mục 2.2)."""
    # Nhật ký trống được kiểm tra trước, kể cả khi k không hợp lệ
    if head is None:
        return "Nhật ký nghe đang trống."
    if k < 1:
        return "Số lượt phải từ 1 trở lên."
    # Dùng giải pháp 2 (một lượt, hai con trỏ); lý do chọn xem PHAN_TICH.md
    value = kth_from_end_v2(head, k)
    if value is None:
        return "Không có bài cách đây " + str(k) + " lượt nghe."
    return "Bài cách đây " + str(k) + " lượt nghe: " + value


if __name__ == "__main__":
    log = build_log([
        "ZM001 - Bình minh trên phố",
        "ZM002 - Mưa đêm",
        "ZM003 - Đường về nhà",
        "ZM002 - Mưa đêm",
        "ZM004 - Phố cũ",
    ])
    for k in [1, 2, 5, 6, 0]:
        print(replay_message(log, k))
    print(replay_message(None, 1))
    print("Giải pháp 1:", kth_from_end_v1(log, 3), "| Giải pháp 2:", kth_from_end_v2(log, 3))

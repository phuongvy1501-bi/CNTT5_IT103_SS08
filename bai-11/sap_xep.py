"""Chỉnh sửa thứ tự danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    # ----- Phương thức phụ -----

    @staticmethod
    def _code_of(node):
        """Mã bài của một node: phần đứng trước " - " đầu tiên trong chuỗi "MÃ_BÀI - TÊN_BÀI"."""
        return node.value.split(" - ", 1)[0]

    def _find_with_previous(self, code):
        """Duyệt từ head, trả về bộ (node đứng trước, node có mã code); không thấy thì node thứ hai là None.
        Node đầu danh sách có node đứng trước là None."""
        previous = None
        current = self.head
        while current is not None and self._code_of(current) != code:
            previous = current
            current = current.next
        return previous, current

    # ----- Bốn chức năng -----

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()
        # Mã đã có thì không thêm (duyệt O(n); phần nối vào cuối bên dưới là O(1) nhờ tail)
        if self._find_with_previous(code)[1] is not None:
            return "Bài " + code + " đã có trong danh sách phát."
        new_node = Node(code + " - " + title)
        if self.tail is None:
            # Danh sách trống: node mới vừa là đầu vừa là cuối
            self.head = new_node
        else:
            self.tail.next = new_node     # nối vào sau bài cuối
        self.tail = new_node              # tail luôn trỏ node cuối; new_node.next đã là None
        self.size += 1
        return "Đã thêm: " + new_node.value

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        after_code = after_code.strip().upper()
        code = code.strip().upper()
        title = title.strip()
        # Kiểm tra trùng TRƯỚC khi tìm bài mốc (vừa trùng vừa không có mốc vẫn báo trùng)
        if self._find_with_previous(code)[1] is not None:
            return "Bài " + code + " đã có trong danh sách phát."
        anchor = self._find_with_previous(after_code)[1]
        if anchor is None:
            return "Không tìm thấy bài " + after_code + " để chèn sau."
        new_node = Node(code + " - " + title)
        # Thứ tự bắt buộc: gán liên kết của node MỚI trước (giữ lại phần sau bài mốc), rồi mới sửa liên kết của bài mốc
        new_node.next = anchor.next
        anchor.next = new_node
        # Chèn sau bài cuối thì node mới thành bài cuối: tail phải dời theo
        if anchor is self.tail:
            self.tail = new_node
        self.size += 1
        return "Đã chèn: " + new_node.value + " (sau " + after_code + ")"

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        code = code.strip().upper()
        previous, current = self._find_with_previous(code)
        if current is None:
            return "Không tìm thấy bài " + code + " trong danh sách phát."
        if previous is None:
            return "Bài " + code + " đã ở đầu danh sách phát."
        # Gỡ node khỏi vị trí cũ: bài đứng trước bỏ qua nó, nối thẳng sang bài đứng sau
        previous.next = current.next
        # Gỡ bài cuối thì tail lùi về bài đứng trước (previous.next đã là None nhờ dòng trên)
        if current is self.tail:
            self.tail = previous
        # Nối CHÍNH node đó vào đầu danh sách (không tạo node mới); size không đổi
        current.next = self.head
        self.head = current
        return "Đã đưa lên đầu: " + current.value

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]
        lines = []
        current = self.head
        number = 1
        while current is not None:
            lines.append(str(number) + ". " + current.value)
            current = current.next
            number += 1
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)

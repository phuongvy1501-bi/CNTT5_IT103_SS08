# Phân tích và thiết kế: sắp xếp lại danh sách phát

## 1. Input / Output

Danh sách phát là danh sách liên kết đơn có `head`, `tail`, `size`; mỗi node giữ chuỗi `"MÃ_BÀI - TÊN_BÀI"`. Mọi mã bài nhận vào được xóa khoảng trắng hai đầu và đổi chữ hoa, tên bài được xóa khoảng trắng hai đầu; mã nằm trong thông báo là mã đã chuẩn hóa. Mọi chức năng **trả về** thông báo (không `print`, không báo lỗi).

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title)` | `code`: `str`, `title`: `str` | `Đã thêm: ZM001 - Bình minh trên phố` (bài thành bài cuối, `tail` chuyển sang bài mới, `size` + 1) | Mã đã có (không phân biệt hoa thường, bỏ khoảng trắng): `Bài ZM001 đã có trong danh sách phát.`, danh sách giữ nguyên. Danh sách trống: bài mới vừa là `head` vừa là `tail`. Bẫy 3: sau khi chèn sau bài cuối rồi `add_song`, bài mới phải nối sau bài vừa chèn |
| `insert_after(after_code, code, title)` | `after_code`: `str`, `code`: `str`, `title`: `str` | `Đã chèn: ZM004 - Phố cũ (sau ZM001)` (bài mới nằm ngay sau bài mốc, `size` + 1) | Bẫy 1, mã bài mới đã có: `Bài ZM003 đã có trong danh sách phát.` (kiểm tra **trước** khi tìm bài mốc, nên vừa trùng vừa không có mốc vẫn báo trùng). Bẫy 2, không có bài mốc hoặc danh sách trống: `Không tìm thấy bài ZM999 để chèn sau.`, danh sách giữ nguyên, không báo lỗi. Bẫy 3, bài mốc là bài cuối: `tail` dời sang bài mới |
| `move_to_top(code)` | `code`: `str` | `Đã đưa lên đầu: ZM002 - Mưa đêm` (chính node đó nối vào đầu, không tạo node mới, `size` không đổi) | Bẫy 4, bài cuối: `tail` lùi về bài đứng trước và `tail.next` là `None`. Bẫy 5, bài đã đứng đầu (kể cả danh sách một bài): `Bài ZM001 đã ở đầu danh sách phát.`, giữ nguyên. Bẫy 5, không có bài hoặc danh sách trống: `Không tìm thấy bài ZM999 trong danh sách phát.`, không báo lỗi |
| `to_lines()` | Không có | `list[str]`, đánh số từ 1: `["1. ZM001 - Bình minh trên phố", "2. ZM004 - Phố cũ", ...]` | Danh sách trống: `["Danh sách phát đang trống."]` |

Sau mọi chức năng: `size` bằng đúng số bài, `tail` là node cuối và `tail.next` là `None` (danh sách trống thì `head` và `tail` đều là `None`). Danh sách phát không dùng list Python để lưu; list chỉ dùng cho giá trị trả về của `to_lines`.

## 2. Giải pháp

Cả hai chức năng sửa liên kết đều dùng hai phương thức phụ: `_code_of(node)` lấy mã bài từ chuỗi của node (phần đứng trước `" - "` đầu tiên) và `_find_with_previous(code)` duyệt từ `head`, trả về bộ **(node đứng trước, node cần tìm)**.

### insert_after: thứ tự gán hai liên kết, hình vẽ khi gán ngược thứ tự

Gọi `anchor` là bài mốc, `new` là node mới. Có hai liên kết phải gán: `new.next` và `anchor.next`. **Thứ tự đúng: gán `new.next = anchor.next` trước, rồi mới gán `anchor.next = new`.** Ví dụ chèn `ZM004` sau `ZM001` trong `ZM001 -> ZM002 -> ZM003`:

```text
Trước khi chèn (anchor = ZM001, new = ZM004 chưa nối vào đâu):

   ZM001 --> ZM002 --> ZM003 --> None            ZM004 --> None

Bước 1 (đúng): new.next = anchor.next    (ZM004 giữ lại phần sau ZM001)

   ZM001 --> ZM002 --> ZM003 --> None
                ^
   ZM004 -------+

Bước 2 (đúng): anchor.next = new         (đưa ZM004 vào sau ZM001)

   ZM001 --> ZM004 --> ZM002 --> ZM003 --> None
```

Nếu **gán ngược thứ tự** (`anchor.next = new` trước):

```text
Bước 1 (ngược): anchor.next = new

   ZM001 --> ZM004 --> None            ZM002 --> ZM003 --> None
                                       (không còn liên kết nào từ ZM001 tới ZM002)

Bước 2 (ngược): new.next = anchor.next   mà anchor.next lúc này chính là new

   ZM001 --> ZM004 --+
                ^    |        ZM004.next = ZM004: vòng lặp vô hạn
                +----+
   ZM002 --> ZM003 --> None   (ZM002, ZM003 rơi khỏi danh sách, mất cả phần sau bài mốc)
```

Gán ngược làm mất toàn bộ phần sau bài mốc (không còn đường đi tới `ZM002`, `ZM003`) và `ZM004` tự trỏ vào chính nó. Ngoài hai liên kết, còn phải dời `tail` khi bài mốc là bài cuối (bẫy 3), và tăng `size`.

### move_to_top: node cần giữ khi duyệt, hình vẽ hai trường hợp (bài ở giữa, bài ở cuối)

Danh sách liên kết đơn chỉ đi được về phía trước, nên khi gỡ một node phải **giữ thêm node đứng ngay trước nó (`previous`)** trong lúc duyệt: chỉ `previous` mới sửa được liên kết dẫn tới node cần gỡ (`current`).

Trường hợp bài ở **giữa**: đưa `ZM002` lên đầu trong `ZM001 -> ZM002 -> ZM003` (`previous = ZM001`, `current = ZM002`):

```text
Trước:   head                       tail
          |                          |
        ZM001 --> ZM002 --> ZM003 --> None

Sửa liên kết:
  (1) previous.next = current.next    ZM001.next = ZM003    (bỏ qua ZM002)
  (2) current.next  = head            ZM002.next = ZM001    (nối vào trước bài đầu cũ)
  (3) head = current                  head = ZM002
  (tail vẫn là ZM003, không đổi vì bài bị gỡ không phải bài cuối)

Sau:     head                       tail
          |                          |
        ZM002 --> ZM001 --> ZM003 --> None
```

Trường hợp bài ở **cuối**: đưa `ZM003` lên đầu (`previous = ZM002`, `current = ZM003 = tail`):

```text
Trước:   head                       tail
          |                          |
        ZM001 --> ZM002 --> ZM003 --> None

Sửa liên kết:
  (1) previous.next = current.next    ZM002.next = None     (ZM002 thành bài cuối)
  (2) tail = previous                 tail = ZM002          (tail lùi về bài đứng trước)
  (3) current.next  = head            ZM003.next = ZM001
  (4) head = current                  head = ZM003

Sau:     head                       tail
          |                          |
        ZM003 --> ZM001 --> ZM002 --> None
```

Nếu quên bước (2), `tail` vẫn trỏ `ZM003` (đang đứng đầu) và `add_song` tiếp theo sẽ nối bài mới vào sau `ZM003`, làm mất `ZM001`, `ZM002` (bẫy 4). Bài ở **giữa** phải sửa 2 liên kết (`previous.next`, `current.next`) và `head`; bài ở **cuối** sửa 2 liên kết, `head` và `tail`. Bài đã ở đầu (`previous` là `None`) thì không làm gì.

## 3. Mã giả

### insert_after

```text
insert_after(after_code, code, title):
    chuẩn hóa after_code, code (bỏ khoảng trắng, chữ hoa), title (bỏ khoảng trắng)
    nếu tìm thấy bài mã code trong danh sách:       # kiểm tra trùng TRƯỚC
        trả về "Bài <code> đã có trong danh sách phát."
    anchor = node có mã after_code (duyệt từ head)
    nếu anchor là None:                             # kể cả danh sách trống
        trả về "Không tìm thấy bài <after_code> để chèn sau."
    new = Node(code + " - " + title)
    new.next = anchor.next                          # liên kết của node mới trước
    anchor.next = new                               # rồi mới sửa liên kết của bài mốc
    nếu anchor là tail: tail = new
    size = size + 1
    trả về "Đã chèn: <new.value> (sau <after_code>)"
```

### move_to_top

```text
move_to_top(code):
    chuẩn hóa code
    previous = None; current = head
    khi current khác None và mã của current khác code:
        previous = current; current = current.next
    nếu current là None:
        trả về "Không tìm thấy bài <code> trong danh sách phát."     # kể cả danh sách trống
    nếu previous là None:                                            # current là head
        trả về "Bài <code> đã ở đầu danh sách phát."
    previous.next = current.next                                     # gỡ current khỏi vị trí cũ
    nếu current là tail: tail = previous                             # bài cuối bị gỡ thì tail lùi
    current.next = head                                              # nối chính node đó vào đầu
    head = current
    trả về "Đã đưa lên đầu: <current.value>"
```

## 4. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(n) | Phải duyệt toàn danh sách để kiểm tra mã đã có chưa (O(n)). Riêng phần nối vào cuối là O(1) nhờ có `tail`, không phải duyệt tới cuối. Muốn cả hàm O(1) thì phải lưu thêm một tập các mã (O(n) bộ nhớ) và cập nhật nó ở cả ba chức năng |
| `insert_after` | O(n) | Kiểm tra trùng O(n) cộng tìm bài mốc O(n); riêng phần chèn (hai phép gán liên kết, có thể dời `tail`) là O(1) |
| `move_to_top` | O(n) | Phần tìm bài (và node đứng trước) O(n) trong trường hợp xấu nhất (bài ở cuối hoặc không có); phần gỡ và nối vào đầu là O(1): vài phép gán liên kết |
| `to_lines` | O(n) | Duyệt đúng một lượt qua n bài, mỗi bài làm một dòng |

Trong `move_to_top`: phần **tìm** tốn **O(n)** (duyệt từng node từ `head`, danh sách liên kết đơn không truy cập thẳng được), phần **gỡ và nối** vào đầu tốn **O(1)** (ba, bốn phép gán liên kết, không dịch phần tử nào).

So với list Python: phần **tìm** giống nhau (cả hai O(n) khi tìm theo mã). Khác ở phần **gỡ và nối** (và ở phần chèn): với list, gỡ bài ở giữa rồi chèn vào đầu (`pop(i)` và `insert(0, ...)`) phải dịch hàng loạt phần tử phía sau và phía trước, mỗi thao tác O(n) (kể cả sau khi đã biết vị trí); với danh sách liên kết, khi đã đứng đúng node thì chèn hay gỡ chỉ sửa vài liên kết, O(1). Đổi lại, list truy cập thẳng theo chỉ số trong O(1) còn danh sách liên kết thì không, và người viết phải tự giữ `head`, `tail`, `size` luôn đúng và sửa liên kết đúng thứ tự.

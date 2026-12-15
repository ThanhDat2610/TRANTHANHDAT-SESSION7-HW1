# Phân tích và thiết kế: hàng chờ phát nhạc Zing MP3

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title)` | `code: str`, `title: str` | `str`: `"Đã thêm: <MÃ_BÀI> - <TÊN_BÀI>"` (sau khi chuẩn hóa) | - **Bẫy 1** (thừa khoảng trắng, chữ thường, vd `"  zm002 ", " Mưa đêm "`): trả về `"Đã thêm: ZM002 - Mưa đêm"`.<br>- **Bẫy 2** (mã bài đã tồn tại trong hàng chờ): không thêm, trả về `"Bài <MÃ_BÀI> đã có trong hàng chờ."`. |
| `play_next()` | Không có tham số | `str`: `"Đang phát: <MÃ_BÀI> - <TÊN_BÀI>"` (bài ở `head`, đồng thời giảm `size` đi 1) | - **Bẫy 3** (hàng chờ rỗng): trả về `"Hàng chờ đang trống, không có bài để phát."`. Nếu vừa phát bài cuối cùng thì `head = None`, `tail = None`, `size = 0`. |
| `remove_song(code)` | `code: str` | `str`: `"Đã bỏ: <MÃ_BÀI> - <TÊN_BÀI>"` | - **Bẫy 1** (mã có khoảng trắng/chữ thường, vd `"zm003"`): chuẩn hóa thành `"ZM003"` rồi tìm và bỏ.<br>- **Bẫy 4** (mã không có trong hàng chờ): giữ nguyên hàng chờ, trả về `"Không tìm thấy bài <MÃ_BÀI> trong hàng chờ."`.<br>- **Bẫy 5** (bỏ bài cuối): cập nhật `tail` lùi về node đứng trước để bài thêm sau không bị nối vào node đã gỡ. |
| `to_lines()` | Không có tham số | `list[str]`: danh sách các dòng dạng `"<stt>. <MÃ_BÀI> - <TÊN_BÀI>"` đánh số từ `1` theo thứ tự từ `head` đến `tail` | - Hàng chờ rỗng: trả về `["Hàng chờ đang trống."]`. |

## 2. Giải pháp cho remove_song

- **Những node cần theo dõi khi duyệt:** cần hai con trỏ `prev` (khởi tạo `None`, lưu node đứng ngay trước `current`) và `current` (khởi tạo `self.head`, dùng để duyệt qua từng node). Do đây là danh sách liên kết đơn, từ `current` không thể quay ngược lại node trước nó nên phải giữ `prev` để nối lại liên kết khi gỡ `current`.
- **Khi nào sửa `head`:** khi node cần bỏ nằm ở đầu danh sách (`prev is None`, tức `current is self.head`). Khi đó gán `self.head = current.next`.
- **Khi nào sửa `tail`:** khi node cần bỏ là node cuối danh sách (`current is self.tail`). Khi đó gán `self.tail = prev` (nếu danh sách chỉ có 1 phần tử thì `prev` là `None`, nên cả `head` và `tail` đều trở về `None`).

Hình vẽ ba trường hợp (bỏ bài đầu, bỏ bài giữa, bỏ bài cuối) và các liên kết phải sửa:

```text
1) Bỏ bài đầu (ZM001): prev = None, current = Node(ZM001)
   Trước:
   head ──▶ [ZM001] ──▶ [ZM002] ──▶ [ZM003] ──▶ None
                                      ▲
                                     tail

   Sửa: head = current.next
   Sau:
   head ──▶ [ZM002] ──▶ [ZM003] ──▶ None
                          ▲
                         tail


2) Bỏ bài giữa (ZM002): prev = Node(ZM001), current = Node(ZM002)
   Trước:
   head ──▶ [ZM001] ──▶ [ZM002] ──▶ [ZM003] ──▶ None
              prev      current       ▲
                                     tail

   Sửa: prev.next = current.next
   Sau:
   head ──▶ [ZM001] ──────────────▶ [ZM003] ──▶ None
                                      ▲
                                     tail


3) Bỏ bài cuối (ZM003): prev = Node(ZM002), current = Node(ZM003)
   Trước:
   head ──▶ [ZM001] ──▶ [ZM002] ──▶ [ZM003] ──▶ None
                          prev      current / tail

   Sửa: prev.next = current.next (None)  và  tail = prev
   Sau:
   head ──▶ [ZM001] ──▶ [ZM002] ──▶ None
                          ▲
                         tail
```

## 3. Mã giả

### add_song

```text
HÀM add_song(code, title):
    clean_code  ← xóa khoảng trắng hai đầu của code rồi chuyển thành chữ hoa
    clean_title ← xóa khoảng trắng hai đầu của title

    // Kiểm tra trùng mã (Bẫy 2)
    current ← head
    TRONG KHI current ≠ None:
        nếu mã bài trong current.value == clean_code:
            TRẢ VỀ "Bài " + clean_code + " đã có trong hàng chờ."
        current ← current.next

    // Tạo node mới và nối vào cuối danh sách trong O(1)
    song ← clean_code + " - " + clean_title
    new_node ← Node(song)
    NẾU head == None:
        head ← new_node
        tail ← new_node
    NGƯỢC LẠI:
        tail.next ← new_node
        tail ← new_node

    size ← size + 1
    TRẢ VỀ "Đã thêm: " + song
```

### remove_song

```text
HÀM remove_song(code):
    clean_code ← xóa khoảng trắng hai đầu của code rồi chuyển thành chữ hoa
    prev ← None
    current ← head

    TRONG KHI current ≠ None:
        nếu mã bài trong current.value == clean_code:
            NẾU prev == None:
                head ← current.next        // Bỏ bài đầu
            NGƯỢC LẠI:
                prev.next ← current.next   // Bỏ bài giữa hoặc cuối

            NẾU current == tail:
                tail ← prev                // Cập nhật tail khi bỏ bài cuối

            size ← size - 1
            TRẢ VỀ "Đã bỏ: " + current.value

        prev ← current
        current ← current.next

    TRẢ VỀ "Không tìm thấy bài " + clean_code + " trong hàng chờ."
```

## 4. Big-O thời gian (n là số bài đang chờ)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | $O(n)$ (nối cuối là $O(1)$) | Phải duyệt tối đa $n$ node từ `head` để kiểm tra trùng mã (Bẫy 2); thao tác gắn `new_node` vào `tail` tốn $O(1)$. |
| `play_next` | $O(1)$ | Chỉ lấy giá trị tại `head`, dời `head = head.next` và cập nhật `tail`, `size`, không cần duyệt danh sách. |
| `remove_song` | $O(n)$ | Trong trường hợp xấu nhất (bài nằm cuối hoặc không có trong hàng chờ), phải duyệt toàn bộ $n$ node; việc nối lại con trỏ tốn $O(1)$. |
| `to_lines` | $O(n)$ | Duyệt lần lượt tất cả $n$ node từ `head` đến `tail` để tạo từng dòng hiển thị. |

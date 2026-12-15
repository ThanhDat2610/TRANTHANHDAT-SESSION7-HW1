"""Hàng chờ phát nhạc: danh sách liên kết đơn, mỗi node giữ một chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PlayQueue:
    def __init__(self):
        self.head = None    # bài sẽ phát tiếp theo
        self.tail = None    # bài cuối hàng chờ
        self.size = 0       # số bài đang chờ

    def add_song(self, code, title):
        """Thêm một bài vào cuối hàng chờ. Trả về thông báo (xem đề, mục 2.1)."""
        clean_code = code.strip().upper()
        clean_title = title.strip()

        # Duyệt kiểm tra trùng mã bài trong hàng chờ (Bẫy 2)
        current = self.head
        while current is not None:
            if current.value.split(" - ", 1)[0] == clean_code:
                return f"Bài {clean_code} đã có trong hàng chờ."
            current = current.next

        song = f"{clean_code} - {clean_title}"
        new_node = Node(song)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node  # nối node mới vào cuối danh sách
            self.tail = new_node       # cập nhật tail trỏ tới node mới

        self.size += 1
        return f"Đã thêm: {song}"

    def play_next(self):
        """Lấy bài ở đầu hàng chờ ra để phát. Trả về thông báo (xem đề, mục 2.2)."""
        if self.head is None:
            return "Hàng chờ đang trống, không có bài để phát."

        song = self.head.value
        self.head = self.head.next  # dời head sang bài kế tiếp

        if self.head is None:
            self.tail = None        # hàng chờ vừa hết bài nên tail cũng phải về None

        self.size -= 1
        return f"Đang phát: {song}"

    def remove_song(self, code):
        """Bỏ bài có mã code khỏi hàng chờ. Trả về thông báo (xem đề, mục 2.3)."""
        clean_code = code.strip().upper()
        prev = None
        current = self.head

        while current is not None:
            if current.value.split(" - ", 1)[0] == clean_code:
                if prev is None:
                    self.head = current.next  # bỏ node đầu: dời head sang node kế
                else:
                    prev.next = current.next  # bỏ node giữa/cuối: nối prev vượt qua current

                if current is self.tail:
                    self.tail = prev          # bỏ node cuối: lùi tail về prev (hoặc None nếu rỗng)

                self.size -= 1
                return f"Đã bỏ: {current.value}"

            prev = current
            current = current.next

        return f"Không tìm thấy bài {clean_code} trong hàng chờ."

    def to_lines(self):
        """Trả về list các dòng hiển thị hàng chờ (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Hàng chờ đang trống."]

        lines = []
        current = self.head
        index = 1
        while current is not None:
            lines.append(f"{index}. {current.value}")
            current = current.next
            index += 1
        return lines


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)

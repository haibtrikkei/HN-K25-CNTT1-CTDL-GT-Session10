class Book:
    def __init__(self, id, name, publisher):
        self.id = id
        self.name = name
        self.publisher = publisher

class Node:
    def __init__(self, data:Book):
        self.data = data
        self.next = None


class LinkedListBook:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def push(self, data: Book):
        new_book = Node(data)

        if self.tail is None:
            self.head = self.tail = new_book
        else:
            new_book.next = self.head
            self.head = new_book

        self.size += 1

    def pop(self):
        if self.head is None:
            return None

        book = self.head.data
        self.head = self.head.next
        self.size -= 1
        if self.head is None:
            self.tail = None

        return book

    def peek(self):
        if self.head is None:
            return None
        return self.head.data

    def _size(self):
        return self.size



b1 = Book(1, "Lập trình Python", "NXB Giáo Dục")
b2 = Book(2, "Lập trình Java", "NXB Tuổi Trẻ")
b3 = Book(3, "Lập trình PHP", "NXB Minh Khai")

ds = LinkedListBook()
ds.push(b1)
ds.push(b2)
ds.push(b3)

print("Tổng số sách: ", ds._size())
print("\nCác sách: ")

while ds.peek() is not None:
    book = ds.pop()
    print(f"Mã sách: {book.id} - Tên sách: {book.name} - Nhà xuất bản: {book.publisher}")
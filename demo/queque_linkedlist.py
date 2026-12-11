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

    def enqueue(self, data):
        new_book = Node(data)

        if self.tail is None:
            self.head = self.tail = new_book
        else:
            self.tail.next = new_book
            self.tail = new_book
        self.size += 1

    def dequeue(self):
        if self.head is None:
            return Node

        book = self.head.data
        self.head = self.head.next

        if self.head is None:
            self.tail = None
        self.size -= 1

        return book

    def _size(self):
        return self.size

b1 = Book(1, "Lập trình Python", "NXB Giáo Dục")
b2 = Book(2, "Lập trình Java", "NXB Tuổi Trẻ")
b3 = Book(3, "Lập trình PHP", "NXB Minh Khai")

ds = LinkedListBook()
ds.enqueue(b3)
ds.enqueue(b2)
ds.enqueue(b1)

print("Tổng số sách: ", ds._size())

print("\nSách")
book = ds.dequeue()
print(f"Mã sách: {book.id} - Tên sách: {book.name} - Nhà xuất bản: {book.publisher}")
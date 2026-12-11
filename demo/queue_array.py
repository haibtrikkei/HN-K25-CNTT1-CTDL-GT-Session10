class Book:
    def __init__(self, id, name, publisher):
        self.id = id
        self.name = name
        self.publisher = publisher

class QueueArray:
    def __init__(self):
        self.data = []

    def enqueu(self, data: Book):
        self.data.append(data)


    def dequeue(self):
        if len(self.data) == 0:
            return None
        return self.data.pop(0)


b1 = Book(1, "Lập trình Python", "NXB Giáo Dục")
b2 = Book(2, "Lập trình Java", "NXB Tuổi Trẻ")
b3 = Book(3, "Lập trình PHP", "NXB Minh Khai")

ds = QueueArray()
ds.enqueu(b1)
ds.enqueu(b2)
ds.enqueu(b3)

book = ds.dequeue()
print("Sách: ")
print(f"Mã sách: {book.id} - Tên sách: {book.name} - Nhà xuất bản: {book.publisher}")
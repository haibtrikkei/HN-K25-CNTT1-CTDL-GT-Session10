# Stack: Vào sau ra trước
# Mảng: Thêm cuối: append() và lấy cuối [-1]

class Book:
    def __init__(self, id, name, publisher):
        self.id = id
        self.name = name
        self.publisher = publisher

class StackArray:
    def __init__(self):
        self.data = []

    def push(self, item: Book):
        self.data.append(item)

    # Lấy ra phần tử vào sau cùng và xóa khỏi danh sách
    def pop(self):
        if len(self.data) == 0:
            # print("Danh sách rỗng")
            return None
        return self.data.pop()

    # Lấy ra phần tử thêm vào sau cùng nhưng không xóa khỏi danh sách
    def peek(self):
        if len(self.data) == 0:
            # print("Danh sách rỗng")
            return None
        return self.data[-1]
        

    def _size(self):
        return len(self.data)

    def is_empty(self):
        return len(self.data)==0


b1 = Book(1, "Lập trình Python", "NXB Giáo Dục")
b2 = Book(2, "Lập trình Java", "NXB Tuổi Trẻ")
b3 = Book(3, "Lập trình PHP", "NXB Minh Khai")

ds = StackArray()

ds.push(b1)
ds.push(b2)
ds.push(b3)


print("Tổng số sách: ",ds._size())
print("Các sách: ")
while ds.peek() is not None:
    book = ds.pop()
    print(f"Mã sách: {book.id} - Tên sách: {book.name} - Nhà xuất bản: {book.publisher}")
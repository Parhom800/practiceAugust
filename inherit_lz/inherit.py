class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def get_info(self):
        return f"Название: {self.title}, Автор: {self.author}, Год: {self.year}"

    def is_actual(self):
        current_year = 2025
        return (current_year - self.year) <= 5


class EBook(Book):
    def __init__(self, title, author, year, file_size, file_format, available=True, free=False):
        super().__init__(title, author, year)
        self.file_size = file_size
        self.format = file_format
        self.available = available
        self.free = free

    def is_available(self):
        return self.available

    def is_free(self):
        return self.free

    def get_info(self):
        base_info = super().get_info()
        return f"{base_info}, Размер: {self.file_size}MB, Формат: {self.format}"

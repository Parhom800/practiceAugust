from inherit import Book, EBook

# book
book1 = Book("Чума", "Альбер Камю", 1947)
print(book1.get_info())
print("Актуальна?" , "Да" if book1.is_actual() else "Нет")

print("*" * 40)

# ebook
ebook1 = EBook("Первый человек", "Альбер Камю", 1959, 10, "PDF", available=True, free=True)
print(ebook1.get_info())
print("Доступна?", "Да" if ebook1.is_available() else "Нет")
print("Бесплатна?", "Да" if ebook1.is_free() else "Нет")
print("Актуальна?", "Да" if ebook1.is_actual() else "Нет")


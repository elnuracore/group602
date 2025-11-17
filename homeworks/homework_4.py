class Book:
    # Атрибут класса: формат по умолчанию
    default_format = "бумажная"

    def __init__(self, title, author, pages, format=None):
        self.title = title
        self.author = author
        self.pages = int(pages)
        self.format = format if format is not None else Book.default_format

    # -------------------------------------------
    # __str__: красивый вывод
    # -------------------------------------------
    def __str__(self):
        """
        Возвращает красивую строку при print(book)
        """
        return f'"{self.title}" — {self.author}, {self.pages} стр.'

    # -------------------------------------------
    # __len__: количество страниц
    # -------------------------------------------
    def __len__(self):
        """
        Возвращает количество страниц через len(book)
        """
        return self.pages

    # -------------------------------------------
    # __add__: сложение страниц двух книг
    # -------------------------------------------
    def __add__(self, other):
        """
        Возвращает строку: "Вместе: XXX страниц"
        """
        if isinstance(other, Book):
            total = self.pages + other.pages
            return f"Вместе: {total} страниц"
        return NotImplemented

    # -------------------------------------------
    # __eq__: сравнение по количеству страниц
    # -------------------------------------------
    def __eq__(self, other):
        """
        Книги равны, если у них одинаковое количество страниц
        """
        if isinstance(other, Book):
            return self.pages == other.pages
        return NotImplemented

    # -------------------------------------------
    # __getitem__: доступ по индексу — глава
    # -------------------------------------------
    def __getitem__(self, item):
        """
        book[3] → "Глава 3: содержание книги 'Название'"
        """
        return f"Глава {item}: содержание книги '{self.title}'"

    # -------------------------------------------
    # @classmethod: создание объекта из строки
    # -------------------------------------------
    @classmethod
    def from_string(cls, s):
        """
        Принимает строку вида:
        'Мастер и Маргарита, М. Булгаков, 480'
        → создает объект Book
        """
        title, author, pages = s.split(", ")
        return cls(title, author, int(pages))

    # -------------------------------------------
    # @staticmethod: проверка, толстая ли книга
    # -------------------------------------------
    @staticmethod
    def is_thick(pages):
        """
        Возвращает True, если страниц больше 500
        """
        return pages > 500


# ===================================================
#                   ТЕСТЫ
# ===================================================
if __name__ == "__main__":

    # Обычное создание
    book1 = Book("1984", "Дж. Оруэлл", 328)

    # Через classmethod
    book2 = Book.from_string("Гарри Поттер, Дж. Роулинг, 400")

    print(book1)                       # "1984" — Дж. Оруэлл, 328 стр.
    print(len(book1))                  # 328
    print(book1 + book2)               # Вместе: 728 страниц
    print(book1 == book2)              # False
    print(book1[5])                    # Глава 5: содержание книги '1984'

    # staticmethod
    print(Book.is_thick(600))          # True
    print(Book.is_thick(300))          # False

    # формат по умолчанию
    book3 = Book("Python", "Гвидо", 200)
    print(book3.format)                # бумажная

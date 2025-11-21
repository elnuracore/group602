import sqlite3

connect = sqlite3.connect('library.db')
cursor = connect.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(50) NOT NULL,
    author VARCHAR(50) NOT NULL,
    year INTEGER,
    genre TEXT,
    available INTEGER DEFAULT 1
    )
''')
connect.commit()


def add_book(title, author, year, genre, available=1):
    cursor.execute(
        'INSERT INTO books(title, author, year, genre, available) VALUES (?, ?, ?, ?, ?)',
        (title, author, year, genre, available)
    )
    connect.commit()
    print("📚 Книга добавлена!")


def list_books():
    cursor.execute('SELECT id, title, author FROM books')
    books = cursor.fetchall()
    print("📘 Список книг:")
    for b in books:
        print(b)


def detail_book(id):
    cursor.execute('SELECT * FROM books WHERE id = ?', (id,))
    book = cursor.fetchone()
    print("📖 Детали книги:", book)


def update_book_title(id, new_title):
    cursor.execute(
        'UPDATE books SET title = ? WHERE id = ?',
        (new_title, id)
    )
    connect.commit()
    print("✏️ Название обновлено!")


def delete_book(id):
    cursor.execute('DELETE FROM books WHERE id = ?', (id,))
    connect.commit()
    print("🗑️ Книга удалена!")


add_book("Harry Potter", "J. K. Rowling", 1997, "Fantasy")
add_book("1984", "George Orwell", 1949, "Dystopia")
list_books()
detail_book(1)
update_book_title(2, "Nineteen Eighty-Four")
delete_book(1)

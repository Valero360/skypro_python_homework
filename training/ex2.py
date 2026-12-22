from book import Book

library = [
    Book("Война и мир", "Лев Толстой"),
    Book("Мастер и Маргарита", "Михаил Булгаков"),
    Book("Преступление и наказание", "Фёдор Достоевский"),
]

for book in library:
    print(f"{book.title} - {book.author}")

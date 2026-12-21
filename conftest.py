import pytest

from main import BooksCollector

@pytest.fixture
def default_books_collector():
    default_books_collector = BooksCollector()
    
    return default_books_collector

@pytest.fixture
def books_collector_with_books():
    detective_book = 'Шерлок Холмс'
    detective_genre = 'Детективы'
    fantasy_book = 'Гарри Поттер'
    fantasy_genre = 'Фантастика'

    books_collector_with_books = BooksCollector()
    books_collector_with_books.add_new_book(detective_book)
    books_collector_with_books.set_book_genre(detective_book, detective_genre)
    books_collector_with_books.add_new_book(fantasy_book)
    books_collector_with_books.set_book_genre(fantasy_book, fantasy_genre)

    return books_collector_with_books

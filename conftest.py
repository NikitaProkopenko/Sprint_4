import pytest
import constants as const

from main import BooksCollector

@pytest.fixture
def default_books_collector():
    default_books_collector = BooksCollector()
    
    return default_books_collector

@pytest.fixture
def books_collector_with_books():
    
    books_collector_with_books = BooksCollector()
    books_collector_with_books.add_new_book(const.DETECTIVE_BOOK)
    books_collector_with_books.set_book_genre(const.DETECTIVE_BOOK, const.DETECTIVE_GENRE)
    books_collector_with_books.add_new_book(const.FANTASY_BOOK)
    books_collector_with_books.set_book_genre(const.FANTASY_BOOK, const.FANTASY_GENRE)

    return books_collector_with_books

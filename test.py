import pytest

class TestBooksCollector:

    def test_default_books_collector_contains_empty_books_genre_dictionary(self, default_books_collector):
        assert default_books_collector.books_genre == {}

    def test_default_books_collector_contains_empty_favorites_list(self, default_books_collector):
        empty_list = []
        assert default_books_collector.favorites == empty_list

    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_default_books_collector_genre_list_contains_default_genre(self, default_books_collector, genre):
        assert genre in default_books_collector.genre

    @pytest.mark.parametrize('genre_age_rating', ['Ужасы', 'Детективы'])
    def test_default_books_collector_age_rating_contains_age_rating_genre(self, default_books_collector, genre_age_rating):
        assert genre_age_rating in default_books_collector.genre_age_rating

    def test_add_new_book_adds_book_to_dictionary(self, default_books_collector):
        book = 'Шерлок Холмс'
        default_books_collector.add_new_book(book)
        assert book in default_books_collector.books_genre

    def test_add_new_book_added_book_with_empty_genre(self, default_books_collector):
        book = 'Шерлок Холмс'
        default_books_collector.add_new_book(book)
        assert default_books_collector.books_genre[book] == ''

    def test_set_book_genre_sets_genre_for_book(self, default_books_collector):
        book = 'Шерлок Холмс'
        genre = 'Детективы'
        default_books_collector.add_new_book(book)
        default_books_collector.set_book_genre(book, genre)
        assert default_books_collector.books_genre[book] == genre

    def test_get_book_genre_return_genre_for_book(self, books_collector_with_books):
        book = 'Шерлок Холмс'
        genre = 'Детективы'
        assert books_collector_with_books.get_book_genre(book) == genre

    def test_get_books_with_specific_genre_return_books_list_for_genre(self, books_collector_with_books):
        book = 'Шерлок Холмс'
        genre = 'Детективы'
        assert books_collector_with_books.get_books_with_specific_genre(genre) == [book]

    def test_get_books_genre_return_dictionary(self, books_collector_with_books):
        detective_book = 'Шерлок Холмс'
        detective_genre = 'Детективы'
        fantasy_book = 'Гарри Поттер'
        fantasy_genre = 'Фантастика'
        assert books_collector_with_books.get_books_genre() == {detective_book: detective_genre, fantasy_book: fantasy_genre}

    def test_get_books_for_children_return_list_of_children_books(self, books_collector_with_books):
        fantasy_book = 'Гарри Поттер'
        detective_book = 'Шерлок Холмс'
        assert fantasy_book in books_collector_with_books.get_books_for_children() and detective_book not in books_collector_with_books.get_books_for_children()

    def test_add_book_in_favorites_adds_book_to_list(self, books_collector_with_books):
        book = 'Шерлок Холмс'
        books_collector_with_books.add_book_in_favorites(book)
        assert book in books_collector_with_books.favorites

    def test_delete_book_from_favorites_remove_book_from_list(self, books_collector_with_books):
        book = 'Шерлок Холмс'
        books_collector_with_books.add_book_in_favorites(book)
        books_collector_with_books.delete_book_from_favorites(book)
        assert book not in books_collector_with_books.favorites

    def test_get_list_of_favorites_books_returns_favorites_list(self, books_collector_with_books):
        assert books_collector_with_books.get_list_of_favorites_books() == books_collector_with_books.favorites

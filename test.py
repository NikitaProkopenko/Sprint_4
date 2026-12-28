import pytest
import constants as const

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
        default_books_collector.add_new_book(const.DETECTIVE_BOOK)
        assert const.DETECTIVE_BOOK in default_books_collector.books_genre

    def test_add_new_book_added_book_with_empty_genre(self, default_books_collector):
        default_books_collector.add_new_book(const.DETECTIVE_BOOK)
        assert default_books_collector.books_genre[const.DETECTIVE_BOOK] == ''

    def test_set_book_genre_sets_genre_for_book(self, default_books_collector):
        default_books_collector.add_new_book(const.DETECTIVE_BOOK)
        default_books_collector.set_book_genre(const.DETECTIVE_BOOK, const.DETECTIVE_GENRE)
        assert default_books_collector.books_genre[const.DETECTIVE_BOOK] == const.DETECTIVE_GENRE

    def test_get_book_genre_return_genre_for_book(self, books_collector_with_books):
        assert books_collector_with_books.get_book_genre(const.DETECTIVE_BOOK) == const.DETECTIVE_GENRE

    def test_get_books_with_specific_genre_return_books_list_for_genre(self, books_collector_with_books):
        assert books_collector_with_books.get_books_with_specific_genre(const.DETECTIVE_GENRE) == [const.DETECTIVE_BOOK]

    def test_get_books_genre_return_dictionary(self, books_collector_with_books):
        assert books_collector_with_books.get_books_genre() == {const.DETECTIVE_BOOK: const.DETECTIVE_GENRE, const.FANTASY_BOOK: const.FANTASY_GENRE}

    def test_get_books_for_children_return_list_of_children_books(self, books_collector_with_books):
        assert const.FANTASY_BOOK in books_collector_with_books.get_books_for_children() and const.DETECTIVE_BOOK not in books_collector_with_books.get_books_for_children()

    def test_add_book_in_favorites_adds_book_to_list(self, books_collector_with_books):
        books_collector_with_books.add_book_in_favorites(const.DETECTIVE_BOOK)
        assert const.DETECTIVE_BOOK in books_collector_with_books.favorites

    def test_delete_book_from_favorites_remove_book_from_list(self, books_collector_with_books):
        books_collector_with_books.add_book_in_favorites(const.DETECTIVE_BOOK)
        books_collector_with_books.delete_book_from_favorites(const.DETECTIVE_BOOK)
        assert const.DETECTIVE_BOOK not in books_collector_with_books.favorites

    def test_get_list_of_favorites_books_returns_favorites_list(self, books_collector_with_books):
        assert books_collector_with_books.get_list_of_favorites_books() == books_collector_with_books.favorites

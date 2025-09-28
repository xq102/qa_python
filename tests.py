import pytest
from main import BooksCollector

# Тесты для метода add_new_book
class TestAddNewBook:

    def test_add_new_book_success(self):
        collector = BooksCollector()
        collector.add_new_book("Гарри Поттер")
        assert "Гарри Поттер" in collector.books_genre
        assert collector.books_genre["Гарри Поттер"] == ""

    def test_add_new_book_name_too_long_failed(self):
        collector = BooksCollector()
        long_name = "A" * 41
        collector.add_new_book(long_name)
        assert long_name not in collector.books_genre

    def test_add_new_book_name_empty_failed(self):
        collector = BooksCollector()
        collector.add_new_book("")
        assert "" not in collector.books_genre

    @pytest.mark.parametrize("name", ["Война и мир", "1984", "Мастер и Маргарита"])
    def test_add_new_book_multiple_names_success(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name in collector.books_genre


# Тесты для метода set_book_genre
class TestSetBookGenre:

    def test_set_book_genre_success(self):
        collector = BooksCollector()
        collector.add_new_book("Тёмные alley")
        collector.set_book_genre("Тёмные alley", "Фантастика")
        assert collector.get_book_genre("Тёмные alley") == "Фантастика"

    def test_set_book_genre_not_in_list_failed(self):
        collector = BooksCollector()
        collector.add_new_book("Тёмные alley")
        collector.set_book_genre("Тёмные alley", "Боевик")
        assert collector.get_book_genre("Тёмные alley") != "Боевик"

    def test_set_book_genre_book_not_added_failed(self):
        collector = BooksCollector()
        collector.set_book_genre("Тёмные alley", "Фантастика")
        assert collector.get_book_genre("Тёмные alley") is None


# Тесты для метода get_book_genre
class TestGetBookGenre:

    def test_get_book_genre_success(self):
        collector = BooksCollector()
        collector.add_new_book("Тёмные alley")
        collector.set_book_genre("Тёмные alley", "Фантастика")
        assert collector.get_book_genre("Тёмные alley") == "Фантастика"

    def test_get_book_genre_not_found_returns_none(self):
        collector = BooksCollector()
        assert collector.get_book_genre("Неизвестная книга") is None

    def test_get_book_genre_no_genre_set_returns_empty_string(self):
        collector = BooksCollector()
        collector.add_new_book("Тёмные alley")
        assert collector.get_book_genre("Тёмные alley") == ""


# Тесты для метода get_books_with_specific_genre
class TestGetBooksWithSpecificGenre:

    def test_get_books_with_specific_genre_success(self):
        collector = BooksCollector()
        collector.add_new_book("Книга1")
        collector.add_new_book("Книга2")
        collector.set_book_genre("Книга1", "Фантастика")
        collector.set_book_genre("Книга2", "Фантастика")
        result = collector.get_books_with_specific_genre("Фантастика")
        assert "Книга1" in result
        assert "Книга2" in result
        assert len(result) == 2


# Тесты для метода get_books_genre
class TestGetBooksGenre:

    def test_get_books_genre_returns_current_dict(self):
        collector = BooksCollector()
        collector.add_new_book("Книга1")
        collector.set_book_genre("Книга1", "Фантастика")
        result = collector.get_books_genre()
        assert result == {"Книга1": "Фантастика"}


# Тесты для метода get_books_for_children
class TestGetBooksForChildren:

    def test_get_books_for_children_success(self):
        collector = BooksCollector()
        collector.add_new_book("Сказка")
        collector.add_new_book("Ужасы")
        collector.set_book_genre("Сказка", "Мультфильмы")
        collector.set_book_genre("Ужасы", "Ужасы")
        result = collector.get_books_for_children()
        assert "Сказка" in result
        assert "Ужасы" not in result


# Тесты для метода add_book_in_favorites
class TestAddBookInFavorites:

    def test_add_book_in_favorites_success(self):
        collector = BooksCollector()
        collector.add_new_book("Марсианские хроники")
        collector.add_book_in_favorites("Марсианские хроники")
        assert "Марсианские хроники" in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_not_in_books_genre_failed(self):
        collector = BooksCollector()
        collector.add_book_in_favorites("Марсианские хроники")
        assert "Марсианские хроники" not in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_duplicate_failed(self):
        collector = BooksCollector()
        collector.add_new_book("Марсианские хроники")
        collector.add_book_in_favorites("Марсианские хроники")
        collector.add_book_in_favorites("Марсианские хроники")
        assert collector.favorites.count("Марсианские хроники") == 1


# Тесты для метода delete_book_from_favorites
class TestDeleteBookFromFavorites:

    def test_delete_book_from_favorites_success(self):
        collector = BooksCollector()
        collector.add_new_book("Марсианские хроники")
        collector.add_book_in_favorites("Марсианские хроники")
        collector.delete_book_from_favorites("Марсианские хроники")
        assert "Марсианские хроники" not in collector.get_list_of_favorites_books()


# Тесты для метода get_list_of_favorites_books
class TestGetListOfFavoritesBooks:

    def test_get_list_of_favorites_books_empty_initially(self):
        collector = BooksCollector()
        assert collector.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books_returns_correct_list(self):
        collector = BooksCollector()
        collector.add_new_book("Марсианские хроники")
        collector.add_book_in_favorites("Марсианские хроники")
        result = collector.get_list_of_favorites_books()
        assert result == ["Марсианские хроники"]
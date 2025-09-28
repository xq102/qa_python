# Проект: Тестирование BooksCollector

## Описание
Этот проект реализует юнит-тесты для класса `BooksCollector`, который позволяет:
- Добавлять книги в коллекцию.
- Устанавливать жанр книги.
- Добавлять книги в избранное.
- Получать список книг по жанрам.
- Получать список книг, подходящих детям.

## Тесты

### Метод `add_new_book`
- `test_add_new_book_success` — проверяет добавление книги с корректным названием.
- `test_add_new_book_name_too_long_failed` — проверяет, что книга с длинным названием не добавляется.
- `test_add_new_book_name_empty_failed` — проверяет, что пустое название не добавляется.
- `test_add_new_book_multiple_names_success` — параметризованный тест на добавление нескольких книг.

### Метод `set_book_genre`
- `test_set_book_genre_success` — проверяет установку жанра, если книга и жанр корректны.
- `test_set_book_genre_not_in_list_failed` — проверяет, что нельзя установить жанр, которого нет в списке.
- `test_set_book_genre_book_not_added_failed` — проверяет, что нельзя установить жанр книге, которой нет в списке.

### Метод `get_book_genre`
- `test_get_book_genre_success` — проверяет, что возвращается установленный жанр.
- `test_get_book_genre_not_found_returns_none` — проверяет, что возвращается `None`, если книги нет.
- `test_get_book_genre_no_genre_set_returns_empty_string` — проверяет, что возвращается пустая строка, если жанр не установлен.

### Метод `get_books_with_specific_genre`
- `test_get_books_with_specific_genre_success` — проверяет, что возвращается список книг с указанным жанром.

### Метод `get_books_genre`
- `test_get_books_genre_returns_current_dict` — проверяет, что возвращается текущий словарь `books_genre`.

### Метод `get_books_for_children`
- `test_get_books_for_children_success` — проверяет, что возвращаются только книги без возрастного рейтинга.

### Метод `add_book_in_favorites`
- `test_add_book_in_favorites_success` — проверяет добавление книги в избранное.
- `test_add_book_in_favorites_not_in_books_genre_failed` — проверяет, что нельзя добавить в избранное книгу, которой нет в списке.
- `test_add_book_in_favorites_duplicate_failed` — проверяет, что нельзя дважды добавить одну и ту же книгу в избранное.

### Метод `delete_book_from_favorites`
- `test_delete_book_from_favorites_success` — проверяет удаление книги из избранного.

### Метод `get_list_of_favorites_books`
- `test_get_list_of_favorites_books_empty_initially` — проверяет, что при старте список избранных пуст.
- `test_get_list_of_favorites_books_returns_correct_list` — проверяет, что возвращается правильный список избранных книг.
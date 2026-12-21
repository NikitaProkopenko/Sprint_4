# Sprint_4

**Тест 1**\
`test_default_books_collector_contains_empty_books_genre_dictionary`\
Проверяет, что дефолтный books_collector содержит пустой словарь books_genre

**Тест 2**\
`test_default_books_collector_contains_empty_favorites_list`\
Проверяет, что дефолтный books_collector содержит пустой список favorites

**Тест 3**\
***Параметризованный тест***\
`test_default_books_collector_genre_list_contains_default_genre`\
Проверяет, что дефолтный books_collector содержит дефолтные жанры

**Тест 4**\
***Параметризованный тест***\
`test_default_books_collector_age_rating_contains_age_rating_genre`\
Проверяет, что дефолтный books_collector содержит дефолтные жанры возрастного рейтинга

**Тест 5**\
`test_add_new_book_adds_book_to_dictionary`\
Проверяет добавление новой книги в словарь books_genre

**Тест 6**\
`test_add_new_book_added_book_with_empty_genre`\
Проверяет, что добавление книги в словарь books_genre происходит с пустым значением жанра

**Тест 7**\
`test_set_book_genre_sets_genre_for_book`\
Проверяет добавление значения жанра в словарь books_genre по названию книги

**Тест 8**\
`test_get_book_genre_return_genre_for_book`\
Проверяет получение жанра книги по её названию

**Тест 9**\
`test_get_books_with_specific_genre_return_books_list_for_genre`\
Проверяет получение списка книг по конкретному жанру

**Тест 10**\
`test_get_books_genre_return_dictionary`\
Проверяет получение словаря книг с жанром из заполненного коллектора книг

**Тест 11**\
`test_get_books_for_children_return_list_of_children_books`\
Проверяет получение списка книг отфильтрованных для детей

**Тест 12**\
`test_add_book_in_favorites_adds_book_to_list`\
Проверяет добавление книги в список избранных

**Тест 13**\
`test_delete_book_from_favorites_remove_book_from_list`\
Проверяет удаление книги из списка избранных

**Тест 14**\
`test_get_list_of_favorites_books_returns_favorites_list`\
Проверяет получение списка избранных книг
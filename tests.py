import pytest


from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь, который нам возвращает метод, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    
    def test_init_creates_empty_books_genre(self):
        collector = BooksCollector()

        assert collector.get_books_genre() == {}

    @pytest.mark.parametrize('name', ['А', 'Ася', 'А' * 40])
    def test_add_new_book_valid_name_adds_book(self, name):
        collector = BooksCollector()

        collector.add_new_book(name)

        assert name in collector.get_books_genre()

    def test_add_new_book_41_chars_name_does_not_add_book(self):
        collector = BooksCollector()

        name = 'Б' * 41
        collector.add_new_book(name)

        assert name not in collector.get_books_genre()

    @pytest.mark.parametrize('name, genre', [('Хамелеон', 'Комедии'), ('Приключения Шерлока Холмса', 'Детективы'), ('Лошадиная фамилия', 'Комедии')])
    def test_set_book_genre_sets_valid_genre(self, name, genre):
        collector = BooksCollector()

        collector.add_new_book(name)
        collector.set_book_genre(name, genre)

        assert collector.get_book_genre(name) == genre

    @pytest.mark.parametrize('name', ['Репка', 'Теремок', 'Кот в сапогах'])
    def test_get_book_genre_returns_empty_string_for_book_without_genre(self, name):
        collector = BooksCollector()

        collector.add_new_book(name)

        assert collector.get_book_genre(name) == ''

    def test_get_books_with_specific_genre_returns_comedies_books(self):
        collector = BooksCollector()

        collector.add_new_book('Хамелеон')
        collector.add_new_book('Приключения Шерлока Холмса')
        collector.add_new_book('Лошадиная фамилия')
        collector.set_book_genre('Хамелеон', 'Комедии')
        collector.set_book_genre('Приключения Шерлока Холмса', 'Детективы')
        collector.set_book_genre('Лошадиная фамилия', 'Комедии')

        result = collector.get_books_with_specific_genre('Комедии')

        assert set(result) == {'Лошадиная фамилия', 'Хамелеон'}

    @pytest.mark.parametrize('name, genre', [('Хамелеон', 'Комедии'), ('Приключения Шерлока Холмса', 'Детективы'), ('Лошадиная фамилия', 'Комедии')])
    def test_get_books_genre_returns_dict_with_added_book(self, name, genre):
        collector = BooksCollector()

        collector.add_new_book(name)
        collector.set_book_genre(name, genre)

        result = collector.get_books_genre()

        assert result == {name: genre}

    def test_get_books_for_children_returns_only_safe_genres(self):
        collector = BooksCollector()

        collector.add_new_book('Солярис')
        collector.add_new_book('Сияние')
        collector.add_new_book('Десять негритят')
        collector.add_new_book('Маша и Медведь')
        collector.add_new_book('Золотой телёнок')
        collector.add_new_book('Книга без жанра')

        collector.set_book_genre('Солярис', 'Фантастика')
        collector.set_book_genre('Сияние', 'Ужасы')
        collector.set_book_genre('Десять негритят', 'Детективы')
        collector.set_book_genre('Маша и Медведь', 'Мультфильмы')
        collector.set_book_genre('Золотой телёнок', 'Комедии')

        result = collector.get_books_for_children()

        assert set(result) == {'Солярис', 'Маша и Медведь', 'Золотой телёнок'}

    def test_add_book_in_favorites_adds_existing_book(self):
        collector = BooksCollector()

        collector.add_new_book('Колобок')
        collector.add_book_in_favorites('Колобок')

        assert 'Колобок' in collector.get_list_of_favorites_books()

    def test_delete_book_from_favorites_removes_book(self):
        collector = BooksCollector()

        collector.add_new_book('Двенадцать стульев')
        collector.add_book_in_favorites('Двенадцать стульев')
        collector.delete_book_from_favorites('Двенадцать стульев')

        assert 'Двенадцать стульев' not in collector.get_list_of_favorites_books()

    def test_get_list_of_favorites_books_returns_favorites_in_order(self):
        collector = BooksCollector()

        collector.add_new_book('Недоросль')
        collector.add_new_book('Манюня')
        collector.add_book_in_favorites('Недоросль')
        collector.add_book_in_favorites('Манюня')

        result = collector.get_list_of_favorites_books()

        assert result == ['Недоросль', 'Манюня'] 

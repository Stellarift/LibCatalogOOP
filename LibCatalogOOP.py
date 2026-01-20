class LibraryItem:
    def __init__(self, title, author, year):
       
        self._title = title
        self._author = author
        self._year = year
        self.__item_id = id(self)  #уникальный идентификатор 
        self.__is_checked_out = False

    #геттеры
    def get_title(self):
        return self._title

    def get_author(self):
        return self._author

    def get_year(self):
        return self._year

    def get_item_id(self):
        return self.__item_id

    def get_is_checked_out(self):
        return self.__is_checked_out

    def set_is_checked_out(self, value):
        if isinstance(value, bool):
            self.__is_checked_out = value
        else:
            raise ValueError("Значение должно быть True или False")


class Book(LibraryItem):
    def __init__(self, title, author, year, genre, page_count):
        
        super().__init__(title, author, year)
        self.genre = genre
        self.__page_count = page_count
        if self.__page_count < 1:
            raise ValueError("Количество страниц не может быть меньше 1")

    #геттер и сеттер для __page_count
    def get_page_count(self):
        return self.__page_count

    def set_page_count(self, page_count):
        if page_count < 1:
            raise ValueError("Количество страниц не может быть меньше 1")
        self.__page_count = page_count


class Magazine(LibraryItem):
    def __init__(self, title, author, year, issue_number):
        
        super().__init__(title, author, year)
        self._issue_number = issue_number

    def get_magazine_info(self):
        
        return f"Журнал: {self._title}, Выпуск: {self._issue_number}, Год: {self._year}"


class DVD(LibraryItem):
    #допустимые рейтинги
    VALID_RATINGS = {"G", "PG", "PG-13", "R", "NC-17"}

    def __init__(self, title, author, year, duration, rating):
        
        super().__init__(title, author, year)
        self.__duration = duration
        self.__rating = rating
        self.set_duration(duration)
        self.set_rating(rating)

    #геттеры
    def get_duration(self):
        return self.__duration

    def get_rating(self):
        return self.__rating

    #сеттер для продолжительности с валидацией
    def set_duration(self, duration):
        if not (1 <= duration <= 300):
            raise ValueError("Продолжительность должна быть от 1 до 300 минут")
        self.__duration = duration

    #сеттер для рейтинга с валидацией
    def set_rating(self, rating):
        if rating not in self.VALID_RATINGS:
            raise ValueError(f"Рейтинг должен быть один из: {', '.join(self.VALID_RATINGS)}")
        self.__rating = rating


if __name__ == "__main__":
    #создание объектов
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", 1225)
    magazine = Magazine("National Geographic", "National Geographic Society", 2023, 245)
    dvd = DVD("Интерстеллар", "Кристофер Нолан", 2014, 169, "PG-13")

    #проверка геттеров
    print(f"Книга: {book.get_title()}, автор: {book.get_author()}, страниц: {book.get_page_count()}")
    print(magazine.get_magazine_info())
    print(f"DVD: {dvd.get_title()}, продолжительность: {dvd.get_duration()} мин., рейтинг: {dvd.get_rating()}")

    #проверка сеттеров
    book.set_page_count(1300)
    print(f"Обновленное количество страниц: {book.get_page_count()}")

    dvd.set_duration(170)
    dvd.set_rating("R")
    print(f"Обновленные данные DVD: {dvd.get_duration()} мин., рейтинг: {dvd.get_rating()}")

    #проверка сеттера для is_checked_out
    book.set_is_checked_out(True)
    print(f"Книга выдана: {book.get_is_checked_out()}")
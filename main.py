import sqlite3

# Подключение к базе данных (будет создана, если не существует)
con = sqlite3.connect('movies.db')
cur = con.cursor()

# Создание таблицы, если она ещё не создана
cur.execute("""
CREATE TABLE IF NOT EXISTS movies(
    id INTEGER PRIMARY KEY,
    title TEXT,
    rating FLOAT,
    ganre TEXT
)
""")
con.commit()

# Главное меню
menu = """\n==== КАТАЛОГ ФИЛЬМОВ ====
1. Добавить фильм
2. Посмотреть все фильмы
3. Найти фильм по названию
4. Изменить фильм
5. Удалить фильм
0. Выход

Выберите действие: """


# Вывод фильмов из переданного списка строк (записей)
def list_film(rows):
    for row in rows:
        print(f"\n№{row[0]}\n НАЗВАНИЕ: {row[1]}\n ОЦЕНКА: {row[2]}\n ЖАНР(Ы): {row[3]}\n")


# Добавление нового фильма
def add():
    while True:
        add_film = input("Введите название фильма: ")
        add_rating = input("Введите оценку: ")
        add_ganre = input("Введите жанр(ы): ")

        cur.execute("INSERT INTO movies (title, rating, ganre) VALUES (?, ?, ?)", (add_film, add_rating, add_ganre))
        con.commit()
        print("Фильм успешно добавлен\n")

        exit = input("Нажмите Enter для возврата в меню или пробел + Enter — чтобы добавить ещё один фильм: ")
        if exit == '':
            break


# Вывод всех фильмов
def read():
    while True:
        cur.execute("SELECT * FROM movies")
        rows = cur.fetchall()
        list_film(rows)

        exit = input("Нажмите Enter для возврата в меню или пробел + Enter — чтобы обновить список: ")
        if exit == '':
            break


# Поиск фильма по названию
def search():
    while True:
        name_film = input("Введите название фильма для поиска: ")
        cur.execute("SELECT * FROM movies WHERE title LIKE ?", ('%' + name_film + '%',))
        rows = cur.fetchall()
        list_film(rows)

        exit = input("Нажмите Enter для возврата в меню или пробел + Enter — для нового поиска: ")
        if exit == '':
            break


# Обновление данных фильма
def update():
    while True:
        cur.execute("SELECT * FROM movies")
        rows = cur.fetchall()
        list_film(rows)

        try:
            choise_id = int(input("Введите номер фильма, который хотите изменить: "))
        except ValueError:
            print("НЕКОРРЕКТНЫЙ ВВОД! Введите число.\n")
            continue

        choise_update = input("Что хотите изменить: 1 - Название, 2 - Оценка, 3 - Жанр(ы): ")

        if choise_update == '1':
            update_title = input("Новое название фильма: ")
            cur.execute("UPDATE movies SET title = ? WHERE id = ?", (update_title, choise_id))

        elif choise_update == '2':
            update_rating = input("Новая оценка фильма: ")
            cur.execute("UPDATE movies SET rating = ? WHERE id = ?", (update_rating, choise_id))

        elif choise_update == '3':
            update_ganre = input("Новый жанр(ы) фильма: ")
            cur.execute("UPDATE movies SET ganre = ? WHERE id = ?", (update_ganre, choise_id))

        else:
            print("Некорректный выбор!")
            continue

        con.commit()
        print("\nИзменения успешно сохранены!")

        exit = input("Нажмите Enter для возврата в меню или пробел + Enter — чтобы изменить другой фильм: ")
        if exit == '':
            break


# Удаление фильма по ID
def delete():
    while True:
        cur.execute("SELECT * FROM movies")
        rows = cur.fetchall()
        list_film(rows)

        try:
            delete_id = int(input("Введите номер фильма для удаления: "))
        except ValueError:
            print("НЕКОРРЕКТНЫЙ ВВОД! Введите число.\n")
            continue

        cur.execute("DELETE FROM movies WHERE id = ?", (delete_id,))
        con.commit()
        print(f"\nФильм с номером {delete_id} удалён.")

        exit = input("Нажмите Enter для возврата в меню или пробел + Enter — чтобы удалить другой фильм: ")
        if exit == '':
            break


# Главный цикл программы
def main():
    while True:
        print(menu)
        choise = input()

        match choise:
            case '1': add()
            case '2': read()
            case '3': search()
            case '4': update()
            case '5': delete()
            case '0':
                print("Выход из программы.")
                break
            case _:
                print("Некорректный ввод! Попробуйте снова.")


# Запуск программы
if __name__ == '__main__':
    main()
    cur.close()
    con.close()

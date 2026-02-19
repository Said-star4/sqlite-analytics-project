import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT,
    age INTEGER,
    email TEXT UNIQUE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    hours INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS enrollments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    course_id INTEGER,
    FOREIGN KEY(student_id) REFERENCES students(id),
    FOREIGN KEY(course_id) REFERENCES courses(id)
)
""")

conn.commit()

def add_student(full_name, age, email):
    cursor.execute("INSERT INTO students (full_name, age, email) VALUES (?, ?, ?)", (full_name, age, email))
    conn.commit()

def add_course(title, hours):
    cursor.execute("INSERT INTO courses (title, hours) VALUES (?, ?)", (title, hours))
    conn.commit()

def enroll_student(student_id, course_id):
    cursor.execute("INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)", (student_id, course_id))
    conn.commit()

def get_all_students():
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()

def get_all_courses():
    cursor.execute("SELECT * FROM courses")
    return cursor.fetchall()

def get_courses_by_student(student_id):
    cursor.execute("""
    SELECT courses.id, courses.title, courses.hours
    FROM courses
    JOIN enrollments ON courses.id = enrollments.course_id
    WHERE enrollments.student_id = ?
    """, (student_id,))
    return cursor.fetchall()

def get_students_by_course(course_id):
    cursor.execute("""
    SELECT students.id, students.full_name, students.age, students.email
    FROM students
    JOIN enrollments ON students.id = enrollments.student_id
    WHERE enrollments.course_id = ?
    """, (course_id,))
    return cursor.fetchall()

def update_student(student_id, full_name=None, age=None, email=None):
    if full_name:
        cursor.execute("UPDATE students SET full_name=? WHERE id=?", (full_name, student_id))
    if age:
        cursor.execute("UPDATE students SET age=? WHERE id=?", (age, student_id))
    if email:
        cursor.execute("UPDATE students SET email=? WHERE id=?", (email, student_id))
    conn.commit()

def update_course(course_id, title=None, hours=None):
    if title:
        cursor.execute("UPDATE courses SET title=? WHERE id=?", (title, course_id))
    if hours:
        cursor.execute("UPDATE courses SET hours=? WHERE id=?", (hours, course_id))
    conn.commit()

def delete_student(student_id):
    cursor.execute("DELETE FROM enrollments WHERE student_id=?", (student_id,))
    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()

def delete_course(course_id):
    cursor.execute("DELETE FROM enrollments WHERE course_id=?", (course_id,))
    cursor.execute("DELETE FROM courses WHERE id=?", (course_id,))
    conn.commit()

def menu():
    while True:
        print("\n1. Добавить студента")
        print("2. Добавить курс")
        print("3. Записать студента на курс")
        print("4. Показать всех студентов")
        print("5. Показать все курсы")
        print("6. Показать курсы студента")
        print("7. Показать студентов курса")
        print("8. Обновить студента")
        print("9. Обновить курс")
        print("10. Удалить студента")
        print("11. Удалить курс")
        print("12. Выход")
        choice = input("Выберите действие: ")

        if choice == "1":
            name = input("ФИО студента: ")
            age = int(input("Возраст: "))
            email = input("Email: ")
            add_student(name, age, email)
        elif choice == "2":
            title = input("Название курса: ")
            hours = int(input("Количество часов: "))
            add_course(title, hours)
        elif choice == "3":
            sid = int(input("ID студента: "))
            cid = int(input("ID курса: "))
            enroll_student(sid, cid)
        elif choice == "4":
            for s in get_all_students():
                print(s)
        elif choice == "5":
            for c in get_all_courses():
                print(c)
        elif choice == "6":
            sid = int(input("ID студента: "))
            for c in get_courses_by_student(sid):
                print(c)
        elif choice == "7":
            cid = int(input("ID курса: "))
            for s in get_students_by_course(cid):
                print(s)
        elif choice == "8":
            sid = int(input("ID студента: "))
            name = input("Новое имя (Enter чтобы пропустить): ")
            age = input("Новый возраст (Enter чтобы пропустить): ")
            email = input("Новый email (Enter чтобы пропустить): ")
            update_student(sid, full_name=name if name else None, age=int(age) if age else None, email=email if email else None)
        elif choice == "9":
            cid = int(input("ID курса: "))
            title = input("Новое название (Enter чтобы пропустить): ")
            hours = input("Новые часы (Enter чтобы пропустить): ")
            update_course(cid, title=title if title else None, hours=int(hours) if hours else None)
        elif choice == "10":
            sid = int(input("ID студента: "))
            delete_student(sid)
        elif choice == "11":
            cid = int(input("ID курса: "))
            delete_course(cid)
        elif choice == "12":
            break
        else:
            print("Неверный выбор")

if __name__ == "__main__":
    menu()
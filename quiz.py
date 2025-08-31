import sqlite3
conn = sqlite3.connect('students.db')
cursor = conn.cursor()
#1)Bütün kursların bilgilerini getirin:
def info(cursor):
    print("-----------1-------------------")
    cursor.execute('''SELECT * FROM curses''')
    result = cursor.fetchall()
    for row in result:
        print(row)
#2)Sadece eğitmenlerin isimlerini ve ders isimlerini getirin
def info_instructors_lecture(cursor):
    print("-----------2----------------------")
    cursor.execute('''SELECT course_name,instructor FROM curses''')
    result = cursor.fetchall()
    for row in result:
        print(row)
#3)Sadece 21 yaşındaki öğrenciler
def info_just_21_age(cursor):
    print("-----------3----------------------")
    cursor.execute('''SELECT * FROM students WHERE age=21''')
    result = cursor.fetchall()
    for row in result:
        print(row)
#4)Sadece chicago da yaşayanlar
def info_live_chicago(cursor):
    print("-----------4----------------------")
    cursor.execute("SELECT name FROM students WHERE city='Chicago'")
    result = cursor.fetchall()
    for row in result:
        print(row)
#5)Sadece Dr. Anderson taraından verilen dersler
def lectre_of_Anderson(cursor):
    print("-----------5----------------------")
    cursor.execute("SELECT course_name FROM curses WHERE instructor='Dr. Anderson'")
    result = cursor.fetchall()
    for row in result:
        print(row)

#6)Sadece ismi 'A' ile başlayan öğrenciler
def started_A(cursor):
    print("-----------6----------------------")
    cursor.execute("SELECT * FROM students WHERE name LIKE 'A%'")
    result = cursor.fetchall()
    for row in result:
        print(row)
#7)Sadece 3 ve üstü kredili dersler
def credits_3(cursor):
    print("-----------7----------------------")
    cursor.execute("SELECT course_name FROM curses WHERE credits>=3")
    result = cursor.fetchall()
    for row in result:
        print(row)
#8)Öğrencileri alfabetik dizerek getirme
def alpabetic(cursor):
    print("-----------8----------------------")
    cursor.execute("SELECT * FROM students ORDER BY name ASC")
    result = cursor.fetchall()
    for row in result:
        print(row)
#9)20 yaşından büyük öğrencileri ismine göre sıralayarak getirin
def over20_age(cursor):
    print("-----------9----------------------")
    cursor.execute("SELECT * FROM students WHERE age>20 ORDER BY name ASC")
    result = cursor.fetchall()
    for row in result:
        print(row)
#10) Sadece New York veya Chicago da yaşayan öğrenciler
def live_chicago_newyork(cursor):
    print("-----------10----------------------")
    cursor.execute("SELECT name FROM students WHERE city='Chicago' OR city='New York'")
    result = cursor.fetchall()
    for row in result:
        print(row)
#11)Sadece New York'ta yaşamayan öğrenciler
def not_live_newyork(cursor):
    print("-----------11----------------------")
    cursor.execute("SELECT * FROM students WHERE city!='New York'")
    result = cursor.fetchall()
    for row in result:
        print(row)
def main():

    try:
        info(cursor)
        info_instructors_lecture(cursor)
        info_just_21_age(cursor)
        info_live_chicago(cursor)
        lectre_of_Anderson(cursor)
        started_A(cursor)
        credits_3(cursor)
        alpabetic(cursor)
        over20_age(cursor)
        live_chicago_newyork(cursor)
        not_live_newyork(cursor)
        conn.commit()# bu cursor imleci ile yaptığımız değişiklikleri database uygulamak için
    except sqlite3.Error as e:
        print(e)
    finally:
        conn.close()#database ile bağlantıyı işiniz bitince mutlaka kapatmalısınız

if __name__ == '__main__':
    main()
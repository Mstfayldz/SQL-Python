import sqlite3
import os
def create_database():
    if os.path.isfile('students.db'): #students adında database dosyası varsa sil bu olşturduğumu update et demek
        os.remove('students.db')
    conn=sqlite3.connect('students.db')# burada students database iyle bağlantı kuruyoruz
    cursor=conn.cursor()#burda cursor bir imleç gibi burdaki conn bağlantısını kullanıp database üzeride gezinip eklentiler yapabilmemşze yarıyor
    return conn , cursor
def create_tables(cursor):
    cursor.execute('''           
    CREATE TABLE  students (
                    id INTEGER PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    age INTEGER,
                   email VARCHAR UNIQUE,
                   city VARCHAR)''')#''' 3 tane olması uzun bir komut olacağı dmektir ama normal kısa komutlarda çift " yeterlidir
    cursor.execute('''
     CREATE TABLE curses(
                      id INTEGER PRIMARY KEY,
                      course_name VARCHAR,
                      instructor TEXT, 
                      credits INTEGER)''')

def insert_sample_data(cursor):
    students=[
        (1,'Alice Johnson',20,'alice@gmail.com','New York'),
        (2, 'Bob Smith', 19, 'bob@gmail.com', 'Chicago'),
        (3, 'Carol White', 21, 'carol@gmail.com', 'Baston'),
        (4, 'David Brown', 20, 'david@gmail.com', 'New York'),
        (5, 'Emma Davis', 22, 'emma@gmail.com', 'Seattle')
    ]#executemany==> birden fazla ekleme yapabilmek için
    cursor.executemany("INSERT INTO students VALUES (?,?,?,?,?)", students)
    courses=[
        (1, 'Python Programming', 'Dr. Anderson',3),
        (2, 'Web Development', 'Prof. Wilson', 4),
        (3, 'Python Programming', 'Dr. Taylor', 3),
        (4, 'Python Programming', 'Prof. Garcia', 2)
    ]
    cursor.executemany("INSERT INTO curses VALUES (?,?,?,?)", courses)
    print("sample data is succesful")
def basic_sql_operations(cursor):
    #1)SELLECT ALL
    print("---------SELECT ALL-----------------")
    cursor.execute('''SELECT * FROM students''')
    records=(cursor.fetchall())# Burda da tabloyu seçtik ama içimdeki dataları da okumamız lazım
    for record in records:
        print(f"ID:{record[0]},Name:{record[1]},Age:{record[2]},Email:{record[3]},City:{record[4]}")# direk bu şekilde de yazabiliriz print(record)
    #2)SELECT COLUMNS
    print("------------SELECT COLUMNS----------")
    cursor.execute('''SELECT name,age FROM students''')
    records = cursor.fetchall()
    print(records)
    # 2)WHERE CLAUSE
    print("------------WHERE CLAUSE----------")
    cursor.execute('''SELECT * FROM students WHERE age=20''')
    records = cursor.fetchall()
    for record in records:
        print(record)

    # 2)WHERE with STRİNG
        print("------------WHERE with Srtring----------")
        cursor.execute("SELECT * FROM students WHERE city= 'New York'")
        records = cursor.fetchall()
        for record in records:
            print(record)
    # 2)ORDER BY
        print("------------ORDER BY----------")
        cursor.execute('''SELECT * FROM students ORDER BY age''')
        records = cursor.fetchall()
        for record in records:
            print(record)
    # 2)LIMIT
        print("------------LIMIT----------")
        cursor.execute('''SELECT * FROM students LIMIT 3''')
        records = cursor.fetchall()
        for record in records:
            print(record)
def sql_insert_delet_update_operations(conn,cursor):
    #1)INSERT
      cursor.execute('''INSERT INTO students VALUES (6,'Frank Miller',23,'frank@gmail.com','Miami')''')
      conn.commit()# burda direk eklediğimiz veriler işlensinki devamıda bu fonksiyon içinde delete update işlemlerini de yapabilelim
    #2)UPDATE
      cursor.execute("UPDATE students SET age=24 WHERE id=6")
      conn.commit()
      print("----------DENEME AMACLI------------")
      cursor.execute("SELECT * FROM students ")
      records = cursor.fetchall()
      for record in records:
          print(record)
    #3)DELETE
      cursor.execute("DELETE FROM students WHERE id=6")
      conn.commit()
def aggregration(cursor):
    #1)COUNT
    print("---------AGGREGATION FUNCTIONS BY COUNT------------")
    cursor.execute('''SELECT COUNT(*) FROM students''')
    result = cursor.fetchall()#fetchone kullanılabilir çünkü tek bir parametre verecek
    print(result[0][0])
   #2)AVERAGE
    print("-----------AGGREGATİON FUNTIONS BY AVERAGE----------")
    cursor.execute('''SELECT AVG(age) FROM students''')
    result= cursor.fetchone()
    print(result[0])
    # 2)MAX-MIN
    print("-----------AGGREGATİON FUNTIONS BY MAX-MIN----------")
    cursor.execute('''SELECT MAX(age),MIN(age)  FROM students''')
    result = cursor.fetchone()
    print(result)
    # 2)GROUP BY
    print("-----------AGGREGATİON FUNTIONS BY GROUP BY----------")
    cursor.execute('''SELECT city ,COUNT(*) FROM students GROUP BY city''')
    result = cursor.fetchall()
    print(result)
def main():
    conn, cursor= create_database()
    try:
        create_tables(cursor)
        insert_sample_data(cursor)
        basic_sql_operations(cursor)
        sql_insert_delet_update_operations(conn,cursor)
        aggregration(cursor)
        conn.commit()# bu cursor imleci ile yaptığımız değişiklikleri database uygulamak için
    except sqlite3.Error as e:
        print(e)
    finally:
        conn.close()#database ile bağlantıyı işiniz bitince mutlaka kapatmalısınız

if __name__ == '__main__':
    main()
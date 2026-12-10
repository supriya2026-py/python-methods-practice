import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  # XAMPP password is EMPTY, keep blank!
    database="school"
)

cursor = mydb.cursor()
cursor.execute("SELECT * FROM students")

for row in cursor.fetchall():
    print(row)
    cursor.execute("INSERT INTO students (name, std, section) VALUES ('Priya', 10, 'A Section')")
mydb.commit()
print("Priya Added!")
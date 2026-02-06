import sqlite3
conn=sqlite3.connect('school.db')
cursor=conn.cursor()
cursor.execute ('''CREATE TABLE IF NOT EXISTS students (NAME TEXT, ROLL INTEGER)''')
cursor.execute ("INSERT INTO students VALUES ('RAHIM','101')")
cursor.execute ("INSERT INTO students VALUES ('KARIM','102')")
conn.commit()
print (" database is created successfully and save")
conn.close()

import sqlite3
conn=sqlite3.connect('school.db')
cursor=conn.cursor()
command="SELECT * FROM students"
cursor.execute(command)
all_data=cursor.fetchall()
print ("student list of class")
for data in all_data:
 print (f"name:{data[0]} roll:{data[1]}")
conn.close()

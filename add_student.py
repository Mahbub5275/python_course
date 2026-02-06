import sqlite3
conn =sqlite3.connect('school.db')
cursor=conn.cursor()
print ("--new student addmission form--")
new_name=input("student name : ")
new_roll =input ("student roll: ")
cursor.execute ("INSERT INTO students VALUES (?,?)",(new_name, new_roll))
conn.commit()
print (f"thankyou! {new_name} database saved")
conn.close

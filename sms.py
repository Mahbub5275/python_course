import sqlite3
class schoolManager:
 def __init__ (self):
  self.conn=sqlite3.connect('school.db')
  self.cursor=self.conn.cursor()
  self.cursor.execute('''CREATE TABLE IF NOT EXISTS students(name TEXT, roll INTEGER)''')
  self.conn.commit()
 def add_student(self,name,roll):
  self.cursor.execute("INSERT INTO students VALUES(?,?)",(name,roll))
  self.conn.commit()
  print (f"{name} is successfully admission done! ")
 def show_all_students(self):
  print ("\n--students list--")
  self.cursor.execute("SELECT * FROM students")
  all_data=self.cursor.fetchall()
  for student in all_data:
   print (f"name:{student[0]},roll: {student[1]}")
   print ("---------------------\n")
my_school=schoolManager()
while True:
  print ("1. new student admission(add)")
  print ("2. view all all student (view)")
  print ("3. exit plese (Exit)")
  choice = input("select your need from (1/2/3):  ")
  if choice == '1':  
   n=input("name: ")
   r=input ("roll: ")
   my_school.add_student(n,r)
  elif choice == '2':
   my_school.show_all_students()
  elif choice == '3':
   print ("thank your, see you next time")
   break
  else:
   print("you enter wrong input")

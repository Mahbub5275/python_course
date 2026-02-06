print ("--divided calculator--")
try:
 num=int (input ("enter a digit: "))
 result=100/num
 print (f"THE RESULT IS : {result}")
except ZeroDivisionError:
 print("wrong! do not devided with (0)")
except ValueError:
 print ("please give a digit (not word)")

import sys
from termcolor import colored
print (colored("--secure login system--"))
try:
 age=int(input("enter your age: "))
 if age<18:
  print (colored("access denied! your are too young","red"))
 else :
  print (colored("welcome! access granted","green"))
except ValueError:
  print (colored("error! please enter only digit","yellow" ))

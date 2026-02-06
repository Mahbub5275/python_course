print("security gate")
user_input=""
while user_input != "secret":
 user_input = input("enter the password: ")
if user_input=="secret":
 print ("access garnted")
else:
 print ("access dined, try again")

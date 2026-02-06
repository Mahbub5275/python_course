import random
print ("---guessing game----")
secret_num=random.randint(1,10)
while True:
 user_guess=input("ami mone mone ekta number doreci, boloto ata ki?: ")
 user_guess=int(user_guess)
 if user_guess==secret_num:
  print ("you are win, right number is: ",secret_num)
  break
 else:
  print ("you are wrong,try again")


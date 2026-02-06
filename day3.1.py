print ("secret number game")
secret_number=7
guess=0
while guess != secret_number:
 guess=int(input("enter a number: "))
 if guess < secret_number:
  print ("it's low")
 elif guess > secret_number :
  print ("it's high")
 elif guess == secret_number:
  print ("you won")

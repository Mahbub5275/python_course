print ("---my favorite food list---")
food =[]
for i in range(5):
 new_food=input(f"enter your favorite food{i+1}: ")
 food.append(new_food)
print ("\n--------------")
print ("your final food menu is :",food)
print (f"today i will eat {food[3]} and {food[2]}")

class Car:
 def __init__(self,name,color):
  self.name=name
  self.color=color
 def drive(self):
  print (f"{self.name}is running vroom vroommmmmm........")
class Electriccar(Car): 
 def charge(self):
  print (f"{self.name}is charging......")
print ("---genaral car----")
my_car=Car ("toyota","white")
my_car.drive()
print ("------electric car--------")
my_tesla=Electriccar("teala model-s3","green")
my_tesla.drive()
my_tesla.charge()

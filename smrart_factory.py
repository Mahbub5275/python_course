class car:
 def __init__(self,name,color):
  self.name=name
  self.color=color
 def show_info(self):
  print (f"car: {self.name}, color: {self.color}")
my_car =car ("bugati","white")
your_car =car ("ferari","red")
karim_car =car ("mustang","green")
my_car.show_info()
your_car.show_info()
karim_car.show_info()

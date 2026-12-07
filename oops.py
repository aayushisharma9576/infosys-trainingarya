class car:    #class banahya h car name se
    def __init__(self,brand,color):
     self.brand = brand
     self.color = color
    def describe(self):
        print(self.color,self.brand)
car1 = car('toyoto','red')
car2 = car('honda', 'blue')
car1.describe()
car2.describe()
print(car1.brand)
         
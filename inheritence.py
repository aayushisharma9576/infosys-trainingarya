#A dervied inherittence from the single class
class Flyer:
    def fly(self):
        print("flying")
class Swimmer      #child class or derived class
    def swim(self):
        print("Swimming")
class Duck(Flyer, Swimmer):  #multiple inheritance
    pass
d =Duck()
d.fly()
d.swim()
#1st errro
n = 1
def f():
    global n
    n += 1
f()
#error global varaible ude
  #2nd
def f():
    y = 5
    print(y)

f()


#3rd
def outer():
    z = 10

    def inner():
        nonlocal z
        z = 20

    inner()
    print(z)

outer()

#4tth
a = 5

def f():
    global a
    print(a)

f()

#5th
a = 5

def f():
    a = 10
    print(a)

f()
print(a)  
  
  #6th
total = 0
def add(n):
      global total
      total = total + n
add(5)
print(total)  

#7th
def outer():
    n = 1

    def inner():
        nonlocal n
        n =n*3
        inner()
        inner()
        return n
    print(outer())
    
#create fibonacci series using genrators
def fibonacci(n):
    a, b = 0, 1
    while a < n:
        yield a
        a, b = b, a + b
        
fibi=fb(10)        
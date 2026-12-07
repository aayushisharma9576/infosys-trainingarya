#nested loop
def outer():
    msg = "Hello from outer function"
    def inner():
        print(msg)
    inner()
outer()
print("=-=-=-=DEFINE & CALL -=-=-=-=")
# built-in function : print() type()
# fumction is a reusable block of code
# python uses indentation not block {}


def do_nothing():
    pass


def greet(a):  # define
    print(f"How do you do {a}")


def greeting(b):  # define
    return f"How do you do {b}"


# greet("John") #call

# CALL -argument
result1 = greet("John")
print("result1: ", result1)

result2 = greet("John")
print("result2: ", result2)

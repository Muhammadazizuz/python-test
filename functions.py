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


# Keyword and default arguments;

def greet_person(name, age =20): #bu yerda age default varibale
    print("greet_person func. has been executed.")
    return f"Hi {name}, you are {age} years old"

result3 = greet_person(name = "John", age=33) #keyword argument
print("result3: ", result3)

result4 = greet_person(name = "Johnson") #keyword argument
print("result4: ", result4)


# SCOPE

b = 100 #3 darajadagi muhimlik

def calculate(a) : #parametr 2-darajadagi muhimlik
    c = a*b #qo'llanish o'rni 1-darajadagi muhimlik
    print(f"the value of c: ", {c})

def calculate1(a, b=20) : #parametr 2-darajadagi muhimlik
    c = a*b #qo'llanish o'rni 1-darajadagi muhimlik
    print(f"the value of c: ", {c})

def calculate2(a) : #parametr 2-darajadagi muhimlik
    b = 30
    c = a*b #qo'llanish o'rni 1-darajadagi muhimlik
    print(f"the value of c: ", {c})

calculate(10)
calculate1(10)
calculate2(100)
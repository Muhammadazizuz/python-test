# CLASSLAR-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-

# blueprint for object creation
# structure > state cinstructor method


class Person:
    # state
    message = "class state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method

    def introduce(self):
        print(f"{self.name} says: 'Hi' ")

    def say_age(self):
        print(f"{self.name} is {self.age} years old")

    @classmethod #decorator
    def explain(cls):
        print("static method properly executed")

person1 = Person("Justin", 24)
person2 = Person("Martin", 11)
person3 = Person("Matthew", 33)

# ordinary state
print("person1.name: ", person1.name)

# ordinary method
person1.introduce()
person3.say_age()

# ordinary and static properties-=-=-=-=-=-=-=-=-=-=-=-=-=
# static state
new_msg = Person.message
print("new_message: ", new_msg)

#static method
Person.explain()



#-=-=-=-=----=-=-=-special/magic methods=-=-=-===-=-=-=

# __init__ __new__ __str__ __call__ __getitems__ __eq__ __len__ ...

class Car():
    #state
    description = "this class makes cars"

    #constructor
    def __init__(self, name, year):
        self.name = name
        self.year = year

    #method
    def __new__(cls, *args):
        print("* __new__ *")
        return super().__new__(cls)

    def start_engine(self):
        print(f"the {self.name} has started the engine")

    def stop_engine(self):
        print(f"the {self.name} has stopped the engine")


    def __str__(self):
        return f"{self.name} was produced ain {self.year} year!"
    
    def __call__(self):
        print("Object called as function!")
        return True


my_car = Car("Toyota", 2025)
my_car.start_engine()
my_car.stop_engine()

print("-------")
your_car = Car("Toyota", 2026)
print(your_car)
your_car()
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

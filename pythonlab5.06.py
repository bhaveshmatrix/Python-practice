class Person:
    def __init__(self, age):
        self.__age = 0
        self.set_age(age)

    def set_age(self, age):
        if age > 0:
            self.__age = age
            print("Age Updated Successfully!")
        else:
            print("Invalid Age! Age must be greater than 0.")


    def get_age(self):
        return self.__age


p1 = Person(25)


print("Person Age:", p1.get_age())

p1.set_age(-5)


print("Person Age:", p1.get_age())

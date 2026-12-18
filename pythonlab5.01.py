class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)



person1 = Person("Amit", 21)
person2 = Person("Rahul", 22)
person3 = Person("Priya", 20)


person1.display_details()
person2.display_details()
person3.display_details()

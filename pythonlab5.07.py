
class Student:
    def __init__(self, name, marks1, marks2, marks3):
        self.__name = name
        self.__marks1 = marks1
        self.__marks2 = marks2
        self.__marks3 = marks3

     
    def calculate_average(self):
        average = (self.__marks1 + self.__marks2 + self.__marks3) / 3
        return average


    def display_average(self):
        print("Student Name:", self.__name)
        print("Average Marks:", self.calculate_average())

    
    def display_grade(self):
        average = self.calculate_average()

        if average >= 90:
            grade = "A"
        elif average >= 75:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 35:
            grade = "D"
        else:
            grade = "Fail"

        print("Grade:", grade)



s1 = Student("divyesh", 85, 90, 80)


s1.display_average()
s1.display_grade()

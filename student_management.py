print("student management system")
while True:
    print("\n1. Add Student")
    print("2. exit")
    choice = input("Enter your choice (1 or 2): ")
    if choice == '1':
            class Student:
                def __init__(self, student_id, name, age, course):
                    self.student_id = student_id
                    self.name = name
                    self.age = age
                    self.course = course

            student_id = input("Enter student ID  : ")
            name = input("Enter student Name  : ")
            age = int(input("Enter student Age  : "))   
            course = input("Enter student Course  : ")

            Student1 = Student(student_id, name, age, course)

            print("\n--- Student Details ---")
            print("ID:", Student1.student_id)
            print("Name:", Student1.name)
            print("Age:", Student1.age)
            print("Course:", Student1.course)

    elif choice == '2':
        print("Exiting the program.")
        break
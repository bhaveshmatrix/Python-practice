age = input("Enter your age: ")
age = int(age)

if age <= 0:
    print("Your not a human being")

elif age < 12:
    print("You are a child.")

elif age < 20:
    print("You are a teenager.")

elif age < 60:
    print("You are an adult.")

elif age >= 60:
    print("You are a senior citizen.")
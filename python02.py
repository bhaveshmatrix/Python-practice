#Q01

print("1","2","3","4","5",sep="|")
print("python","is","awesome",end=" ")
print(" ")
print("_______________________________________________")
#Q02

name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"Hello, {name}! You are {age} years old.")
print("_______________________________________________")
#Q03

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(f"The sum of {num1} and {num2} is {num1 + num2}.")
print(f"The subtraction of {num1} and {num2} is {num1 - num2}.")
print(f"The product of {num1} and {num2} is {num1 * num2}.")
print(f"The quotient of {num1} and {num2} is {num1 / num2}.")
print(f"The remainder of {num1} and {num2} is {num1 % num2}.")
print(f"The floor division of {num1} and {num2} is {num1 // num2}.")
print(f"The exponentiation of {num1} and {num2} is {num1 ** num2}.")
print("_______________________________________________")
#Q04

a = 10 #int
b = 3.14 #float
c = "Hello, python" #string
d = True #boolean
e = 5 + 3j #complex

print("type of", a, "is", type(a))
print("type of", b, "is", type(b))
print("type of", c, "is", type(c))
print("type of", d, "is", type(d))
print("type of", e, "is", type(e))
print("_______________________________________________")

#Q05

height = float(input("Enter your height in Cm: "))
weight = (input("Enter your weight in Kg: "))

print(f"your heigth is {height} Cm and weight is {weight} Kg")
print("_______________________________________________")

#Q06

a = input("Enter first boolean value (True/False): ")
b = input("Enter second boolean value (True/False): ")

a = a == "True"
b = b == "True"

print("AND Operator:", a and b)
print("OR Operator:", a or b)
print("NOT Operator:", not a)

print("_______________________________________________")

#Q07

num = 10

print("Original Value:", num)

num += 5
print("After += 5:", num)

num -= 3
print("After -= 3:", num)

num *= 2
print("After *= 2:", num)

num /= 2
print("After /= 4:", num)

print("_______________________________________________")


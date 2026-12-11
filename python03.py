#Q01
Value = input("Enter a value: ")

A = int(Value)
B = float(Value)
C = str(Value)
D = bool(Value)


print("A =",A,type(A))
print("B =",B,type(B))
print("C =",C,type(C))
print("D =",D,type(D))

print("_______________________________________________")

#Q02

float_value = float(input("Enter a float value: "))

int_value = int(float_value)

print("Float value is:", float_value)
print("Integer value is:", int_value)
print("_______________________________________________")



# Q03

boolean_value = input("Enter a boolean value (True/False): ").strip().lower() == "true"
boolean_value = boolean_value == "True"

integer_value = int(boolean_value)
float_value = float(boolean_value)
string_value = str(boolean_value)

print("Boolean value is:", boolean_value)
print("Integer value is:", integer_value)
print("Float value is:", float_value)
print("String value is:", string_value)
print("_______________________________________________")

#Q04

a = 10
b = 12.3
c = "Hello"
d = True
e = [1, 2, 3]
f = (4, 5, 6)
g = {"name": "John", "age": 30}
print("Type of a:", type(a),"id of a is:",id(a))
print("Type of b:", type(b),"id of b is:",id(b))
print("Type of c:", type(c),"id of c is:",id(c))
print("Type of d:", type(d),"id of d is:",id(d))
print("Type of e:", type(e),"id of e is:",id(e))
print("Type of f:", type(f),"id of f is:",id(f))
print("Type of g:", type(g),"id of g is:",id(g))
print("_______________________________________________")

#Q05




a = 100
b = 100

print("Value of a:", a)
print("Value of b:", b)

print("Memory address of a:", id(a))
print("Memory address of b:", id(b))

print("Are memory addresses same?", id(a) == id(b))

a = 200

print("Value of a:", a)
print("Value of b:", b)

print("Memory address of a:", id(a))
print("Memory address of b:", id(b))

print("Are memory addresses same?", id(a) == id(b))
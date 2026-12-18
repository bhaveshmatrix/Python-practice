file = open("demo.txt", "r")
print("Read Mode:", file.read())
file.close()



file = open("demo.txt", "w")
file.write("This is write mode.")
file.close()


file = open("demo.txt", "a")
file.write("\nThis is append mode.")
file.close()


# 4. Read and Write Mode
file = open("demo.txt", "r+")
print("Read and Write Mode:", file.read())
file.seek(0, 2)
file.write("\nThis is r+ mode.")
file.close()



file = open("demo.txt", "w+")
file.write("This is w+ mode.")
file.seek(0)
print("Write and Read Mode:", file.read())
file.close()


file = open("demo.txt", "a+")
file.write("\nThis is a+ mode.")
file.seek(0)
print("Append and Read Mode:", file.read())
file.close()

print("All file modes demonstrated successfully.")

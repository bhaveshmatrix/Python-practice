file = open("notes.txt", "r+")

content = file.read()

print("Existing Content:")
print(content)

file.seek(0, 2)

file.write("\nThis file was last modified by adding this sentence.")

file.close()

print("File updated successfully.")

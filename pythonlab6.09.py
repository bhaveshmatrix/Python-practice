word = input("Enter a word to search: ")

file = open("sample.txt", "r")

found = False

for line_number, line in enumerate(file, start=1):
    if word in line:
        print("Word found at line:", line_number)
        found = True

if not found:
    print("Word not found.")

file.close()

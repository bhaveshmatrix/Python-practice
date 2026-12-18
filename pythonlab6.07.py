file = open("notes.txt", "r")

content = file.read()

words = len(content.split())
characters = len(content)
lines = len(content.splitlines())

print("Total Words:", words)
print("Total Characters:", characters)
print("Total Lines:", lines)

file.close()

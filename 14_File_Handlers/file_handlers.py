# Reading and writing a text file

fileName = "myFile.txt"

# Write a few lines first
with open(fileName, "w") as file:
    file.write("Hello from Python!\n")
    file.write("This is my file handling lab.\n")

# Read the file
with open(fileName, "r") as file:
    fileContent = file.read()

print(fileContent)

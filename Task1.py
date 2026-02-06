# 1.   Opens and reads a text file named sample.txt.
# 2.   Prints its content line by line.
# 3.   Handles errors gracefully if the file does not exist.
# f = open("sample.txt", "w")
# f.write("Hi Good Morning\n")
# f.write("Welcome to Python")
# f.close()
try:
    f = open("sample.txt", "r")
    data = f.readline()
    print(f"Line 1: {data}")
    data2 = f.readline()
    print(f"Line 2: {data2}")
    f.close()
except FileNotFoundError:
    print("Error: The file 'sample.txt' does not exist.")
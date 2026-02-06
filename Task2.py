# 1.   Takes user input and writes it to a file named output.txt.
# 2.   Appends additional data to the same file.
# 3.   Reads and displays the final content of the file.
user_input = input("Enter some text to write to output.txt: ")
f = open("output.txt","a")
print(f"Data successfully written to output.txt")
f.write(user_input + "\n")
user_input2 = input("Enter additional text to append: ")
f = open("output.txt","a")
f.write(user_input2 +"\n")
print(f"Additional text append: ")
f = open("output.txt","r")
content = f.read()
print("Final content of output.txt:")
print(content)
f.close()
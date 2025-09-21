# Get input from user
user_input = input("Enter text to write to the file: hello, python\n")

# Write initial content
with open('output.txt', 'w') as file:
    file.write(user_input)

print("data successfully written to output.txt.")

# Append additional data
with open('output.txt', 'a') as file:
    file.write("\nadditional text to append")

print("data successfully appended.")

# Read and display final content
with open('output.txt', 'r') as file:
    content = file.read()
    print("final content of output.txt:")
    print(content)
print("learning file handling in Python.")
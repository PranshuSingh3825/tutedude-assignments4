try:
    with open('sample.txt', 'r') as file:
        lines = file.readlines()
        print("Reading file content:")
        print(f"Line 1: {lines[0].strip()}")  # First line
        print(f"Line 2: {lines[1].strip()}")  # Second line
except FileNotFoundError:
    print("error: The file 'sample.txt' was not found.")
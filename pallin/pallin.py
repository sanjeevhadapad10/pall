import sys

# Check if input is passed from Jenkins or command line
if len(sys.argv) == 2:
    text = sys.argv[1]   # Correct argument index
else:
    text = "ram"         # Default value

# Palindrome check
if text == text[::-1]:
    print(f"{text} is a palindrome")
else:
    print(f"{text} is not a palindrome")

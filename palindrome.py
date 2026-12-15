# Palindrome Check in Python

string = "google"

reverse = string[::-1]

if string == reverse:
    print(string, "is a palindrome")
else:
    print(string, "is not a palindrome")
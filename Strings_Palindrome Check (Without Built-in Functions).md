# Strings-Palindrome Check in Python (Without Built-in Functions)

## 🎯 Aim
To write a Python program to check whether the string `"google"` is a **palindrome** or not, without using built-in palindrome checking functions.

## 🧠 Algorithm
1. Assign the string `"google"` to a variable.
2. Reverse the string manually using slicing (`[::-1]`).
3. Compare the original string with the reversed string.
   - If they are equal, print that the string is a palindrome.
   - Otherwise, print that it is not a palindrome.
4. Execute the program.

## 🧾 Program
```python
string = "google"

reverse = string[::-1]

if string == reverse:
    print(string, "is a palindrome")
else:
    print(string, "is not a palindrome")
```
## Output
![alt text](<output/Screenshot 2026-12-15 172604.png>)

## Result
Thus, the Python program to check whether the given string "google" is a palindrome or not using string slicing was successfully executed, and the expected output was obtained.

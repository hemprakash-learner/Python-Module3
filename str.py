# Remove Nth Index Character from a String

def remove(string):
    n = int(input("Enter the index to remove: "))
    a = ""

    for i in range(len(string)):
        if i != n:
            a = a + string[i]

    return a

string = input("Enter a string: ")

result = remove(string)

print("String after removing character:", result)
# input output
# name = input("Enter your name: ")
# print("Hello,", name, "! Welcome!")

# Output
# print("Hello World")

#one more output example
# s = "Alice"
# a = 50
# print(s, a)

#Mulitple Input 
# x, y = input("Enter two numbers: ").split()
# print("The first number: ", x)
# print("The first number: ", y)


#conditional input
# x = input("Enter a number: ")
# age = int(x)
# if age<0:
#     print("Please enter a valid age.")
# elif age<18:
#     print("You are a minor.")
# elif age>=18 and age<=65:
#     print("You are an adult.")       
# else:
#     print("You are a senior citizen")

#Taking inout as a string
# color = input("What color is the Rose?: ")
# print(color)

#Taking input as a string
# n = int(input("Enter a number: "))
# print(n)

#Taking input as a float
# n = float(input("Enter a number: "))
# print(n)

#Finding the type of input
# s = "Alice"
# a = 50
# # b = 55.45
# # print(type(a))
# # print(type(s))
# # print(type(b))

# #Different types of output
# #1.
# amount = int(input("Enter a number: "))
# # print(f"Your total amount is {amount}")

# #2.
# # print("The total amount is %d" %amount)

# #3.
# print(amount, end="$")
# print(s, a, sep="&")

def check_vowel_consonant(char):
    # Convert the character to lowercase to handle both cases (upper and lower)
    char_lower = char.lower()

    # Check if the character is an alphabet
    if 'a' <= char_lower <= 'z':
        if char_lower in ['a', 'e', 'i', 'o', 'u']:
            return f"The alphabet '{char}' is a **vowel**."
        else:
            return f"The alphabet '{char}' is a **consonant**."
    else:
        return f"'{char}' is not a valid English alphabet character."

# --- Examples ---
print(check_vowel_consonant('a'))
print(check_vowel_consonant('B'))
print(check_vowel_consonant('e'))
print(check_vowel_consonant('Z'))
print(check_vowel_consonant('7'))
print(check_vowel_consonant('$'))

import calendar

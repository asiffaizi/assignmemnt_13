'''Write a Python script to create a list, where each element of the list is a digit of a
given number.'''

number = input("Enter a number: ")
digit_list = [int(digit) for digit in number]
print("List of digits:", digit_list)

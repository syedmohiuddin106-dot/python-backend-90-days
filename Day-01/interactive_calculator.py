# Interactive Calculator

# Input
first_number = int(input("Enter the first number: "))
second_number = int(input("Enter the second number: "))

# Processing
addition = first_number + second_number
subtraction = first_number - second_number
multiplication = first_number * second_number
division = (
    round(first_number / second_number, 2)
    if second_number != 0
    else "Undefined (division by zero)"
)
floor_division = (
    first_number // second_number
    if second_number != 0
    else "Undefined (division by zero)"
)
remainder = (
    first_number % second_number
    if second_number != 0
    else "Undefined (division by zero)"
)
power = first_number**second_number

# Output
print()
print("Interactive Calculator")
print("-" * 30)
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)
print("Division:", division)
print("Floor Division:", floor_division)
print("Remainder:", remainder)
print("Power:", power)

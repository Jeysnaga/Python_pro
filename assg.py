#1) Write a script that declares variables of each type (int, float, str, bool), 
# performs arithmetic operations, and prints formatted output using f-strings.
name = "John"          # String
age = 25              # Integer
salary = 2500.50      # Float
is_employed = True    # Boolean

a = 20
b = 5

addition = a + b
subtraction = a - b
multiplication = a * b
division = a / b

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Salary: ${salary:.2f}")
print(f"Is Employed: {is_employed}")

print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")


#2) Implement a function that accepts two numbers and returns their sum, difference, product, and quotient as a tuple — 
# call it with at least three different input pairs.

def calculate_operations(num1, num2):
    sum_result = num1 + num2
    difference_result = num1 - num2
    product_result = num1 * num2
    quotient_result = num1 / num2 if num2 != 0 else None  # Avoid division by zero

    return (sum_result, difference_result, product_result, quotient_result)
print(calculate_operations(10, 5))



#3) Use a for loop with range() to generate a multiplication table (1–10) and print it in a formatted grid.
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i * j:3}", end=" ")
    print()  # New line after each row


#4) Write a temperature converter that reads a value and unit (C/F) and uses if/elif/else to convert and display the result.
temperature = float(input("Enter the temperature value: ")) 
unit = input("Enter the unit (C/F): ").upper()

if unit == "C":
    converted_temp = (temperature * 9/5) + 32
    print(f"{temperature}°C is equal to {converted_temp}°F")
elif unit == "F":
    converted_temp = (temperature - 32) * 5/9
    print(f"{temperature}°F is equal to {converted_temp}°C")
else:
    print("Invalid unit. Please enter either 'C' or 'F'.")
    
# Q1. Variables and Data Types
# Create variables to store the following information about a product and print each with its type:
# • Product name (string)
# • Price (float)
# • Quantity in stock (integer)
# • Is available (boolean)
# Then calculate and print the total inventory value (price × quantity) with the message: "Total inventory value: $X.XX"

product_name = "Wireless Mouse"  
price = 25.99  
quantity_in_stock = 150
is_available = True
print(f"Product Name: {product_name} (Type: {type(product_name)})")
print(f"Price: ${price} (Type: {type(price)})")                   
print(f"Quantity in Stock: {quantity_in_stock} (Type: {type(quantity_in_stock)})")
print(f"Is Available: {is_available} (Type: {type(is_available)})")

total_inventory_value = price * quantity_in_stock
print(f"Total inventory value: ${total_inventory_value:.2f}")   

# Q2. String Operations
# Given the string 
sentence = "python programming is fun and powerful":
# a) Convert it to title case and print it 

title_case_sentence = sentence.title()
print(title_case_sentence) 

# b) Count how many times the letter "p" appears (case-insensitive) 
p_count = sentence.lower().count("p")
print(f"The letter 'p' appears {p_count} times.")

# c) Replace "fun" with "exciting" and print the result 
exciting_sentence = sentence.replace("fun", "exciting")
print(exciting_sentence)

# d) Extract and print the word "programming" using slicing 
programming_word = sentence[7:18]  # Extracting "programming" from the sentence
print(programming_word)

# e) Check if the sentence starts with "python" and ends with "powerful" — print both results
check_startswith = sentence.startswith("python")
check_endswith = sentence.endswith("powerful")  
print(f"Starts with 'python': {check_startswith}")
print(f"Ends with 'powerful': {check_endswith}")





# Q3. Conditionals
# Write a program that takes a student's percentage score and prints their grade:
# • 90–100: "Grade: A+ (Outstanding)"
# • 80–89: "Grade: A (Excellent)"
# • 70–79: "Grade: B (Good)"
# • 60–69: "Grade: C (Average)"
# • 50–59: "Grade: D (Below Average)"
# • Below 50: "Grade: F (Fail)"
# Also print "Pass" or "Fail" based on whether the score is 50 or above. 
# Test with scores: 95, 73, 45.


score = int(input("Enter the student's percentage score: "))

if score >= 90:
    print("Grade: A+ (Outstanding)")
elif score >= 80:
    print("Grade: A (Excellent)")
elif score >= 70:
    print("Grade: B (Good)")
elif score >= 60:
    print("Grade: C (Average)")
elif score >= 50:
    print("Grade: D (Below Average)")
else:
    print("Grade: F (Fail)")

if score >= 50:
    print("Pass")
else:
    print("Fail")


# Q4. Loops
# a) Write a for loop that prints the multiplication table of 7 (from 7×1 to 7×10) in the format: "7 x 3 = 21"
# b) Using a while loop, find and print the sum of all numbers from 1 to 100 that are divisible by both 3 and 5.

#a
a=7
for i in range(1, 11):
    print(f"{a} x {i} = {a * i}")

#b
total_sum = 0
i = 1
while i <= 100:
    if i % 3 == 0 and i % 5 == 0:
        total_sum += i
    i += 1
print(f"Sum of numbers divisible by both 3 and 5: {total_sum}")

# c) Write a nested loop that prints this pattern:
# *
# **
# ***
# ****
# *****

for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()


#  Q5. Basic Functions
# a) Write a function calculate_bmi(weight_kg, height_m) that returns the BMI (weight / height²) rounded to 1 decimal place. 
# It should also return a category: "Underweight" (below 18.5), "Normal" (18.5–24.9), "Overweight" (25–29.9), or "Obese" (30+). Return both as a tuple.
# Test with: (70, 1.75) and (95, 1.68)
# b) Write a function is_prime(n) that returns True if n is a prime number and False otherwise. Use it to print all prime numbers between 1 and 50.

#a
def calculate_bmi(weight_kg, height_m):
    BMI = round(weight_kg / height_m**2, 1)

    if BMI < 18.5:
        category = "Underweight"
    elif BMI < 25:
        category = "Normal"
    elif BMI < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return BMI, category
    
print(calculate_bmi(95,1.60))

#b
def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


for num in range(1, 51):
    if is_prime(num):
        print(num, end=" ")



# Q6. Advanced Functions
# a) Write a function create_profile(**kwargs) that accepts any keyword arguments and returns a formatted string. #
def create_profile(**kwargs):
    profile = ""

    for key, value in kwargs.items():
        profile += f"{key}: {value}\n"

    return profile

print(create_profile(name="John", age=30, city="London", role="Developer"))


# If name is not provided, default it to "Anonymous". Print each key-value pair on a new line.

def create_profile(**kwargs):
    kwargs.setdefault("name", "Anonymous")

    for key, value in kwargs.items():
        print(f"{key}: {value}")
print(create_profile(name="John", age=30, city="London",  role="Developer"))

# Test with: create_profile(name="Alice", age=30, city="London", role="Developer")

# b) Using lambda and sorted(), sort this list of tuples by the second element (score) in descending order:


students = [("Alice", 88), ("Bob", 95), ("Charlie", 72), ("Diana", 91)]

result = sorted(students, key=lambda x: x[1], reverse=True)

print(result)

# c) Write a function apply_operations(number, *operations) that takes a number and any number of functions as arguments, 
# applies each function in sequence, and returns the final result.
# Test with:

def apply_operations(number, *operations):
    for operation in operations:
        number = operation(number)

    return number


double = lambda x: x * 2
add_ten = lambda x: x + 10
square = lambda x: x ** 2

result = apply_operations(5, double, add_ten, square)

print(result)


# Q7. Scope and Closures
# Write a function make_counter(start=0) that returns two inner functions: increment() and get_count(). Each call to increment() 
# should increase the counter by 1 and get_count() should return the current value. Demonstrate that two separate counters maintain independent state.
# # Expected behaviour:
# counter_a = make_counter()
# counter_b = make_counter(10)
# counter_a["increment"]()
# counter_a["increment"]()
# counter_b["increment"]()
# print(counter_a["get_count"]())  # 2
# print(counter_b["get_count"]())  # 11

def make_counter(start=0):
    count = start

    def increment():
        nonlocal count
        count += 1

    def get_count():
        return count

    return {"increment": increment, "get_count": get_count}
counter_a = make_counter()
counter_b = make_counter(10)
counter_a["increment"]()
counter_a["increment"]()
counter_b["increment"]()
print(counter_a["get_count"]())  # 2
print(counter_b["get_count"]())  # 11

# Q8. Lists and Tuples
# a) Given the list below, perform the following operations and print the result of each:


# • Sort the list in descending order without modifying the original (use sorted())
numbers = [15, 8, 23, 4, 42, 16, 7, 35, 19, 11]
result = sorted(numbers, reverse=True)
print(result)

# • Find the second largest and second smallest numbers
result = sorted(set(numbers))
second_smallest = result[1] 
second_largest = result[-2]
print(second_smallest)  # 8
print(second_largest)  # 23

# • Extract all even numbers using a list comprehension

even_numbers = [num for num in numbers if num % 2 == 0]
print(even_numbers)

# • Create a new list where each number is replaced by "even" or "odd"

odd_even_list = ["even" if num % 2 == 0 else "odd" for num in numbers]
print(odd_even_list)

# b) Write a function analyse_scores(scores) that takes a list of tuples (name, score) and 
# returns a dictionary with keys: "highest" (name, score), "lowest" (name, score), and "average" (float, rounded to 1 decimal).
# Test with:
scores = [("Alice", 88), ("Bob", 72), ("Charlie", 95), ("Diana", 64), ("Eve", 81)]

def analyse_scores(scores):
    highest = max(scores, key=lambda x: x[1])
    lowest = min(scores, key=lambda x: x[1])
    average = round(sum(score for _, score in scores) / len(scores), 1)

    return {
        "highest": highest,
        "lowest": lowest,
        "average": average
    }

print(analyse_scores(scores))



# c) Using tuple unpacking and a list comprehension, swap the first and 
# last elements of each inner tuple and filter out any tuple where the sum of elements is less than 10:
# pairs = [(3, 8), (1, 2), (7, 5), (4, 9), (2, 1)]
# # Expected: [(8, 3), (5, 7), (9, 4)]  — (1,2) and (2,1) removed (sum < 10)

pairs = [(3, 8), (1, 2), (7, 5), (4, 9), (2, 1)]
result = [(b, a) for a, b in pairs if (a + b) >= 10]
print(result)  


# Q9. Dictionaries and Sets
# a) You have a list of orders. Write code to produce a 
# summary dictionary that shows, for each product: total quantity sold, total revenue, and number of orders.
orders = [
    {"product": "Laptop", "qty": 2, "price": 999.99},
    {"product": "Mouse", "qty": 5, "price": 29.99},
    {"product": "Laptop", "qty": 1, "price": 999.99},
    {"product": "Keyboard", "qty": 3, "price": 79.99},
    {"product": "Mouse", "qty": 2, "price": 29.99},
    {"product": "Monitor", "qty": 1, "price": 449.99},
    {"product": "Keyboard", "qty": 1, "price": 79.99}
]
result = {}
for order in orders:
    product = order["product"]
    qty = order["qty"]
    price = order["price"]

    if product not in result:
        result[product] = {"total_qty": 0, "total_revenue": 0.0, "num_orders": 0}

    result[product]["total_qty"] += qty
    result[product]["total_revenue"] += qty * price
    result[product]["num_orders"] += 1
print(result)


# b) Two teams submitted their project preferences. Using set operations, find:

team_a = {"API Design", "Database", "ML Model", "Dashboard", "Auth System"}
team_b = {"Dashboard", "Mobile App", "API Design", "Chatbot", "Auth System"}

# • Projects both teams want (intersection)
# • Projects unique to each team (difference)
# • All distinct projects mentioned (union)
# • Projects wanted by exactly one team (symmetric difference)

intersection = team_a.intersection(team_b)
difference_a = team_a.difference(team_b)
difference_b = team_b.difference(team_a)
union = team_a.union(team_b)
symmetric_difference = team_a.symmetric_difference(team_b)          

# Q10. Modules and Imports
# a) Using the math and random modules, write code that:
# • Generates a list of 10 random floats between 1.0 and 100.0 (use random.uniform)
# • Prints the ceiling and floor of each number
# • Prints the mean (sum/count) rounded to 2 decimal places
import random
import math     
result_numbers = [random.uniform(1.0, 100.0) for _ in range(10)]
print("Random Numbers:", result_numbers)
for num in result_numbers:  
    
    print(f"Number: {num:.2f}, Ceiling: {math.ceil(num)}, Floor: {math.floor(num)}")    


# b) Using the datetime module:
# • Print today's date in the format "30 November 2026"
# • Calculate and print how many days are left until New Year's Day 2027
# • Create a list of the next 5 Mondays from today and print each in "DD/MM/YYYY" format

import datetime
print("Today's date:", datetime.datetime.now().strftime("%d %B %Y"))
remaining_days = (datetime.datetime(2027, 1, 1) - datetime.datetime.now()).days
print(f"Days left until New Year's Day 2027: {remaining_days} days")

next_mondays = []
today = datetime.datetime.now()
for _ in range(5):
    days_ahead = 0 - today.weekday() + 7  # Calculate days until next Monday
    next_monday = today + datetime.timedelta(days=days_ahead)
    next_mondays.append(next_monday.strftime("%d/%m/%Y"))
    today = next_monday + datetime.timedelta(days=1)
    print("Next 5 Mondays:", next_mondays)

# Q11. Error Handling
# Write a function safe_calculator(expression_str) that takes a string like "10 + 5" or "20 / 0" and:
# • Splits the string into number, operator, number
# • Supports +, -, *, /, //, %, **
# • Handles ValueError, ZeroDivisionError, and unsupported operators with specific messages
# • Uses else to print the result only on success
# • Uses finally to print "Calculation attempted."
# Test with: "10 + 5", "20 / 0", "abc * 2", "8 ^ 3"   

def safe_calculator(expression_str):
    try:
        num1_str, operator, num2_str = expression_str.split()
        num1 = float(num1_str)
        num2 = float(num2_str)

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            result = num1 / num2
        elif operator == "//":
            result = num1 // num2
        elif operator == "%":
            result = num1 % num2
        elif operator == "**":
            result = num1 ** num2
        else:
            raise ValueError("Unsupported operator")

    except ValueError as ve:
        print(f"ValueError: {ve}")
    except ZeroDivisionError:
        print("ZeroDivisionError: Cannot divide by zero!")
    else:
        print(f"Result: {result}")
    finally:
        print("Calculation attempted.")

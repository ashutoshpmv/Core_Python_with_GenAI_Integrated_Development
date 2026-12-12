
# Day 1 - Programming Styles and Functions
# Topics: Procedural, OOP, Functional, Lambda and Map


# --------------------------------------------------
# 1. PROCEDURAL PROGRAMMING
# --------------------------------------------------

# In procedural programming, we organize our code
# into functions that perform specific tasks.

def calculate_salary(basic_salary, bonus):
    total_salary = basic_salary + bonus
    return total_salary


basic_salary = 30000
bonus = 5000

salary = calculate_salary(basic_salary, bonus)

print("Total Salary:", salary)


# --------------------------------------------------
# 2. OBJECT-ORIENTED PROGRAMMING (OOP)
# --------------------------------------------------

# A class acts as a blueprint for creating objects.
# An object contains its own data and related methods.

class Laptop:

    def __init__(self, brand, ram):
        self.brand = brand
        self.ram = ram

    def display_details(self):
        print("Brand:", self.brand)
        print("RAM:", self.ram)


my_laptop = Laptop("Apple", "24 GB")
my_laptop.display_details()


# --------------------------------------------------
# 3. FUNCTIONAL PROGRAMMING
# --------------------------------------------------

# Functional programming focuses on processing data
# using functions.

numbers = [10, 20, 30, 40, 50]


# A normal function
def add_hundred(number):
    return number + 100


print("\nUsing a normal function:")

for number in numbers:
    print(add_hundred(number))


# --------------------------------------------------
# 4. LAMBDA FUNCTION
# --------------------------------------------------

# Lambda is a short anonymous function.
# It is useful for small, single-expression operations.

add = lambda number: number + 100

print("\nUsing lambda:")
print(add(10))


# --------------------------------------------------
# 5. MAP() FUNCTION
# --------------------------------------------------

# map() applies a function to every element
# of an iterable, such as a list.

numbers = [10, 20, 30, 40, 50]

result = map(lambda number: number + 100, numbers)

# Convert the map object into a list to view the results.
print("\nUsing map and lambda:")
print(list(result))


# --------------------------------------------------
# 6. USING FOR LOOP INSTEAD OF MAP()
# --------------------------------------------------

# We can achieve the same result using a for loop.

numbers = [10, 20, 30, 40, 50]

results = []

for number in numbers:
    results.append(number + 100)

print("\nUsing for loop:")
print(results)


# End of Day 1 - File 01

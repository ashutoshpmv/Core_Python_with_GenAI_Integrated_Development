
# Day 1 - Input, Output and Typecasting
# Topics: print(), input(), String Formatting and Type Conversion


# --------------------------------------------------
# 1. PRINT FUNCTION
# --------------------------------------------------

# print() displays information on the terminal.

print("Welcome to Python Programming")

name = "Ashutosh"
age = 24

print(name)
print(age)

# Print multiple values using commas.
print("Name:", name, "Age:", age)

# sep controls the separator between multiple values.
print("2026", "12", "13", sep="-")

# end controls what gets printed after the output.
print("Hello", end=" ")
print("Python")


# --------------------------------------------------
# 2. STRING CONCATENATION
# --------------------------------------------------

# The + operator joins two or more strings.

first_name = "Ashutosh"
last_name = "Singh"

full_name = first_name + " " + last_name

print("\nFull Name:", full_name)


# --------------------------------------------------
# 3. STRING FORMATTING
# --------------------------------------------------

product_name = "Laptop"
product_id = 456
product_cost = 50000.34

# Method 1: Using comma-separated arguments
print("\nProduct name is:", product_name)

# Method 2: Using % formatting
print("Product name is: %s" % product_name)

# Method 3: Using format()
print("Product name is: {}".format(product_name))

# Method 4: Using f-strings
print(f"Product name is: {product_name}")
print(f"Product ID is: {product_id}")
print(f"Product Cost is: {product_cost:.2f}")


# --------------------------------------------------
# 4. MULTILINE STRINGS
# --------------------------------------------------

# Triple quotes allow us to write text across multiple lines.

product_report = """
Product Details
---------------
Product: Laptop
Product ID: 456
Product Cost: 50000.34
Status: Available
"""

print("\n", product_report)


# --------------------------------------------------
# 5. INPUT FUNCTION
# --------------------------------------------------

# input() takes information from the user.
# It always returns the entered value as a string.

user_name = input("Enter your name: ")

print("Welcome", user_name)
print("Input Data Type:", type(user_name))


# --------------------------------------------------
# 6. TYPECASTING
# --------------------------------------------------

# int() converts a valid value into an integer.
number = "45"
integer_value = int(number)

print("\nInteger Value:", integer_value)
print("Data Type:", type(integer_value))

# float() converts a value into a floating-point number.
decimal_value = float(number)

print("Float Value:", decimal_value)
print("Data Type:", type(decimal_value))

# str() converts a value into a string.
string_value = str(integer_value)

print("String Value:", string_value)
print("Data Type:", type(string_value))

# bool() converts a value into True or False.
print("\nBoolean Conversions:")
print(bool(1))
print(bool(0))
print(bool(""))
print(bool("Python"))
print(bool("False"))


# --------------------------------------------------
# 7. TAKING NUMERIC INPUT
# --------------------------------------------------

# Convert the user's input before performing arithmetic.

age = int(input("\nEnter your age: "))

future_age = age + 10

print(f"Your age after 10 years will be: {future_age}")


# --------------------------------------------------
# 8. PRODUCT INFORMATION SYSTEM
# --------------------------------------------------

# Collect product details from the user.

product_name = input("\nEnter Product Name: ")
product_id = int(input("Enter Product ID: "))
product_cost = float(input("Enter Product Cost: "))

# Convert yes/no input into a Boolean value.
dispatch_status = input(
    "Is the product dispatched? (yes/no): "
)

dispatch_status = dispatch_status.lower() == "yes"

# Display all the collected information.
print("\n---------- Product Details ----------")

print(f"Product Name: {product_name}")
print(f"Product ID: {product_id}")
print(f"Product Cost: {product_cost:.2f}")
print(f"Dispatch Status: {dispatch_status}")

print("-------------------------------------")


# --------------------------------------------------
# 9. MULTIPLE INPUTS AND CALCULATIONS
# --------------------------------------------------

# Calculate the total price of purchased products.

price = float(input("\nEnter product price: "))
quantity = int(input("Enter quantity: "))

total_amount = price * quantity

print(f"Total Amount: {total_amount:.2f}")


# End of Day 1 - File 03


# Day 1 - Python Operators
# Topics: Arithmetic, String, Relational, Logical and Membership Operators


# --------------------------------------------------
# 1. ARITHMETIC OPERATORS
# --------------------------------------------------

# Arithmetic operators perform mathematical calculations.

a = 10
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)


# --------------------------------------------------
# 2. AUGMENTED ASSIGNMENT OPERATORS
# --------------------------------------------------

# These operators update the value of an existing variable.

n = 1

n += 1
print("\nAfter increment:", n)

n *= 5
print("After multiplication:", n)

n -= 2
print("After subtraction:", n)


# --------------------------------------------------
# 3. STRING OPERATORS
# --------------------------------------------------

# The + operator joins two strings.

first_name = "Ashutosh"
last_name = "Singh"

full_name = first_name + " " + last_name

print("\nFull Name:", full_name)

# The * operator repeats a string.

message = "Python "

print("Repeated String:", message * 3)

# Mixing strings and numbers requires type conversion.

s1 = "40"
s2 = "60"

print("\nString Concatenation:", s1 + s2)
print("Numeric Addition:", int(s1) + int(s2))
print("String Concatenation:", s1 + "Rs")

result = int(s1) + float(s2)

print("Mixed Numeric Result:", result)
print("Result Data Type:", type(result))


# --------------------------------------------------
# 4. RELATIONAL OPERATORS
# --------------------------------------------------

# Relational operators compare values and return True or False.

x = 10
y = 20

print("\nEqual To:", x == y)
print("Not Equal To:", x != y)
print("Greater Than:", x > y)
print("Less Than:", x < y)
print("Greater Than or Equal:", x >= y)
print("Less Than or Equal:", x <= y)


# --------------------------------------------------
# 5. LOGICAL OPERATORS
# --------------------------------------------------

# AND returns True only when both conditions are True.

is_active = True
has_permission = True

print("\nAND Result:", is_active and has_permission)

# OR returns True when at least one condition is True.

is_admin = False
is_manager = True

print("OR Result:", is_admin or is_manager)

# NOT reverses the Boolean result.

is_logged_in = True

print("NOT Result:", not is_logged_in)


# --------------------------------------------------
# 6. PRACTICAL RANGE VALIDATION
# --------------------------------------------------

# Checking whether a port number falls within a given range.

port = 5000

print("\nPort Greater Than 3000:", port > 3000)
print("Port Less Than 6000:", port < 6000)

print("Port Within Range:", port > 3000 and port < 6000)


# --------------------------------------------------
# 7. MEMBERSHIP OPERATORS
# --------------------------------------------------

# Membership operators check whether a value exists in a sequence.

skills = ["Python", "Java", "SQL", "GenAI"]

print("\nPython Available:", "Python" in skills)
print("Networking Available:", "Networking" in skills)

# not in checks whether a value is absent.

print("Networking Missing:", "Networking" not in skills)


# --------------------------------------------------
# 8. MEMBERSHIP IN STRINGS
# --------------------------------------------------

employee_record = "101,raj,sales,pune,1000"

print("\nSales Exists:", "sales" in employee_record)
print("Product Exists:", "prod" in employee_record)


# --------------------------------------------------
# 9. PRACTICAL EMPLOYEE SALARY CALCULATOR
# --------------------------------------------------

# Calculate the final salary using arithmetic operators.

basic_salary = 30000
bonus = 5000
deduction = 2000

total_salary = basic_salary + bonus - deduction

print("\n---------- Salary Details ----------")
print("Basic Salary:", basic_salary)
print("Bonus:", bonus)
print("Deduction:", deduction)
print("Final Salary:", total_salary)


# --------------------------------------------------
# 10. PRACTICAL ELIGIBILITY CHECK
# --------------------------------------------------

# Check whether an employee meets both conditions.

employee_age = 25
experience = 3

is_eligible = employee_age >= 21 and experience >= 2

print("\nEmployee Eligible:", is_eligible)


# End of Day 1 - File 04

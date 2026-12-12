
# Day 1 - Variables and Python Data Types
# Topics: Variables, Naming Rules, Data Types and Collections


# --------------------------------------------------
# 1. VARIABLES
# --------------------------------------------------

# Variables are used to store values for later use.

employee_name = "Ashutosh"
employee_id = 101
employee_salary = 45000.50
is_active = True

print("Employee Name:", employee_name)
print("Employee ID:", employee_id)
print("Employee Salary:", employee_salary)
print("Active Status:", is_active)


# --------------------------------------------------
# 2. DYNAMIC TYPING
# --------------------------------------------------

# Python automatically determines the data type
# based on the value assigned to a variable.

value = 100
print("\nValue:", value)
print("Data Type:", type(value))

# The same variable can hold a different data type.
value = "Python"
print("Updated Value:", value)
print("Updated Data Type:", type(value))


# --------------------------------------------------
# 3. VARIABLE NAMING
# --------------------------------------------------

# Use meaningful names and follow snake_case.

employee_department = "IT"
employee_location = "Bangalore"

print("\nDepartment:", employee_department)
print("Location:", employee_location)

# Python is case-sensitive.
name = "Ashutosh"
Name = "Rahul"

print("name:", name)
print("Name:", Name)


# --------------------------------------------------
# 4. INTEGER (int)
# --------------------------------------------------

age = 24
number_of_employees = 150

print("\nInteger Examples:")
print(age)
print(type(age))
print(number_of_employees)


# --------------------------------------------------
# 5. FLOAT (float)
# --------------------------------------------------

salary = 45000.50
model_accuracy = 0.9724

print("\nFloat Examples:")
print(salary)
print(type(salary))
print(model_accuracy)


# --------------------------------------------------
# 6. STRING (str)
# --------------------------------------------------

employee_name = "Ashutosh"
department = 'Technical Consulting'

print("\nString Examples:")
print(employee_name)
print(type(employee_name))
print(department)


# --------------------------------------------------
# 7. BOOLEAN (bool)
# --------------------------------------------------

is_logged_in = True
is_account_locked = False

print("\nBoolean Examples:")
print(is_logged_in)
print(type(is_logged_in))
print(is_account_locked)


# --------------------------------------------------
# 8. NONE TYPE
# --------------------------------------------------

# None represents the absence of a value.

employee_manager = None

print("\nNoneType Example:")
print(employee_manager)
print(type(employee_manager))


# --------------------------------------------------
# 9. LIST (list)
# --------------------------------------------------

# A list stores multiple values and can be modified.

employee_skills = ["Python", "Networking", "GenAI"]

employee_skills.append("SQL")

print("\nList Example:")
print(employee_skills)
print(type(employee_skills))


# --------------------------------------------------
# 10. TUPLE (tuple)
# --------------------------------------------------

# A tuple is ordered but cannot be modified.

employee_location = ("Bangalore", "India")

print("\nTuple Example:")
print(employee_location)
print(type(employee_location))


# --------------------------------------------------
# 11. DICTIONARY (dict)
# --------------------------------------------------

# A dictionary stores information as key-value pairs.

employee = {
    "name": "Ashutosh",
    "id": 101,
    "department": "IT",
    "salary": 45000
}

print("\nDictionary Example:")
print(employee)
print(employee["name"])
print(employee["salary"])
print(type(employee))


# --------------------------------------------------
# 12. SET (set)
# --------------------------------------------------

# A set stores unique values and removes duplicates.

skills = {"Python", "Java", "Python", "SQL"}

print("\nSet Example:")
print(skills)
print(type(skills))


# --------------------------------------------------
# 13. TYPE() AND ISINSTANCE()
# --------------------------------------------------

# type() returns the data type of an object.
# isinstance() checks whether an object belongs to a type.

age = 24

print("\nType Checking:")
print(type(age))
print(isinstance(age, int))
print(isinstance(age, str))


# --------------------------------------------------
# 14. BYTES
# --------------------------------------------------

# Bytes store data as a sequence of byte values.

message = b"Abc"

print("\nBytes Example:")
print(message)
print(type(message))

# Access individual byte values using indexing.
print(message[0])
print(message[1])
print(message[2])


# --------------------------------------------------
# 15. ENCODING AND DECODING
# --------------------------------------------------

# encode() converts a string into bytes.
# decode() converts bytes back into a string.

text_message = "Hello Python"

encoded_message = text_message.encode()

print("\nEncoded Message:")
print(encoded_message)
print(type(encoded_message))

decoded_message = encoded_message.decode()

print("\nDecoded Message:")
print(decoded_message)
print(type(decoded_message))



# Final Day 1 revision: None, print() and bytes

# 1. Understanding None
result = None

print(result)
print(type(result))


# 2. Understanding the return value of print()
rv = print("Hello")

print(rv)
print(rv == None)
print(type(rv))


# 3. print() inside a conditional statement
if print("Hello"):
    print("Yes")
else:
    print("No")


# 4. Creating a bytes object
v = b"Abc"

print(type(v))
print(v[0])
print(v[-1])


# 5. Iterating over bytes
for item in v:
    print(item)


# 6. Convert bytes into a string
decoded_text = v.decode("utf-8")
print(decoded_text)


# 7. Convert a string into bytes
msg = "This is test message device-A"

transmit = msg.encode("utf-8")
print(transmit)


# 8. Convert transmitted bytes back into text
final_msg = transmit.decode("utf-8")
print(final_msg)


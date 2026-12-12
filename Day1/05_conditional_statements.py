
# Day 1 - File 05
# Python Conditional Statements

# 1. Simple if statement
port = 5900

if port > 5000:
    print("Port is above 5000")


# 2. if-else statement
age = 17

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote yet")


# 3. if-elif-else statement
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D")


# 4. Checking truthy and falsy values
print(bool(""))
print(bool("kk"))
print(bool(None))
print(bool(0))
print(bool(10))


# 5. Checking whether user input is empty
n = input("Enter a value: ")

if n:
    print(f"Your input is: {n}")
else:
    print("Sorry, your input is missing")


# 6. Login and port validation (nested if)
login_name = input("Enter a login name: ")

if login_name == "root" or login_name == "admin":
    port = input("Enter a port number: ")

    if int(port) > 5000 and int(port) < 6000:
        app = "CRM"
    else:
        app = "demoApp"

    print(f"App name is: {app}, running port number: {port}")
else:
    print("Sorry, you are not admin")


# 7. Select a shell profile based on shell name
shell_name = input("Enter a shell name: ")

if shell_name == "bash":
    profile_name = "/etc/bashrc"
elif shell_name == "ksh":
    profile_name = "/etc/kshrc"
elif shell_name == "csh":
    profile_name = "/etc/cshrc"
else:
    shell_name = "/bin/nologin"
    profile_name = "/etc/profile"

print(
    f"Shell name is: {shell_name} "
    f"and profile filename: {profile_name}"
)

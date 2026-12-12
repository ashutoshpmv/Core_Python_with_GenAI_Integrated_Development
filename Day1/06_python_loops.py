
# Day 1 - File 06
# Python Loops: while, for, break and continue


# 1. while loop
i = 0

while i < 5:
    print(f"i value: {i}")
    i = i + 1


# 2. A while loop with a False condition
while False:
    print("Hello")


# 3. PIN verification using while and break
pin = 1234
count = 0
max_attempts = 3

while count < max_attempts:
    p = input("Enter a PIN number: ")
    count = count + 1

    if p.isdigit() and int(p) == pin:
        print(f"Success! PIN matched on attempt {count}")
        break

if p.isdigit() and int(p) != pin:
    print("PIN is blocked")
elif not p.isdigit():
    print("Invalid PIN format")


# 4. for loop with a string
for var in "python":
    print("var value:", var)
    print("----------------")


# 5. for loop with a two-character string
for var in "Ab":
    print("var value:", var)
    print("----------------")


# 6. Using break in a for loop
for var in "abcdef":
    if var == "c":
        break
    else:
        print(var)


# 7. Using continue in a for loop
for var in "abcdef":
    if var == "c":
        continue
    else:
        print(var)


# 8. Sum of digits in a string
s = "123456789"
total = 0

for var in s:
    total = total + int(var)
else:
    print(f"Sum of {s} is {total}")


# 9. Extra example: print even numbers from 1 to 10
for number in range(1, 11):
    if number % 2 != 0:
        continue

    print(number)

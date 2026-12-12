
# Day 1 - File 07
# Python Strings: indexing, slicing and string methods


# 1. Working with device information
hostname = "BLR-CORE-R01"
ip_address = "192.168.1.10"
interface = "GigabitEthernet0/1"

print(type(hostname))
print(type(ip_address))


# 2. Strings are immutable
device = "router"

# We cannot change a character directly.
# device[0] = "R"  # This raises TypeError.

# Create a new string with the required change.
device = "R" + device[1:]
print(device)


# 3. Positive indexing
hostname = "router01"

print(hostname[0])
print(hostname[1])
print(hostname[5])


# 4. Negative indexing
print(hostname[-1])
print(hostname[-2])
print(hostname[-3])


# 5. String slicing
device_name = "BLR-CORE-R01"

print(device_name[0:3])    # Location
print(device_name[4:8])    # Device role
print(device_name[9:12])   # Device number

print(device_name[4:])
print(device_name[:3])


# 6. Negative slicing
mac_address = "A1B2C3D4E5F6"

print(mac_address[-4:])
print(mac_address[-6:])


# 7. Find the length of strings
print(len(device_name))
print(len(ip_address))
print(len(interface))


# 8. Convert strings to uppercase and lowercase
status = "interface is UP"

print(status.upper())
print(status.lower())


# 9. Convert text to title case
device_description = "cisco core router"

print(device_description.title())


# 10. Check whether text is uppercase
device_code = "ROUTER01"

print(device_code.isupper())


# 11. Check whether input contains only digits
vlan_id = "100"

print(vlan_id.isdigit())

vlan_name = "VLAN100"

print(vlan_name.isdigit())


# 12. Remove unwanted whitespace
hostname = "   BLR-CORE-R01   "

print(hostname.strip())
print(hostname.lstrip())
print(hostname.rstrip())


# 13. Remove specified characters from the edges
device_output = ":::router:::"

print(device_output.strip(":"))


# 14. Count words or status occurrences in logs
log_data = "UP DOWN UP UP DOWN"

print(log_data.count("UP"))
print(log_data.count("DOWN"))


# 15. Check whether a service name is empty
service_name = input("Enter a service name: ")

if len(service_name) == 0:
    print("You have not entered anything")
else:
    print(f"Service name is: {service_name}")


# 16. Validate numeric input and add 100
n = input("Enter a numeric value: ")

if n.isdigit():
    n = int(n) + 100
    print(f"Updated value: {n}")
else:
    print(f"Sorry, {n} is not a digit")


# 17. Basic log analysis
log = """
ERROR: Device unreachable
INFO: Connection established
ERROR: Request timeout
INFO: Configuration saved
"""

print("Number of ERROR entries:", log.count("ERROR"))
print("Number of INFO entries:", log.count("INFO"))

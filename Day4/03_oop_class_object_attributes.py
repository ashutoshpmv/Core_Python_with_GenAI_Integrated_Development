# ==============================================================
# FILE 3: 03_oop_class_object_attributes.py
# TOPICS : OOP basics, class (blueprint), object (instance),
#          attributes, methods, self, class vs object attributes,
#          add / modify / delete attributes, __dict__,
#          function vs method
# THEME  : Router class
# ==============================================================


# ---------- 1. CLASS = blueprint (a user-defined TYPE) ----------
class Router:
    # Class attribute: shared by ALL Router objects
    vendor = "Cisco"
    max_interfaces = 4

    # Method: a function inside a class. First parameter is always 'self'
    def show_info(self):
        print(f"Router {self.hostname} ({self.vendor}) IP={self.ip}")

    def ping(self, target_ip):
        print(f"{self.hostname} pinging {target_ip} ...")

print(type(Router))                        # <class 'type'>
print(type(int), type(float), type(list))  # all are <class 'type'>


# ---------- 2. OBJECT = instance created from the class ----------
r1 = Router()           # create an object
r1.hostname = "R1"      # attributes can be created on the object
r1.ip = "10.0.0.1"

print(r1.hostname)      # R1
print(Router.vendor)    # Cisco  -> class attribute via class name
print(r1.vendor)        # Cisco  -> object can read class attribute


# ---------- 3. Wrong attribute name -> AttributeError ----------
try:
    print(r1.Hostname)  # wrong case
except AttributeError as e:
    print("Error:", e)


# ---------- 4. Modify, add and delete attributes ----------
r1.ip = "10.0.0.254"        # modify an existing attribute
print(r1.ip)

r1.location = "Pune DC"     # add a NEW attribute to an existing object
print(r1.location)

del r1.location             # delete an attribute


# ---------- 5. Methods: calling them ----------
r1.show_info()              # Python internally does Router.show_info(r1)
Router.show_info(r1)        # same call written the long way
r1.ping("8.8.8.8")


# ---------- 6. What is 'self'? ----------
class Demo:
    def who(self):
        print("inside method, self =", self)

d = Demo()
print("outside, d          =", d)   # same address as self
d.who()                             # self is filled in automatically


# ---------- 7. Class attribute vs object attribute ----------
r2 = Router()
r2.hostname = "R2"

Router.vendor = "Juniper"           # change the CLASS attribute
print(r1.vendor, r2.vendor)         # Juniper Juniper -> both changed (shared)

r1.vendor = "Huawei"                # creates an OBJECT attribute for r1 only
print(r1.vendor, r2.vendor)         # Huawei Juniper  -> only r1 changed
print(Router.vendor)                # Juniper         -> class unchanged


# ---------- 8. __dict__ shows an object's own attributes ----------
print(r1.__dict__)                  # {'hostname': 'R1', 'ip': '10.0.0.254', 'vendor': 'Huawei'}


# ---------- 9. Function vs Method ----------
def greet():                        # plain function, no class
    print("Hello from function")

greet()
# greet(10)   # TypeError: greet() takes 0 positional arguments but 1 was given

class Box:
    def hello(self):                # method: takes self
        print("Hello from method")

b = Box()
b.hello()        # Python passes b as self automatically
# b.hello(10, 20) is the same as Box.hello(b, 10, 20)

# ==============================================================
# FILE 6: 06_decorators_callables_genai.py
# TOPICS : functions are objects, callable(), __call__,
#          decorators (@), *args / **kwargs wrapper,
#          Gen-AI style chain  prompt | llm  built with __call__ and __or__
# THEME  : Logging ping calls, admin-only router reboot,
#          LLM answering networking questions
# ==============================================================


# ---------- 1. Functions are OBJECTS ----------
def f1():
    print("Hi")

print(type(f1))        # <class 'function'>
print(callable(f1))    # True -> it can be called with ()
f1()                   # Hi


# ---------- 2. __call__ : make an OBJECT callable ----------
class Pinger:
    def __init__(self, target):
        self.target = target

    def __call__(self):              # runs when we write  obj()
        print(f"Pinging {self.target} ...")

p = Pinger("8.8.8.8")
print(callable(p))   # True
p()                  # calls __call__


# ---------- 3. DECORATOR: add features WITHOUT changing the function ----------
# Like a web app adding a "News" page without rewriting the other pages.

def log_call(func):                       # decorator receives a function
    def wrapper(*args, **kwargs):         # accepts any arguments
        print(f"[LOG] calling {func.__name__} with {args} {kwargs}")
        result = func(*args, **kwargs)    # run the original function
        print(f"[LOG] {func.__name__} finished")
        return result
    return wrapper

# Manual way (what @ does behind the scenes)
def ping_host(ip):
    print(f"Reply from {ip}: time=12ms")

ping_host = log_call(ping_host)           # replace with wrapper
ping_host("8.8.8.8")

# Decorator syntax (same thing, cleaner)
@log_call
def check_port(ip, port):
    print(f"Port {port} on {ip} is OPEN")

check_port("10.0.0.5", 443)


# ---------- 4. Another decorator: access control ----------
def admin_only(func):
    def wrapper(user, *args):
        if user != "admin":
            print(f"Access denied for {user}")
            return None
        return func(user, *args)
    return wrapper

@admin_only
def reboot_router(user, router):
    print(f"{router} rebooted by {user}")

reboot_router("guest", "R1")    # blocked
reboot_router("admin", "R1")    # allowed


# ---------- 5. Gen AI style chain:  prompt | llm ----------
# Libraries like LangChain do:  chain = prompt | llm  and then  chain("topic")
# Below is a tiny version built with __call__ (callable objects) and __or__ (the | operator).

class Runnable:
    def __or__(self, other):              # runs when we write  a | b
        return Pipeline(self, other)

class PromptTemplate(Runnable):
    def __init__(self, template):
        self.template = template

    def __call__(self, topic):            # callable object
        return self.template.format(topic=topic)

class FakeLLM(Runnable):                  # pretend LLM (no API key needed)
    def __call__(self, prompt):
        return f"[LLM answer for -> '{prompt}']"

class Pipeline(Runnable):
    def __init__(self, first, second):
        self.first = first
        self.second = second

    def __call__(self, x):
        return self.second(self.first(x))  # output of first goes into second

prompt = PromptTemplate("Explain {topic} in 3 bullet points")
llm = FakeLLM()
chain = prompt | llm                       # builds a Pipeline object

print(callable(chain))                     # True
print(chain("TCP three-way handshake"))

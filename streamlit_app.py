
from pathlib import Path
import ipaddress
import streamlit as st

st.set_page_config(
    page_title="Python Learning Lab",
    page_icon="🐍",
    layout="wide"
)

ROOT = Path(__file__).parent

# Each lesson has a concept, example, output and revision note.
LESSONS = {
    "01_programming_styles.py": {
        "title": "Programming Styles and Functions",
        "concept": "Python supports different programming approaches. Functions help us organize reusable logic.",
        "example": """def check_device_status(device):
    return f"{device} is reachable"

print(check_device_status("Router-01"))""",
        "output": "Router-01 is reachable",
        "revision": "A function is defined using def. Functions improve code reuse and readability."
    },
    "02_variables_and_data_types.py": {
        "title": "Variables and Data Types",
        "concept": "Variables store information. Python supports numbers, strings, Boolean values and collections.",
        "example": """hostname = "Router-01"
ip_address = "192.168.1.1"
port = 443
is_active = True

print(type(hostname))
print(type(port))
print(type(is_active))""",
        "output": "<class 'str'>\n<class 'int'>\n<class 'bool'>",
        "revision": "Use type() to inspect a value's type. Python is dynamically typed."
    },
    "03_input_output_and_typecasting.py": {
        "title": "Input, Output and Typecasting",
        "concept": "input() accepts user input as a string. Typecasting converts values into other data types.",
        "example": """port = input("Enter port: ")
port = int(port)

print(f"Selected port: {port}")
print(type(port))""",
        "output": "Enter port: 443\nSelected port: 443\n<class 'int'>",
        "revision": "Remember: input() always returns a string. Convert it before numerical calculations."
    },
    "04_python_operators.py": {
        "title": "Python Operators",
        "concept": "Operators perform arithmetic, comparisons, logical checks and membership tests.",
        "example": """port = 443

print(port + 1)
print(port > 100)
print(port > 0 and port < 1024)
print(port in [22, 80, 443])""",
        "output": "444\nTrue\nTrue\nTrue",
        "revision": "Understand arithmetic, relational, logical and membership operators."
    },
    "05_conditional_statements.py": {
        "title": "Conditional Statements",
        "concept": "Conditional statements allow a program to make decisions based on conditions.",
        "example": """port = 22

if port == 22:
    print("SSH service")
elif port == 443:
    print("HTTPS service")
else:
    print("Other service")""",
        "output": "SSH service",
        "revision": "Use if, elif and else to control the execution path."
    },
    "06_python_loops.py": {
        "title": "Python Loops",
        "concept": "Loops repeat a block of code. for is useful for iterating over collections; while repeats while a condition is true.",
        "example": """devices = ["Router", "Switch", "Firewall"]

for device in devices:
    print(f"Checking {device}")""",
        "output": "Checking Router\nChecking Switch\nChecking Firewall",
        "revision": "Understand for, while, range(), break and continue."
    },
    "07_python_strings.py": {
        "title": "Python Strings",
        "concept": "Strings represent text. Python provides indexing, slicing and built-in methods to manipulate strings.",
        "example": """hostname = "  ROUTER-01  "

clean_name = hostname.strip().lower()

print(clean_name)
print(len(clean_name))
print(clean_name.upper())""",
        "output": "router-01\n9\nROUTER-01",
        "revision": "Strings are immutable. Methods such as strip(), lower() and upper() return new strings."
    }
}


def get_days():
    return sorted(
        [p for p in ROOT.iterdir()
         if p.is_dir() and p.name.lower().startswith("day")],
        key=lambda p: p.name.lower()
    )


def get_files(folder):
    return sorted(folder.glob("*.py"))


st.title("🐍 Python Learning Lab")
st.subheader("Core Python with GenAI — 5-Day Learning Journey")
st.write(
    "Learn Python through concepts, practical IT examples, "
    "code walkthroughs and interactive exercises."
)

days = get_days()

if not days:
    st.warning("Please add a Day folder with Python files.")
    st.stop()

st.sidebar.title("📚 Learning Roadmap")
selected_day = st.sidebar.selectbox(
    "Choose your day",
    days,
    format_func=lambda p: p.name.upper()
)

files = get_files(selected_day)

col1, col2, col3 = st.columns(3)
col1.metric("Available Days", len(days))
col2.metric("Python Files", len(files))
col3.metric("Learning Journey", "5 Days")

st.divider()
st.header(f"📖 {selected_day.name.upper()} Learning Material")

if not files:
    st.info("No Python files found in this folder yet.")
    st.stop()

selected_file = st.selectbox(
    "Select a topic",
    files,
    format_func=lambda p: p.stem.replace("_", " ").title()
)

source_code = selected_file.read_text(encoding="utf-8")
lesson = LESSONS.get(selected_file.name)

if lesson:
    st.title(lesson["title"])
    st.markdown("### 💡 Concept")
    st.write(lesson["concept"])

    st.markdown("### 🌐 Practical IT Example")
    st.write("The following example applies the concept to a networking scenario.")

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Example Code", "Expected Output", "Original Python File", "Revision Notes"]
    )

    with tab1:
        st.code(lesson["example"], language="python")

    with tab2:
        st.code(lesson["output"], language="text")

    with tab3:
        st.caption(f"Original repository file: {selected_file.name}")
        st.code(source_code, language="python")

    with tab4:
        st.info(lesson["revision"])

else:
    st.title(selected_file.stem.replace("_", " ").title())
    st.info("Lesson explanation will be added soon.")
    st.code(source_code, language="python")

st.divider()
st.header("🧪 Interactive Networking Playground")

lab = st.selectbox(
    "Choose an exercise",
    ["IP Address Validator", "Network Port Checker", "Hostname Formatter"]
)

if lab == "IP Address Validator":
    ip = st.text_input("Enter an IP address", "192.168.1.10")

    if st.button("Validate IP"):
        try:
            address = ipaddress.ip_address(ip.strip())
            st.success(f"Valid IPv{address.version} address")
            st.write("Private IP:", address.is_private)
        except ValueError:
            st.error("Invalid IP address.")

elif lab == "Network Port Checker":
    port = st.number_input(
        "Enter port number",
        min_value=0,
        max_value=65535,
        value=443
    )

    if st.button("Check Port"):
        if port == 0:
            st.warning("Port 0 is reserved.")
        elif port <= 1023:
            st.success("Well-known port range")
        elif port <= 49151:
            st.info("Registered port range")
        else:
            st.info("Dynamic/private port range")

else:
    hostname = st.text_input("Enter hostname", " ROUTER-01 ")

    if st.button("Format Hostname"):
        result = hostname.strip().lower()

        if result:
            st.success(f"Formatted hostname: {result}")
        else:
            st.warning("Enter a hostname.")

st.divider()
st.caption("Python Learning Lab | Built with Python and Streamlit")

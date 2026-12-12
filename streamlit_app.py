
from pathlib import Path
import ipaddress
import streamlit as st

# Basic page configuration
st.set_page_config(
    page_title="Python Learning Lab",
    page_icon="🐍",
    layout="wide"
)

ROOT = Path(__file__).parent

# Discover available day folders automatically
def get_day_folders():
    folders = [
        folder for folder in ROOT.iterdir()
        if folder.is_dir()
        and folder.name.lower().startswith("day")
    ]

    return sorted(folders, key=lambda x: x.name.lower())


def get_python_files(folder):
    return sorted(folder.glob("*.py"))


# Application heading
st.title("🐍 Python Learning Lab")
st.subheader("Core Python with GenAI — 5-Day Learning Journey")

st.write(
    "Learn Python through practical examples, "
    "code walkthroughs and interactive IT exercises."
)

st.divider()

days = get_day_folders()

if not days:
    st.warning("No Day folders found. Add a folder such as Day1.")
    st.stop()

# Sidebar navigation
st.sidebar.title("Learning Roadmap")

selected_day = st.sidebar.selectbox(
    "Choose your learning day",
    days,
    format_func=lambda folder: folder.name.upper()
)

python_files = get_python_files(selected_day)

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric("Available Days", len(days))
col2.metric("Python Files", len(python_files))
col3.metric("Learning Path", "5 Days")

st.divider()

# Day overview
st.header(f"📚 {selected_day.name.upper()} Learning Material")

if not python_files:
    st.info("No Python files uploaded to this folder yet.")
else:
    selected_file = st.selectbox(
        "Choose a Python topic",
        python_files,
        format_func=lambda file: file.stem.replace("_", " ").title()
    )

    code = selected_file.read_text(encoding="utf-8")

    st.subheader(selected_file.stem.replace("_", " ").title())

    tab1, tab2 = st.tabs(["Python Code", "About this file"])

    with tab1:
        st.code(code, language="python")

    with tab2:
        st.write(f"**File:** `{selected_file.name}`")
        st.write(f"**Folder:** `{selected_day.name}`")
        st.write(f"**Lines of code:** {len(code.splitlines())}")

st.divider()

# Interactive networking playground
st.header("🧪 Interactive Networking Playground")

st.write("Try these small Python exercises directly in your browser.")

lab = st.selectbox(
    "Select an exercise",
    [
        "IP Address Validator",
        "Network Port Checker",
        "Hostname Formatter"
    ]
)

if lab == "IP Address Validator":
    ip = st.text_input(
        "Enter an IP address",
        placeholder="192.168.1.10"
    )

    if st.button("Validate IP"):
        try:
            address = ipaddress.ip_address(ip.strip())
            st.success(f"Valid IP address: {address}")
            st.write(f"IP version: IPv{address.version}")
            st.write(f"IP type: {'Private' if address.is_private else 'Public'}")
        except ValueError:
            st.error("Invalid IP address. Please check your input.")

elif lab == "Network Port Checker":
    port = st.number_input(
        "Enter a port number",
        min_value=0,
        max_value=65535,
        value=443
    )

    if st.button("Check Port"):
        if port == 0:
            st.warning("Port 0 is reserved.")
        elif port <= 1023:
            st.success(f"Port {port}: Well-known port range")
        elif port <= 49151:
            st.info(f"Port {port}: Registered port range")
        else:
            st.info(f"Port {port}: Dynamic/private port range")

elif lab == "Hostname Formatter":
    hostname = st.text_input(
        "Enter a hostname",
        placeholder="  ROUTER-01  "
    )

    if st.button("Format Hostname"):
        formatted = hostname.strip().lower()

        if formatted:
            st.success(f"Formatted hostname: {formatted}")
        else:
            st.warning("Please enter a hostname.")

st.divider()

st.caption(
    "Python Learning Lab | Built with Python and Streamlit"
)



from pathlib import Path
import ipaddress
import streamlit as st

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Python Learning Lab",
    page_icon="🐍",
    layout="wide"
)

ROOT = Path(__file__).parent


# ==================================================
# FOUR THEMES
# ==================================================

THEMES = {
    "Midnight": {
        "background": "#0E1117",
        "surface": "#1B2330",
        "sidebar": "#151B26",
        "text": "#F1F5F9",
        "muted": "#A0AEC0",
        "primary": "#A78BFA",
        "border": "#303B4D"
    },

    "Ocean": {
        "background": "#071D2B",
        "surface": "#102F42",
        "sidebar": "#0B2638",
        "text": "#E6F7FF",
        "muted": "#A5C7D8",
        "primary": "#22B8CF",
        "border": "#28536A"
    },

    "Forest": {
        "background": "#101D18",
        "surface": "#1C3026",
        "sidebar": "#16271E",
        "text": "#EAF5EC",
        "muted": "#B0C9B5",
        "primary": "#4CAF78",
        "border": "#345642"
    },

    "Sunset": {
        "background": "#25151B",
        "surface": "#3A2229",
        "sidebar": "#301C23",
        "text": "#FFF0E8",
        "muted": "#D9B9AE",
        "primary": "#FF9466",
        "border": "#62404A"
    }
}


# ==================================================
# THEME SELECTION
# ==================================================

st.sidebar.title("🎨 Appearance")

selected_theme = st.sidebar.selectbox(
    "Choose your theme",
    list(THEMES.keys()),
    key="app_theme"
)

theme = THEMES[selected_theme]

BG = theme["background"]
SURFACE = theme["surface"]
SIDEBAR = theme["sidebar"]
TEXT = theme["text"]
MUTED = theme["muted"]
PRIMARY = theme["primary"]
BORDER = theme["border"]


# ==================================================
# GLOBAL STYLING
# ==================================================

st.markdown(
    f"""
    <style>

    /* Main application */
    .stApp {{
        background-color: {BG} !important;
        color: {TEXT} !important;
    }}

    /* Remove white Streamlit top header */
    header[data-testid="stHeader"],
    [data-testid="stHeader"],
    .stAppHeader {{
        background-color: {BG} !important;
    }}

    /* Top toolbar */
    [data-testid="stToolbar"] {{
        background-color: {BG} !important;
    }}

    /* Main content */
    .stMainBlockContainer {{
        animation: fadeIn 0.65s ease-out;
    }}

    /* Sidebar */
    section[data-testid="stSidebar"] {{
        background-color: {SIDEBAR} !important;
        border-right: 1px solid {BORDER};
    }}

    section[data-testid="stSidebar"] > div {{
        background-color: {SIDEBAR} !important;
    }}

    /* All headings */
    h1, h2, h3, h4 {{
        color: {TEXT} !important;
    }}

    /* Normal text */
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stCaptionContainer"],
    .stMarkdown {{
        color: {TEXT};
    }}

    /* Widget labels */
    [data-testid="stWidgetLabel"],
    [data-testid="stWidgetLabel"] p,
    .stSelectbox label,
    .stTextInput label,
    .stNumberInput label {{
        color: {TEXT} !important;
        opacity: 1 !important;
    }}

    /* Sidebar text */
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] p {{
        color: {TEXT} !important;
    }}

    /* Select boxes and input fields */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    div[data-baseweb="base-input"] {{
        border-radius: 9px;
    }}

    /* Buttons */
    .stButton > button {{
        border-radius: 10px;
        border: 1px solid {BORDER};
        transition: all 0.25s ease;
    }}

    .stButton > button:hover {{
        transform: translateY(-2px);
        border-color: {PRIMARY};
        box-shadow: 0 5px 16px rgba(0, 0, 0, 0.18);
    }}

    /* Code blocks */
    .stCodeBlock {{
        border-radius: 12px;
        overflow: hidden;
        border: 1px solid {BORDER};
    }}

    /* Tabs */
    .stTabs [data-baseweb="tab"] {{
        color: {TEXT} !important;
        transition: all 0.2s ease;
    }}

    .stTabs [aria-selected="true"] {{
        color: {PRIMARY} !important;
    }}

    /* Dividers */
    hr {{
        border-color: {BORDER} !important;
        opacity: 0.65;
    }}

    /* Animations */
    @keyframes fadeIn {{
        from {{
            opacity: 0;
            transform: translateY(10px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}

    /* Smooth sidebar */
    section[data-testid="stSidebar"] {{
        transition: background-color 0.3s ease;
    }}

    /* Alerts */
    div[data-testid="stAlert"] {{
        border-radius: 12px;
    }}

    /* Accessibility */
    @media (prefers-reduced-motion: reduce) {{
        *, *::before, *::after {{
            animation: none !important;
            transition: none !important;
        }}
    }}

/* Make Streamlit toolbar icons visible */
header[data-testid="stHeader"] {
    background-color: #071D2B !important;
}

header[data-testid="stHeader"] button {
    color: #E6F7FF !important;
}

header[data-testid="stHeader"] svg {
    color: #E6F7FF !important;
    filter: brightness(0) invert(1);
}

[data-testid="stToolbar"] {
    color: #E6F7FF !important;
}

    </style>
    """,
    unsafe_allow_html=True
)


# ==================================================
# DAY FOLDER DETECTION
# ==================================================

def get_day_folders():
    folders = [
        folder for folder in ROOT.iterdir()
        if folder.is_dir()
        and folder.name.lower().startswith("day")
    ]

    return sorted(
        folders,
        key=lambda folder: folder.name.lower()
    )


def get_python_files(folder):
    return sorted(folder.glob("*.py"))


# ==================================================
# APPLICATION HEADER
# ==================================================

st.title("🐍 Python Learning Lab")

st.subheader(
    "Core Python with GenAI — 5-Day Learning Journey"
)

st.write(
    "Learn Python through practical examples, "
    "code walkthroughs and interactive IT exercises."
)

st.divider()


# ==================================================
# LEARNING ROADMAP
# ==================================================

days = get_day_folders()

if not days:
    st.warning(
        "No Day folders found. Add a folder such as Day1."
    )
    st.stop()

st.sidebar.divider()
st.sidebar.title("📚 Learning Roadmap")

selected_day = st.sidebar.selectbox(
    "Choose your learning day",
    days,
    format_func=lambda folder: folder.name.upper()
)

python_files = get_python_files(selected_day)


# ==================================================
# CUSTOM DASHBOARD METRIC CARDS
# ==================================================


def metric_card(label, value):
    html = f"""<div style="
        background-color: {SURFACE};
        border: 1px solid {BORDER};
        border-radius: 14px;
        padding: 22px;
        min-height: 112px;
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    ">
        <div style="
            color: {MUTED};
            font-size: 14px;
            font-weight: 600;
            margin-bottom: 12px;
        ">{label}</div>

        <div style="
            color: {TEXT};
            font-size: 30px;
            font-weight: 700;
        ">{value}</div>
    </div>"""

    st.markdown(html, unsafe_allow_html=True)



col1, col2, col3 = st.columns(3)

with col1:
    metric_card("Available Days", len(days))

with col2:
    metric_card("Python Files", len(python_files))

with col3:
    metric_card("Learning Path", "5 Days")


st.divider()


# ==================================================
# DAY OVERVIEW AND PYTHON CODE VIEWER
# ==================================================

st.header(
    f"📚 {selected_day.name.upper()} Learning Material"
)

if not python_files:

    st.info(
        "No Python files uploaded to this folder yet."
    )

else:

    selected_file = st.selectbox(
        "Choose a Python topic",
        python_files,
        format_func=lambda file: (
            file.stem.replace("_", " ").title()
        )
    )

    code = selected_file.read_text(
        encoding="utf-8"
    )

    st.subheader(
        selected_file.stem.replace("_", " ").title()
    )

    tab1, tab2 = st.tabs(
        ["Python Code", "About this file"]
    )

    with tab1:

        st.code(
            code,
            language="python"
        )

    with tab2:

        st.write(f"**File:** `{selected_file.name}`")

        st.write(
            f"**Folder:** `{selected_day.name}`"
        )

        st.write(
            f"**Lines of code:** {len(code.splitlines())}"
        )


st.divider()


# ==================================================
# INTERACTIVE NETWORKING PLAYGROUND
# ==================================================

st.header("🧪 Interactive Networking Playground")

st.write(
    "Try these small Python exercises directly in your browser."
)

lab = st.selectbox(
    "Select an exercise",
    [
        "IP Address Validator",
        "Network Port Checker",
        "Hostname Formatter"
    ]
)


# IP ADDRESS VALIDATOR

if lab == "IP Address Validator":

    ip = st.text_input(
        "Enter an IP address",
        placeholder="192.168.1.10"
    )

    if st.button("Validate IP"):

        try:

            address = ipaddress.ip_address(ip.strip())

            st.success(
                f"Valid IP address: {address}"
            )

            st.write(
                f"IP version: IPv{address.version}"
            )

            st.write(
                f"IP type: {'Private' if address.is_private else 'Public'}"
            )

        except ValueError:

            st.error(
                "Invalid IP address. Please check your input."
            )


# NETWORK PORT CHECKER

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

            st.success(
                f"Port {port}: Well-known port range"
            )

        elif port <= 49151:

            st.info(
                f"Port {port}: Registered port range"
            )

        else:

            st.info(
                f"Port {port}: Dynamic/private port range"
            )


# HOSTNAME FORMATTER

elif lab == "Hostname Formatter":

    hostname = st.text_input(
        "Enter a hostname",
        placeholder="  ROUTER-01  "
    )

    if st.button("Format Hostname"):

        formatted = hostname.strip().lower()

        if formatted:

            st.success(
                f"Formatted hostname: {formatted}"
            )

        else:

            st.warning(
                "Please enter a hostname."
            )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "🐍 Python Learning Lab | Built with Python and Streamlit"
)


from pathlib import Path
import ipaddress
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Python Learning Lab",
    page_icon="🐍",
    layout="wide"
)

# Modern styling and subtle animations
st.markdown("""
<style>

/* Main page entrance animation */
@keyframes pageEnter {
    from {
        opacity: 0;
        transform: translateY(14px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.stMainBlockContainer {
    animation: pageEnter 0.7s ease-out;
}

/* Main heading */
h1 {
    font-weight: 750 !important;
    letter-spacing: -1px;
}

/* Section headings */
h2, h3 {
    font-weight: 650 !important;
    letter-spacing: -0.3px;
}

/* Dashboard metric cards */
div[data-testid="stMetric"] {
    padding: 20px;
    border-radius: 14px;
    border: 1px solid rgba(128, 128, 128, 0.22);
    background: rgba(128, 128, 128, 0.045);
    transition: transform 0.25s ease,
                box-shadow 0.25s ease,
                border-color 0.25s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.10);
    border-color: rgba(128, 128, 128, 0.5);
}

/* Buttons */
.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    transition: transform 0.2s ease,
                box-shadow 0.2s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 14px rgba(0, 0, 0, 0.12);
}

/* Select boxes */
div[data-baseweb="select"] {
    border-radius: 10px;
    transition: box-shadow 0.2s ease;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    transition: background-color 0.2s ease,
                border-color 0.2s ease;
    border-radius: 7px 7px 0 0;
}

/* Code blocks */
.stCodeBlock {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid rgba(128, 128, 128, 0.18);
}

/* Networking exercise result messages */
div[data-testid="stAlert"] {
    border-radius: 12px;
    animation: pageEnter 0.35s ease-out;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    border-right: 1px solid rgba(128, 128, 128, 0.15);
}

/* Dividers */
hr {
    opacity: 0.35;
}

/* Respect reduced-motion preferences */
@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation: none !important;
        transition: none !important;
    }
}

/* ===== FIX TEXT VISIBILITY ===== */

/* Dashboard metric labels */
div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #A5C7D8 !important;
    opacity: 1 !important;
}

/* Dashboard metric numbers */
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div {
    color: #E6F7FF !important;
    opacity: 1 !important;
}

/* All widget labels */
div[data-testid="stWidgetLabel"],
div[data-testid="stWidgetLabel"] p,
.stSelectbox label,
.stTextInput label,
.stNumberInput label {
    color: #E6F7FF !important;
    opacity: 1 !important;
}

/* Sidebar labels and text */
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
    color: #E6F7FF !important;
    opacity: 1 !important;
}

/* General descriptive text */
.stMarkdown p,
.stCaption {
    color: #C5D5E0 !important;
}

/* Keep dropdown options readable */
div[data-baseweb="select"] * {
    color: #202A35;
}

/* Keep selected dropdown text readable */
div[data-baseweb="select"] > div {
    background-color: #F5F7FA;
}

</style>
""", unsafe_allow_html=True)

ROOT = Path(__file__).parent


# --------------------------------------------------
# FOUR APPLICATION THEMES
# --------------------------------------------------

THEMES = {
    "Midnight": {
        "background": "#0E1117",
        "surface": "#1B2330",
        "sidebar": "#151B26",
        "text": "#F1F5F9",
        "muted": "#A0AEC0",
        "primary": "#8B5CF6",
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


# --------------------------------------------------
# SIDEBAR: THEME SELECTION
# --------------------------------------------------

st.sidebar.title("🎨 Appearance")

selected_theme = st.sidebar.selectbox(
    "Choose your theme",
    list(THEMES.keys()),
    index=0
)

theme = THEMES[selected_theme]


# --------------------------------------------------
# CUSTOM CSS: ANIMATIONS AND STYLING
# --------------------------------------------------

st.markdown(
    f"""
    <style>

    /* Main application background */
    .stApp {{
        background-color: {theme["background"]};
        color: {theme["text"]};
    }}

    /* Sidebar background */
    section[data-testid="stSidebar"] {{
        background-color: {theme["sidebar"]};
        border-right: 1px solid {theme["border"]};
    }}

    /* Main content entrance animation */
    @keyframes fadeIn {{
        from {{
            opacity: 0;
            transform: translateY(12px);
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
        }}
    }}

    .stMainBlockContainer {{
        animation: fadeIn 0.7s ease-in-out;
    }}

    /* Headings */
    h1, h2, h3 {{
        color: {theme["text"]} !important;
    }}

    /* General text */
    p, label, span {{
        color: inherit;
    }}

    /* Buttons */
    .stButton > button {{
        background-color: {theme["primary"]};
        color: white;
        border: none;
        border-radius: 10px;
        transition: all 0.25s ease-in-out;
    }}

    .stButton > button:hover {{
        transform: translateY(-3px);
        filter: brightness(1.12);
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.25);
    }}

    /* Metrics */
    div[data-testid="stMetric"] {{
        background-color: {theme["surface"]};
        border: 1px solid {theme["border"]};
        padding: 18px;
        border-radius: 12px;
        transition: transform 0.25s ease;
    }}

    div[data-testid="stMetric"]:hover {{
        transform: translateY(-3px);
    }}

    /* Code blocks */
    .stCodeBlock {{
        border-radius: 12px;
        overflow: hidden;
        border: 1px solid {theme["border"]};
    }}

    /* Tabs */
    .stTabs [data-baseweb="tab"] {{
        transition: all 0.2s ease-in-out;
    }}

    .stTabs [aria-selected="true"] {{
        color: {theme["primary"]} !important;
    }}

    /* Select boxes and inputs */
    div[data-baseweb="select"] {{
        border-radius: 8px;
    }}

    /* Dividers */
    hr {{
        border-color: {theme["border"]};
    }}

    /* Footer */
    footer {{
        visibility: hidden;
    }}

    /* Respect reduced-motion preferences */
    @media (prefers-reduced-motion: reduce) {{
        *, *::before, *::after {{
            animation-duration: 0.01ms !important;
            transition-duration: 0.01ms !important;
        }}
    }}

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# AUTOMATIC DAY FOLDER DETECTION
# --------------------------------------------------

def get_day_folders():
    folders = [
        folder for folder in ROOT.iterdir()
        if folder.is_dir()
        and folder.name.lower().startswith("day")
    ]

    return sorted(folders, key=lambda x: x.name.lower())


def get_python_files(folder):
    return sorted(folder.glob("*.py"))


# --------------------------------------------------
# APPLICATION HEADING
# --------------------------------------------------

st.title("🐍 Python Learning Lab")

st.subheader(
    "Core Python with GenAI — 5-Day Learning Journey"
)

st.write(
    "Learn Python through practical examples, "
    "code walkthroughs and interactive IT exercises."
)

st.divider()


# --------------------------------------------------
# SIDEBAR: LEARNING ROADMAP
# --------------------------------------------------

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


# --------------------------------------------------
# DASHBOARD METRICS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

col1.metric("Available Days", len(days))
col2.metric("Python Files", len(python_files))
col3.metric("Learning Path", "5 Days")

st.divider()


# --------------------------------------------------
# DAY OVERVIEW AND CODE VIEWER
# --------------------------------------------------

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


# --------------------------------------------------
# INTERACTIVE NETWORKING PLAYGROUND
# --------------------------------------------------

st.header("🧪 Interactive Networking Playground")

st.write(
    "Try these small Python exercises directly "
    "in your browser."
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

            address = ipaddress.ip_address(
                ip.strip()
            )

            st.success(
                f"Valid IP address: {address}"
            )

            st.write(
                f"IP version: IPv{address.version}"
            )

            st.write(
                f"IP type: "
                f"{'Private' if address.is_private else 'Public'}"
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


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "🐍 Python Learning Lab | "
    "Built with Python and Streamlit"
)

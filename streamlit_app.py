
from pathlib import Path
import ipaddress
import sys
import tempfile

import streamlit as st


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Python Learning Lab",
    page_icon="🐍",
    layout="wide"
)

ROOT = Path(__file__).parent


# =========================================================
# 2. DISCOVER DAY FOLDERS
# =========================================================

def get_day_folders():

    folders = [
        folder for folder in ROOT.iterdir()
        if folder.is_dir()
        and folder.name.lower().startswith("day")
    ]

    return sorted(folders, key=lambda x: x.name.lower())


def get_python_files(folder):

    return sorted(folder.glob("*.py"))


# =========================================================
# 3. SIDEBAR NAVIGATION
# =========================================================

st.sidebar.title("🐍 Python Learning Lab")
st.sidebar.caption("Core Python with GenAI")

days = get_day_folders()

page = st.sidebar.radio(
    "Navigation",
    [
        "Learning Dashboard",
        "Log Analyzer"
    ]
)


# =========================================================
# 4. LEARNING DASHBOARD
# =========================================================

if page == "Learning Dashboard":

    st.title("🐍 Python Learning Lab")

    st.subheader(
        "Core Python with GenAI — Learning Journey"
    )

    st.write(
        "Learn Python through practical examples, "
        "code walkthroughs and interactive IT exercises."
    )

    st.divider()

    if not days:
        st.warning(
            "No Day folders found. Add a folder such as Day1."
        )
        st.stop()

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
            format_func=lambda file:
                file.stem.replace("_", " ").title()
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
            st.write(f"**Folder:** `{selected_day.name}`")
            st.write(
                f"**Lines of code:** {len(code.splitlines())}"
            )

    st.divider()

    # =====================================================
    # 5. INTERACTIVE NETWORKING PLAYGROUND
    # =====================================================

    st.header(
        "🧪 Interactive Networking Playground"
    )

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

                st.write(f"IP version: IPv{address.version}")

                st.write(
                    f"IP type: {'Private' if address.is_private else 'Public'}"
                )

            except ValueError:

                st.error(
                    "Invalid IP address. Please check your input."
                )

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

                st.warning("Please enter a hostname.")


# =========================================================
# 6. DAY 6 - LOG ANALYZER DASHBOARD
# =========================================================

elif page == "Log Analyzer":

    st.title("📊 Log File Analyzer")

    st.subheader(
        "Day 6 | Operational Log Monitoring & Error Analysis"
    )

    st.write(
        "Analyze application logs, identify recurring errors, "
        "monitor recent failures and generate reports."
    )

    st.divider()

    # -----------------------------------------------------
    # Locate Day6 project
    # -----------------------------------------------------

    PROJECT_DIR = (
        ROOT / "Day6" / "log_analyzer_project"
    )

    if not PROJECT_DIR.exists():

        st.error(
            "Day6/log_analyzer_project folder was not found. "
            "Please check your project structure."
        )

        st.stop()

    # -----------------------------------------------------
    # Import original Python modules
    # -----------------------------------------------------

    if str(PROJECT_DIR) not in sys.path:

        sys.path.insert(0, str(PROJECT_DIR))

    try:

        from src.parser import parse_log_iterator
        from src.analyzer import LogAnalyzer

    except ImportError as error:

        st.error(
            f"Unable to import Log Analyzer modules: {error}"
        )

        st.stop()

    # -----------------------------------------------------
    # File selection
    # -----------------------------------------------------

    st.subheader("📂 Input Log File")

    sample_file = (
        PROJECT_DIR / "data" / "app_sample_500.log"
    )

    uploaded_file = st.file_uploader(
        "Upload a .log or .txt file",
        type=["log", "txt"],
        key="log_upload"
    )

    use_sample = st.checkbox(
        "Use the default 500-line sample dataset",
        value=uploaded_file is None,
        key="use_sample_log"
    )

    # Top N selection
    top_n = st.slider(
        "Number of recurring errors to display",
        min_value=3,
        max_value=20,
        value=5,
        help="Select how many of the most frequent error patterns to display."
    )

    analyze_button = st.button(
        "🔍 Analyze Log File",
        type="primary",
        use_container_width=True
    )

    # -----------------------------------------------------
    # Run analysis
    # -----------------------------------------------------

    if analyze_button:

        input_path = None
        temporary_file = False

        try:

            if uploaded_file is not None and not use_sample:

                with tempfile.NamedTemporaryFile(
                    mode="wb",
                    suffix=".log",
                    delete=False
                ) as temp_file:

                    temp_file.write(
                        uploaded_file.getvalue()
                    )

                    input_path = Path(temp_file.name)
                    temporary_file = True

                source_name = uploaded_file.name

            elif use_sample:

                if not sample_file.exists():

                    st.error(
                        f"Sample file not found: {sample_file}"
                    )

                    st.stop()

                input_path = sample_file
                source_name = sample_file.name

            else:

                st.warning(
                    "Upload a log file or select the sample dataset."
                )

                st.stop()

            with st.spinner("Analyzing log entries..."):

                analyzer = LogAnalyzer(top_n=top_n)

                log_stream = parse_log_iterator(
                    str(input_path),
                    stats=analyzer.stream_stats
                )

                analyzer.process_stream(log_stream)

                text_report = analyzer.build_text_summary(
                    source_name
                )

                with tempfile.TemporaryDirectory() as temp_dir:

                    csv_path = (
                        Path(temp_dir) / "analysis_report.csv"
                    )

                    analyzer.export_csv_report(
                        str(csv_path)
                    )

                    csv_data = csv_path.read_bytes()

                st.session_state["log_result"] = {
                    "analyzer": analyzer,
                    "source": source_name,
                    "text_report": text_report,
                    "csv_data": csv_data,
                    "top_n": top_n
                }

            st.success(
                "Log analysis completed successfully!"
            )

        except Exception as error:

            st.error(
                f"Analysis failed: {error}"
            )

        finally:

            if (
                temporary_file
                and input_path is not None
                and input_path.exists()
            ):

                input_path.unlink()

    # -----------------------------------------------------
    # Dashboard results
    # -----------------------------------------------------

    if "log_result" in st.session_state:

        result = st.session_state["log_result"]

        analyzer = result["analyzer"]

        st.divider()

        st.subheader("📈 Analysis Overview")

        st.caption(
            f"Source file: {result['source']}"
        )

        # -------------------------------------------------
        # Extract statistics
        # -------------------------------------------------

        total_lines = analyzer.stream_stats["total_lines"]

        parsed_lines = analyzer.stream_stats["parsed_lines"]

        malformed_lines = analyzer.stream_stats["malformed_lines"]

        total_errors = (
            analyzer.level_counts["ERROR"]
            + analyzer.level_counts["CRITICAL"]
        )

        total_warnings = analyzer.level_counts["WARNING"]

        total_info = analyzer.level_counts["INFO"]

        # New feature: Report Duration
        report_duration = analyzer.get_report_duration_days()

        # -------------------------------------------------
        # METRICS - MAIN OVERVIEW
        # -------------------------------------------------

        st.markdown("### 📊 Log Processing Statistics")

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric(
            "Total Lines",
            total_lines
        )

        col2.metric(
            "Parsed Lines",
            parsed_lines
        )

        col3.metric(
            "Errors",
            total_errors
        )

        col4.metric(
            "Warnings",
            total_warnings
        )

        col5.metric(
            "Report Duration",
            f"{report_duration} Days"
        )

        # -------------------------------------------------
        # ADDITIONAL METRICS
        # -------------------------------------------------

        st.markdown("### 🔍 Severity Details")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "INFO",
            total_info
        )

        col2.metric(
            "CRITICAL",
            analyzer.level_counts["CRITICAL"]
        )

        col3.metric(
            "Malformed Lines",
            malformed_lines
        )

        # -------------------------------------------------
        # LOG TIME WINDOW
        # -------------------------------------------------

        st.markdown("### 🕒 Log Time Window")

        col1, col2 = st.columns(2)

        col1.metric(
            "First Log Timestamp",
            analyzer.first_timestamp
        )

        col2.metric(
            "Last Log Timestamp",
            analyzer.last_timestamp
        )

        st.caption(
            "Report Duration is calculated using the inclusive "
            "calendar-date range between the earliest and latest "
            "valid log timestamps."
        )

        st.divider()

        # -------------------------------------------------
        # SEVERITY DISTRIBUTION
        # -------------------------------------------------

        st.subheader("🚦 Log Severity Distribution")

        if analyzer.level_counts:

            st.bar_chart(
                dict(analyzer.level_counts)
            )

        else:

            st.info("No severity information available.")

        # -------------------------------------------------
        # CATEGORY BREAKDOWN
        # -------------------------------------------------

        st.subheader("🗂️ Event Classification")

        if analyzer.category_counts:

            st.bar_chart(
                dict(analyzer.category_counts)
            )

        else:

            st.info("No event categories found.")

        st.divider()

        # -------------------------------------------------
        # TOP N RECURRING ERRORS - ALL TIME
        # -------------------------------------------------

        st.subheader(
            f"🔥 Top {result['top_n']} Recurring Errors - All Time"
        )

        st.caption(
            "Errors are grouped by module and normalized error message. "
            "The ranking is based on their total occurrence count."
        )

        top_errors = analyzer.get_top_errors()

        if top_errors:

            st.dataframe(
                top_errors,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("#### Recurring Error Frequency")

            st.bar_chart({
                f"#{item['rank']} - {item['module']}":
                item["occurrences"]
                for item in top_errors
            })

        else:

            st.info("No recurring errors found.")

        st.divider()

        # -------------------------------------------------
        # RECENT RECURRING ERRORS - LAST 7 DAYS
        # -------------------------------------------------

        st.subheader(
            f"📅 Top {result['top_n']} Errors - Last 7 Days"
        )

        st.caption(
            "Displays the most frequent ERROR and CRITICAL patterns "
            "whose timestamps fall within the last seven days."
        )

        recent_errors = analyzer.get_recent_top_errors()

        if recent_errors:

            st.dataframe(
                recent_errors,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("#### Recent Error Frequency")

            st.bar_chart({
                f"#{item['rank']} - {item['module']}":
                item["occurrences"]
                for item in recent_errors
            })

        else:

            st.info(
                "No ERROR or CRITICAL entries in the last 7 days."
            )

        st.divider()

        # -------------------------------------------------
        # MODULE ACTIVITY
        # -------------------------------------------------

        st.subheader("🖥️ Module Activity")

        if analyzer.module_counts:

            st.bar_chart(
                dict(analyzer.module_counts)
            )

        else:

            st.info("No module activity found.")

        st.divider()

        # -------------------------------------------------
        # DOWNLOAD REPORTS
        # -------------------------------------------------

        st.subheader("📥 Download Analysis Reports")

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                "📄 Download TXT Report",
                data=result["text_report"],
                file_name="analysis_report.txt",
                mime="text/plain",
                use_container_width=True
            )

        with col2:

            st.download_button(
                "📊 Download CSV Report",
                data=result["csv_data"],
                file_name="analysis_report.csv",
                mime="text/csv",
                use_container_width=True
            )

        with st.expander("📃 View Complete Text Report"):

            st.code(
                result["text_report"],
                language="text"
            )

    else:

        st.info(
            "Select a log file and click Analyze Log File "
            "to display the monitoring dashboard."
        )


# =========================================================
# 7. FOOTER
# =========================================================

st.divider()

st.caption(
    "Python Learning Lab | Built with Python and Streamlit"
)

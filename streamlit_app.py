
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, Iterable, Iterator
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
def filter_last_n_days(
    records: Iterable[Dict[str, str]], days: int
) -> Iterator[Dict[str, str]]:
    """Filter parsed log records to the last N days relative to the latest entry."""
    record_list = list(records)
    if not record_list:
        return iter(())

    latest_dt = max(
        datetime.strptime(rec["timestamp"][:19], "%Y-%m-%d %H:%M:%S")
        for rec in record_list
    )
    cutoff_date = (latest_dt - timedelta(days=days - 1)).date()

    return (
        rec
        for rec in record_list
        if datetime.strptime(rec["timestamp"][:19], "%Y-%m-%d %H:%M:%S").date()
        >= cutoff_date
    )


# 4. LEARNING DASHBOARD
# =========================================================

if page == "Learning Dashboard":

    st.title("🐍 Python Learning Lab")

    st.subheader(
        "Core Python with GenAI — 5-Day Learning Journey"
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

    # Resolve the Day 6 project independently of the terminal's working directory.
    PROJECT_DIR = ROOT / "Day6" / "log_analyzer_project"
    if not PROJECT_DIR.exists():
        st.error("Day6/log_analyzer_project folder was not found. Please check your project structure.")
        st.stop()

    if str(PROJECT_DIR) not in sys.path:
        sys.path.insert(0, str(PROJECT_DIR))

    try:
        from src.analyzer import LogAnalyzer
        from src.logger_config import setup_app_logger
        from src.parser import parse_log_iterator
    except ImportError as error:
        st.error(f"Unable to import Log Analyzer modules: {error}")
        st.stop()

    output_dir = PROJECT_DIR / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    # Header Banner
    st.title("🛡️ Log File Analyzer & Error Monitoring Dashboard")
    st.markdown(
        "**Core Python with GenAI Integrated Development — Cisco** | "
        "Built collaboratively by **Harivansh Chauhan** & **Ashutosh Kumar Singh**"
    )
    st.divider()

    # 1. File Upload Section
    st.subheader("1. Upload Application Log File")
    up_col1, up_col2 = st.columns([2, 1])

    with up_col1:
        uploaded_file = st.file_uploader(
            "Upload a .log or .txt file",
            type=["log", "txt"],
            help="Supports standard application logs with timestamp, severity level, module, and message.",
        )

    with up_col2:
        st.markdown("##### Quick Sample Option")
        use_sample = st.checkbox(
            "Use built-in sample log (`app_sample.log` or `app_sample_500.log`)",
            value=True,
        )
        if uploaded_file is not None:
            file_kb = round(len(uploaded_file.getvalue()) / 1024, 2)
            st.info(f"Selected: **{uploaded_file.name}** ({file_kb} KB)")

    # 2. Report Configuration Options
    st.subheader("2. Configure Report Window & Ranking")
    opt_col1, opt_col2, opt_col3 = st.columns(3)

    with opt_col1:
        duration_choice = st.selectbox(
            "Report Duration (Days)",
            options=[
                "All Days (Full Log)",
                "Last 7 Days",
                "Last 10 Days",
                "Last 15 Days",
                "Custom Days",
            ],
            index=0,
        )

    days_limit = None
    with opt_col2:
        if duration_choice == "Last 7 Days":
            days_limit = 7
            st.number_input("Selected Window (Days)", value=7, disabled=True)
        elif duration_choice == "Last 10 Days":
            days_limit = 10
            st.number_input("Selected Window (Days)", value=10, disabled=True)
        elif duration_choice == "Last 15 Days":
            days_limit = 15
            st.number_input("Selected Window (Days)", value=15, disabled=True)
        elif duration_choice == "Custom Days":
            days_limit = int(
                st.number_input(
                    "Enter Number of Days",
                    min_value=1,
                    max_value=365,
                    value=5,
                    step=1,
                )
            )
        else:
            st.text_input("Selected Window", value="All Available Days", disabled=True)

    with opt_col3:
        top_n = int(
            st.number_input(
                "Top N Recurring Errors",
                min_value=1,
                max_value=20,
                value=5,
                step=1,
            )
        )

    # Run Analysis Button
    run_clicked = st.button("🚀 Run Log Analysis", type="primary", use_container_width=True)

    if run_clicked:
        logger = setup_app_logger(str(output_dir / "tool_execution.log"))
        temp_path = None

        try:
            if uploaded_file is not None:
                source_name = uploaded_file.name
                with tempfile.NamedTemporaryFile(delete=False, suffix=".log") as tmp:
                    tmp.write(uploaded_file.getvalue())
                    temp_path = Path(tmp.name)
                target_path = str(temp_path)
            elif use_sample:
                sample_candidates = [
                    PROJECT_DIR / "data" / "app_sample.log",
                    PROJECT_DIR / "data" / "app_sample_500.log",
                ]
                sample_path = next((p for p in sample_candidates if p.exists()), None)
                if sample_path is None:
                    st.warning("No built-in sample log was found in the Day6 data folder.")
                    st.stop()
                source_name = sample_path.name
                target_path = str(sample_path)
            else:
                st.warning("Please upload a `.log` file or check the built-in sample log option.")
                st.stop()

            # Execute modular parser & analyzer pipeline
            analyzer = LogAnalyzer(top_n=top_n)
            log_stream = parse_log_iterator(target_path, stats=analyzer.stream_stats)

            if days_limit is not None:
                log_stream = filter_last_n_days(log_stream, days_limit)

            analyzer.process_stream(log_stream)

            # Generate reports
            summary_text = analyzer.build_text_summary(source_name)
            txt_out_path = analyzer.export_text_report(source_name, str(output_dir / "analysis_report.txt"))
            csv_out_path = analyzer.export_csv_report(str(output_dir / "analysis_report.csv"))

            filter_label = f"Last {days_limit} Days" if days_limit else "All Days"
            st.success(f"Analysis completed for **{source_name}** — Window: **{filter_label}**")

            # Compute KPI metrics
            total_lines = analyzer.stream_stats.get("total_lines", 0)
            parsed_lines = analyzer.stream_stats.get("parsed_lines", 0)
            malformed_lines = analyzer.stream_stats.get("malformed_lines", 0)
            info_count = analyzer.level_counts.get("INFO", 0)
            warn_count = analyzer.level_counts.get("WARNING", 0)
            error_count = (
                analyzer.level_counts.get("ERROR", 0)
                + analyzer.level_counts.get("CRITICAL", 0)
            )
            active_entries = info_count + warn_count + error_count
            error_rate = round((error_count / active_entries) * 100, 1) if active_entries else 0.0
            health_score = round(max(0.0, 100.0 - error_rate), 1)

            # 3. KPI Metrics Row
            st.subheader("3. Operational Health & Severity Overview")
            m1, m2, m3, m4, m5, m6, m7 = st.columns(7)
            m1.metric("Total Lines", total_lines)
            m2.metric("Parsed Valid", parsed_lines)
            m3.metric("Malformed Skipped", malformed_lines)
            m4.metric("INFO", info_count)
            m5.metric("WARNING", warn_count)
            m6.metric("ERROR / CRIT", error_count)
            m7.metric("Health Score", f"{health_score}%", delta=f"-{error_rate}% err", delta_color="inverse")

            st.divider()

            # 4. Tabbed Detailed Insights
            tab1, tab2, tab3, tab4 = st.tabs(
                [
                    f"🔥 Top {top_n} Recurring Errors",
                    "📈 Visual Charts & Breakdowns",
                    "📄 Full Text Summary Report",
                    "🧾 Tool Execution Audit Log",
                ]
            )

            with tab1:
                top_errors = analyzer.get_top_errors()
                if top_errors:
                    search_query = st.text_input(
                        "Filter errors by module or keyword (e.g., db.connector, JWT, Timeout):",
                        value="",
                    ).strip().lower()

                    error_rows = []
                    for idx, item in enumerate(top_errors, start=1):
                        if isinstance(item, dict):
                            module = str(item.get("module", "unknown"))
                            message = str(
                                item.get("message")
                                or item.get("error")
                                or item.get("pattern")
                                or ""
                            )
                            count = item.get("count", item.get("occurrences", 1))
                        elif isinstance(item, (tuple, list)):
                            if len(item) == 2 and isinstance(item[0], (tuple, list)):
                                (module, message), count = item
                            elif len(item) == 3:
                                module, message, count = item
                            elif len(item) == 2:
                                module, count = str(item[0]), item[1]
                                message = module
                            else:
                                module, message, count = str(item[0]), str(item), 1
                        else:
                            module, message, count = "unknown", str(item), 1

                        if (
                            not search_query
                            or search_query in str(module).lower()
                            or search_query in str(message).lower()
                        ):
                            error_rows.append(
                                {
                                    "Rank": f"#{idx}",
                                    "Occurrences": count,
                                    "Module": module,
                                    "Normalized Root-Cause Pattern": message,
                                }
                            )

                    st.dataframe(error_rows, use_container_width=True, hide_index=True)
                else:
                    st.info("No ERROR or CRITICAL entries found in the selected time window.")

            with tab2:
                chart_col1, chart_col2 = st.columns(2)

                with chart_col1:
                    st.markdown("##### Severity Level Distribution")
                    if analyzer.level_counts:
                        st.bar_chart(dict(analyzer.level_counts))

                    st.markdown("##### Event Classification Breakdown")
                    if analyzer.category_counts:
                        cat_rows = [
                            {"Operational Domain": cat, "Event Count": cnt}
                            for cat, cnt in analyzer.category_counts.most_common()
                        ]
                        st.dataframe(cat_rows, use_container_width=True, hide_index=True)

                with chart_col2:
                    st.markdown("##### Active Modules by Log Volume")
                    if analyzer.module_counts:
                        st.bar_chart(dict(analyzer.module_counts))

                        mod_rows = [
                            {"Module": mod, "Log Volume": cnt}
                            for mod, cnt in analyzer.module_counts.most_common()
                        ]
                        st.dataframe(mod_rows, use_container_width=True, hide_index=True)

            with tab3:
                st.code(summary_text, language="text")

            with tab4:
                audit_path = (output_dir / "tool_execution.log")
                if audit_path.exists():
                    audit_lines = audit_path.read_text(encoding="utf-8").splitlines()
                    st.caption("Showing latest 40 audit trail entries from `Day6/log_analyzer_project/output/tool_execution.log`:")
                    st.code("\n".join(audit_lines[-40:]), language="log")
                else:
                    st.info("Audit log file not found yet.")

            st.divider()

            # 5. Download Center
            st.subheader("4. Download Reports & Audit Trail")
            dl1, dl2, dl3 = st.columns(3)

            txt_bytes = Path(txt_out_path).read_bytes()
            csv_bytes = Path(csv_out_path).read_bytes()
            audit_bytes = (
                (output_dir / "tool_execution.log").read_bytes()
                if (output_dir / "tool_execution.log").exists()
                else b""
            )

            with dl1:
                st.download_button(
                    label="⬇️ Download TXT Report (.txt)",
                    data=txt_bytes,
                    file_name="analysis_report.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

            with dl2:
                st.download_button(
                    label="⬇️ Download CSV Report (.csv)",
                    data=csv_bytes,
                    file_name="analysis_report.csv",
                    mime="text/csv",
                    use_container_width=True,
                )

            with dl3:
                st.download_button(
                    label="⬇️ Download Audit Log (.log)",
                    data=audit_bytes,
                    file_name="tool_execution.log",
                    mime="text/plain",
                    use_container_width=True,
                )

        except Exception as exc:
            logger.exception("Streamlit execution failed: %s", exc)
            st.error(f"Error while analyzing log file: {exc}")
        finally:
            if temp_path and temp_path.exists():
                temp_path.unlink(missing_ok=True)



st.divider()

st.caption(
    "Python Learning Lab | Built with Python and Streamlit"
)


import sys
import tempfile
from pathlib import Path

import streamlit as st

# ---------------------------------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="Log Analyzer | Python Learning Playground",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------------------------------
# 2. PROJECT PATH AND IMPORTS
# ---------------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parents[1]

PROJECT_DIR = (
    ROOT_DIR / "Day6" / "log_analyzer_project"
)

sys.path.insert(0, str(PROJECT_DIR))

from src.parser import parse_log_iterator
from src.analyzer import LogAnalyzer


# ---------------------------------------------------------
# 3. CUSTOM STYLING
# ---------------------------------------------------------

st.markdown("""
<style>
    .main-title {
        font-size: 2rem;
        font-weight: 750;
        margin-bottom: 0;
    }

    .sub-title {
        color: #9CA3AF;
        margin-top: 5px;
        margin-bottom: 25px;
    }

    .section-heading {
        font-size: 1.3rem;
        font-weight: 650;
        margin-top: 20px;
        margin-bottom: 12px;
    }

    div[data-testid="stMetric"] {
        border: 1px solid rgba(128,128,128,0.2);
        padding: 15px;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# 4. HEADER
# ---------------------------------------------------------

st.markdown(
    '<div class="main-title">📊 Log File Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Day 6 | Python Training Project | '
    'Operational Log Monitoring & Error Analysis'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------------------------------------------------
# 5. INPUT FILE SELECTION
# ---------------------------------------------------------

st.subheader("📂 Select Log File")

default_log = (
    PROJECT_DIR / "data" / "app_sample_500.log"
)

uploaded_file = st.file_uploader(
    "Upload your application log file",
    type=["log", "txt"]
)

use_sample = st.checkbox(
    "Use the default 500-line sample log",
    value=uploaded_file is None
)

top_n = st.slider(
    "Number of top recurring errors",
    min_value=3,
    max_value=20,
    value=5
)

analyze_button = st.button(
    "🔍 Analyze Log File",
    type="primary",
    use_container_width=True
)


# ---------------------------------------------------------
# 6. ANALYSIS PROCESS
# ---------------------------------------------------------

if analyze_button:

    input_path = None

    try:
        if uploaded_file is not None and not use_sample:

            # Save uploaded file temporarily
            with tempfile.NamedTemporaryFile(
                mode="wb",
                suffix=".log",
                delete=False
            ) as temp_file:

                temp_file.write(uploaded_file.getvalue())
                input_path = Path(temp_file.name)

            source_name = uploaded_file.name

        elif use_sample:

            if not default_log.exists():
                st.error(
                    f"Sample log file not found: {default_log}"
                )
                st.stop()

            input_path = default_log
            source_name = default_log.name

        else:
            st.warning("Please upload a log file or select the sample.")
            st.stop()

        # Create analyzer
        analyzer = LogAnalyzer(top_n=top_n)

        # Parse and process log entries
        log_stream = parse_log_iterator(
            str(input_path),
            stats=analyzer.stream_stats
        )

        analyzer.process_stream(log_stream)

        # Build TXT report
        text_report = analyzer.build_text_summary(
            source_name
        )

        # Generate CSV report
        with tempfile.TemporaryDirectory() as temp_dir:

            csv_path = Path(temp_dir) / "analysis_report.csv"

            analyzer.export_csv_report(str(csv_path))

            csv_data = csv_path.read_bytes()

        # Store results for dashboard display
        st.session_state["log_analysis"] = {
            "analyzer": analyzer,
            "source": source_name,
            "text_report": text_report,
            "csv_data": csv_data
        }

        st.success("Log analysis completed successfully!")

    except Exception as error:

        st.error(f"Analysis failed: {error}")

    finally:

        # Remove temporary uploaded file
        if (
            input_path is not None
            and uploaded_file is not None
            and not use_sample
            and input_path.exists()
        ):
            input_path.unlink()


# ---------------------------------------------------------
# 7. DISPLAY DASHBOARD
# ---------------------------------------------------------

if "log_analysis" in st.session_state:

    result = st.session_state["log_analysis"]

    analyzer = result["analyzer"]

    st.divider()

    st.subheader("📈 Analysis Overview")

    st.caption(
        f"Analyzed file: {result['source']}"
    )

    total_lines = analyzer.stream_stats["total_lines"]
    parsed_lines = analyzer.stream_stats["parsed_lines"]
    malformed_lines = analyzer.stream_stats["malformed_lines"]

    total_errors = (
        analyzer.level_counts["ERROR"]
        + analyzer.level_counts["CRITICAL"]
    )

    total_warnings = analyzer.level_counts["WARNING"]
    total_info = analyzer.level_counts["INFO"]

    # -----------------------------------------------------
    # 8. METRIC CARDS
    # -----------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Lines", total_lines)
    col2.metric("Parsed Lines", parsed_lines)
    col3.metric("Errors", total_errors)
    col4.metric("Warnings", total_warnings)

    col5, col6, col7 = st.columns(3)

    col5.metric("INFO", total_info)
    col6.metric("CRITICAL", analyzer.level_counts["CRITICAL"])
    col7.metric("Malformed Lines", malformed_lines)

    # -----------------------------------------------------
    # 9. SEVERITY DISTRIBUTION
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-heading">'
        '🚦 Log Severity Distribution'
        '</div>',
        unsafe_allow_html=True
    )

    severity_data = {
        level: count
        for level, count in analyzer.level_counts.items()
    }

    st.bar_chart(severity_data)

    # -----------------------------------------------------
    # 10. EVENT CATEGORY ANALYSIS
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-heading">'
        '🗂️ Event Category Breakdown'
        '</div>',
        unsafe_allow_html=True
    )

    if analyzer.category_counts:

        category_data = {
            category: count
            for category, count
            in analyzer.category_counts.most_common()
        }

        st.bar_chart(category_data)

    else:
        st.info("No event categories available.")

    # -----------------------------------------------------
    # 11. ALL-TIME RECURRING ERRORS
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-heading">'
        '🔥 Most Frequent Errors - All Time'
        '</div>',
        unsafe_allow_html=True
    )

    top_errors = analyzer.get_top_errors()

    if top_errors:

        st.dataframe(
            top_errors,
            use_container_width=True,
            hide_index=True
        )

        all_time_chart = {
            f"{item['module']} - #{item['rank']}":
                item["occurrences"]
            for item in top_errors
        }

        st.bar_chart(all_time_chart)

    else:
        st.info("No recurring errors found.")

    # -----------------------------------------------------
    # 12. LAST 7 DAYS ERROR ANALYSIS
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-heading">'
        '📅 Frequent Errors - Last 7 Days'
        '</div>',
        unsafe_allow_html=True
    )

    recent_errors = analyzer.get_recent_top_errors()

    if recent_errors:

        st.dataframe(
            recent_errors,
            use_container_width=True,
            hide_index=True
        )

        recent_chart = {
            f"{item['module']} - #{item['rank']}":
                item["occurrences"]
            for item in recent_errors
        }

        st.bar_chart(recent_chart)

    else:
        st.info(
            "No ERROR or CRITICAL entries found in the last 7 days."
        )

    # -----------------------------------------------------
    # 13. MODULE ACTIVITY
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-heading">'
        '🖥️ Module Activity'
        '</div>',
        unsafe_allow_html=True
    )

    if analyzer.module_counts:

        module_data = {
            module: count
            for module, count
            in analyzer.module_counts.most_common()
        }

        st.bar_chart(module_data)

    # -----------------------------------------------------
    # 14. REPORT DOWNLOADS
    # -----------------------------------------------------

    st.divider()

    st.subheader("📥 Download Analysis Reports")

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            label="📄 Download TXT Report",
            data=result["text_report"],
            file_name="analysis_report.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col2:

        st.download_button(
            label="📊 Download CSV Report",
            data=result["csv_data"],
            file_name="analysis_report.csv",
            mime="text/csv",
            use_container_width=True
        )

    # -----------------------------------------------------
    # 15. FULL TEXT REPORT
    # -----------------------------------------------------

    with st.expander("View Complete Text Report"):

        st.code(
            result["text_report"],
            language="text"
        )

else:

    st.info(
        "Upload a log file or use the default sample, "
        "then click Analyze Log File to view your dashboard."
    )

st.divider()

st.caption(
    "Built with Python, Streamlit and Python Standard Library | Day 6"
)

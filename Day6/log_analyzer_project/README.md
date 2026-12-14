# 🐍 Core Python with GenAI – Integrated Development

A practical, hands-on Python learning repository covering core Python concepts, programming exercises, IT/networking-related examples, and an integrated Log File Analyzer & Error Monitoring Tool.

## 🚀 Live Streamlit Application

Explore the interactive Python Learning Lab and Log Analyzer directly in your browser.

<p align="center">
  <a href="https://ashutosh-python-with-genai.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/🚀_Launch_Streamlit_App-Click_Here-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Launch Streamlit App" />
  </a>
</p>

**Application URLs:**
- Short URL: https://bit.ly/ashutsi6
- Direct URL: https://ashutosh-python-with-genai.streamlit.app/

---

## 📌 Project Overview

This project is designed as a practical Python learning environment with an interactive Streamlit interface.

It combines day-wise Python learning materials with a real-world log analysis project, helping learners understand Python concepts through practical implementation.

### Main Components

1. **Python Learning Dashboard** – Explore day-wise Python learning materials, source code, explanations, and interactive exercises.
2. **Log Analyzer & Monitoring Tool** – Analyze application logs, identify errors, monitor severity levels, find recurring issues, and generate operational reports.

---

## 📚 1. Python Learning Dashboard

The Learning Dashboard provides an organized interface for exploring Python learning materials day by day.

### Features

- Day-wise learning material organization.
- Python source code viewer.
- Code walkthroughs and explanations.
- Interactive learning environment.
- Networking Playground with practical IT-related exercises.
- IP address validation.
- Port checking.
- Hostname formatting.
- Easy navigation between learning days.

### How to Access

1. Open the [Streamlit Application](https://ashutosh-python-with-genai.streamlit.app/).
2. Select **Learning Dashboard** from the sidebar.
3. Choose your desired learning day.
4. Select a Python topic to view its code and explanation.

<p align="center">
  <img width="450" alt="Python Learning Dashboard - Select Learning Dashboard from the sidebar" src="https://github.com/user-attachments/assets/a41e92a7-a73b-4257-b802-25e711b5c273" />
</p>

---

## 📊 2. Log File Analyzer & Error Monitoring Tool

A modular Python-based CLI utility with a Streamlit interface for analyzing application log files and monitoring operational events.

The tool processes log files, extracts structured information using regular expressions, classifies operational events, aggregates severity and error frequencies using `collections.Counter`, and generates text and CSV reports.

### Key Features

- **Log File Parsing:** Extracts structured information from application logs using regular expressions.
- **Iterator-Based Processing:** Uses generators and iterators to read log entries.
- **Severity Analysis:** Tracks INFO, WARNING, ERROR, and CRITICAL events.
- **Event Classification:** Categorizes operational events.
- **Error Frequency Analysis:** Identifies frequently occurring errors.
- **Message Normalization:** Groups similar error messages together.
- **Module-Level Analysis:** Tracks errors and activity across application modules.
- **Recent Error Monitoring:** Identifies recurring errors within the recent monitoring window.
- **Date-Based Filtering:** Analyze all log entries or filter logs using a selected date range.
- **Malformed Log Detection:** Tracks invalid or unrecognized log entries.
- **Report Generation:** Exports analysis results in TXT and CSV formats.
- **Operational Logging:** Maintains an execution audit trail.

### Streamlit Interface

The interactive Log Analyzer dashboard provides:

- Log file upload and sample log selection.
- Configurable Top-N recurring error analysis.
- Date-range filtering.
- Operational health and severity metrics.
- Error and warning statistics.
- Severity and category visualizations.
- Recurring error tables and charts.
- Module activity analysis.
- Downloadable TXT and CSV reports.

### How to Access

1. Open the [Streamlit Application](https://ashutosh-python-with-genai.streamlit.app/).
2. Select **Log Analyzer** from the sidebar.
3. Upload your `.log` or `.txt` file, or use the available sample log.
4. Configure the analysis options.
5. Click the analyze button to view the results and download reports.

<p align="center">
  <img width="450" alt="Log Analyzer and Error Monitoring Tool - Select Log Analyzer from the sidebar" src="https://github.com/user-attachments/assets/d32effdf-5168-4306-9b08-802856fb21ee" />
</p>

---

## 🛠️ Technologies & Python Concepts Used

| Technology / Module | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web dashboard |
| argparse | Command-line argument handling |
| re (Regular Expressions) | Log parsing and pattern matching |
| collections.Counter | Frequency aggregation |
| pathlib | File and directory management |
| datetime | Timestamp processing and date filtering |
| csv | CSV report generation |
| logging | Execution logging and audit trail |
| unittest | Automated testing |
| Generators & Iterators | Efficient log processing |

---

## 👥 Team Allocation

| Participant | Responsibility |
|---|---|
| **Participant 1 - Ashutosh Kumar Singh ** | `src/parser.py` – Generator-based file streaming, regex log extraction, message normalization, and event classification. |
| **Participant 2 -  Harivansh Chauhan ** | `src/analyzer.py`, `src/logger_config.py`, `tests/` – Counter-based frequency analysis, top recurring error ranking, TXT/CSV report generation, operational logging, and unit testing. |

---

## 📁 Project Structure

```text
Core_Python_with_GenAI_Integrated_Development/
│
├── streamlit_app.py
├── requirements.txt
│
├── Day1/
│   └── Python learning materials
│
├── Day2/
│   └── Python learning materials
│
├── Day3/
│   └── Python learning materials
│
├── Day4/
│   └── Python learning materials
│
├── Day5/
│   └── Python learning materials
│
└── Day6/
    └── log_analyzer_project/
        │
        ├── data/
        │   └── app_sample.log
        │
        ├── src/
        │   ├── __init__.py
        │   ├── parser.py
        │   ├── analyzer.py
        │   └── logger_config.py
        │
        ├── tests/
        │   ├── __init__.py
        │   └── test_log_analyzer.py
        │
        ├── output/
        │
        ├── main.py
        └── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- VS Code or any Python-supported IDE.

### 1. Clone the Repository

```bash
git clone https://github.com/ashutoshpmv/Core_Python_with_GenAI_Integrated_Development.git
```

### 2. Navigate to the Project

```bash
cd Core_Python_with_GenAI_Integrated_Development
```

### 3. Create a Virtual Environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
streamlit run streamlit_app.py
```

The application will open in your browser.

---

## 💻 Running the Log Analyzer Using CLI

Navigate to the Log Analyzer project directory:

```bash
cd Day6/log_analyzer_project
```

### Run with the Default Sample Log

```bash
python main.py
```

### Run with a Custom Log File

```bash
python main.py --input data/app_sample.log
```

### Configure Top-N Error Analysis

```bash
python main.py --input data/app_sample.log --top-n 5
```

### Filter Logs by the Last N Days

```bash
python main.py --input data/app_sample.log --days 7
```

The date filter uses the latest timestamp available in the log file as its reference point.

---

## 🧪 Running Unit Tests

Navigate to the Log Analyzer project directory and execute:

```bash
python -m unittest discover -s tests -v
```

This runs the automated unit test suite.

---

## 📄 Generated Reports

The Log Analyzer generates operational reports in the `output/` directory.

| Report | Description |
|---|---|
| TXT Report | Human-readable operational summary |
| CSV Report | Structured analysis data for further processing |
| Execution Log | Records tool execution and audit information |

---

## 🎯 Learning Objectives

Through this project, the key learning objectives include:

- Understanding core Python programming concepts.
- Applying Python to practical IT and networking scenarios.
- Working with files, directories, and structured data.
- Using generators and iterators for log processing.
- Implementing regular expressions for text extraction.
- Applying `collections.Counter` for frequency analysis.
- Working with Python's Standard Library.
- Building command-line applications using `argparse`.
- Creating interactive applications using Streamlit.
- Generating reports and writing automated unit tests.
- Organizing Python applications using modular architecture.

---

## 👨‍💻 Author

**Ashutosh Kumar Singh**

- GitHub: https://github.com/ashutoshpmv
- LinkedIn: https://www.linkedin.com/in/ashutoshpmv/
- Portfolio: https://ashutoshpmv.me

---

<p align="center">
  <b>Built with Python, practical learning, and a focus on real-world IT applications.</b>
</p>

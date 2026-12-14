# 🐍 Core Python with GenAI – Integrated Development

A practical Python learning repository featuring day-wise learning materials, IT/networking exercises, and a **Log File Analyzer & Error Monitoring Tool**.

## 🚀 Live Streamlit Application

<p align="center">
  <a href="https://ashutosh-python-with-genai.streamlit.app/" target="_blank">
    <img src="https://img.shields.io/badge/🚀_Launch_Streamlit_App-Click_Here-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Launch Streamlit App" />
  </a>
</p>

**Links:** [Direct URL](https://ashutosh-python-with-genai.streamlit.app/) | [Short URL](https://bit.ly/ashutsi6)

---

## 📌 Project Modules

### 1. 📚 Python Learning Dashboard

- Day-wise Python materials and code explanations.
- Interactive source code viewer.
- Networking Playground: IP validation, port checking, and hostname formatting.

**Access:** Select **Learning Dashboard** from the sidebar.

<p align="center">
  <a href="https://github.com/user-attachments/assets/a41e92a7-a73b-4257-b802-25e711b5c273">
    <img width="550" alt="Python Learning Dashboard" src="https://github.com/user-attachments/assets/a41e92a7-a73b-4257-b802-25e711b5c273" />
  </a>
</p>

### 2. 📊 Log File Analyzer & Error Monitoring Tool

A modular Python CLI and Streamlit application for application log analysis.

**Features:**
- Generator-based log streaming and regex parsing.
- INFO, WARNING, ERROR, and CRITICAL analysis.
- Recurring error detection and message classification.
- Date filtering and module-wise analysis.
- Interactive charts and operational metrics.
- TXT/CSV reports and execution logging.

**Access:** Select **Log Analyzer** from the sidebar and upload a `.log` or `.txt` file, or use the sample log.

<p align="center">
  <a href="https://github.com/user-attachments/assets/d32effdf-5168-4306-9b08-802856fb21ee">
    <img width="550" alt="Log Analyzer Dashboard" src="https://github.com/user-attachments/assets/d32effdf-5168-4306-9b08-802856fb21ee" />
  </a>
</p>

---

## 🛠️ Technologies

**Python · Streamlit · argparse · Regex · Counter · pathlib · datetime · CSV · logging · unittest · Generators & Iterators**

---

## 👥 Team Allocation

| Participant | Contribution |
|---|---|
| **Ashutosh Kumar Singh** | `parser.py`,`analyzer.py` – Log streaming, regex parsing, data normalization, event classification, error detection & severity analysis. |
| **Harivansh Chauhan** | `logger_config.py`, `tests/` – Logging configuration, log management, report generation, unit testing, output validation & error handling. |

---

## 📁 Project Structure

```text
Core_Python_with_GenAI_Integrated_Development/
│
├── streamlit_app.py
├── requirements.txt
├── Day1/
├── Day2/
├── Day3/
├── Day4/
├── Day5/
│
└── Day6/
    └── log_analyzer_project/
        ├── data/
        ├── src/
        │   ├── parser.py
        │   ├── analyzer.py
        │   └── logger_config.py
        ├── tests/
        ├── output/
        ├── main.py
        └── README.md
```

---

## ⚙️ Installation & Setup

**Requirements:** Python 3.10+ and Git.

```bash
git clone https://github.com/ashutoshpmv/Core_Python_with_GenAI_Integrated_Development.git
cd Core_Python_with_GenAI_Integrated_Development

python -m venv venv
```

Activate the environment:

**Windows:** `venv\Scripts\activate`

**Linux/macOS:** `source venv/bin/activate`

Install and launch:

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

---

## 💻 Log Analyzer – CLI Commands

Run from `Day6/log_analyzer_project/`:

```bash
# Default sample log
python main.py

# Custom log file
python main.py --input data/app_sample.log

# Top 5 recurring errors
python main.py --input data/app_sample.log --top-n 5

# Filter last 7 days
python main.py --input data/app_sample.log --days 7

# Run unit tests
python -m unittest discover -s tests -v
```

**Generated reports:** TXT summary, CSV analysis, and execution log are stored in the `output/` directory.

---

## 👨‍💻 Author

**Ashutosh Kumar Singh**

[GitHub](https://github.com/ashutoshpmv) · [LinkedIn](https://www.linkedin.com/in/ashutoshpmv/) · [Portfolio](https://ashutoshpmv.me)

---

<p align="center">
  <b>Built with Python | Practical Learning | Real-World IT Applications</b>
</p>

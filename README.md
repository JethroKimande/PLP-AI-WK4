# PLP Week 4: AI in Software Engineering – Building Intelligent Software Solutions

This repository contains all deliverables for the Week 4 assignment, including code, notebook, Selenium tests, and a report you can export to PDF.

## Quick Start

### 1) Set up environment

```bash
python -m venv .venv
. .venv/Scripts/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2) Task 1 – Code Completion comparison

Run benchmarking for sorting a list of dictionaries by key and compare implementations.

```bash
python src/task1_sort_dicts.py --key score --num 100000 --missing_strategy skip
``)

Outputs:
- Console timings
- Optional artifacts in `outputs/` (benchmark JSON, sample data)

### 3) Task 2 – Automated testing (Selenium)

Ensure Chrome is installed and a matching ChromeDriver is automatically managed by Selenium 4.

Run tests (valid + invalid credentials against a public demo page):

```bash
python -m pytest -q tests/selenium_login_test.py
```

Artifacts:
- Screenshots in `outputs/screenshots/`
- Console pass/fail summary

### 4) Task 3 – Predictive analytics notebook

Launch Jupyter and open the notebook:

```bash
jupyter notebook notebooks/Task3_Predictive_Resource_Allocation.ipynb
```

Run all cells. Metrics will be printed and saved to `outputs/task3_metrics.json`.

### 5) Report and Submission

- Main report: `report/Week4_Report.md` → Export to PDF (e.g., using VS Code Markdown PDF or your editor) and post as required.
- Bonus proposal: `bonus/Innovation_Proposal.md`

## Structure

```
├─ src/
│  └─ task1_sort_dicts.py
├─ tests/
│  └─ selenium_login_test.py
├─ notebooks/
│  └─ Task3_Predictive_Resource_Allocation.ipynb
├─ report/
│  └─ Week4_Report.md
├─ bonus/
│  └─ Innovation_Proposal.md
├─ outputs/
│  └─ (metrics, screenshots, artifacts)
├─ requirements.txt
└─ README.md
```

## Notes

- Selenium tests target the demo site `https://the-internet.herokuapp.com/login` with known test credentials.
- The notebook uses the Breast Cancer dataset and maps probabilities to priority buckets (high/medium/low) to illustrate resource allocation triage.

# PLP-AI-WK4
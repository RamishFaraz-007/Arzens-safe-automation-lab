# Safe Automation Lab — AI Safety Policy & CSV Schema Validator

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Focus-AI%20Safety%20%26%20Automation-1E293B?style=flat-square" alt="AI Safety" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="MIT License" />
</p>

An AI and automation safety toolkit developed during **THE ARZENS AI, Automation & Security Engineering Internship Program** (Assignment 1). It combines a formal **Safe Use Policy** with a **Python CSV schema validator**, structured logging, and a reusable JSON automation job template.

---

## Key Features

- **Formal Safe Use Policy** — Documents safe-use guidelines and guardrails for AI and automation workflows (`Safe_Use_Policy.pdf`).
- **CSV Schema Validation** — Validates input CSV rows against expected schema rules using Python's standard library (`validator.py`).
- **Error Handling & Logging** — Rejects malformed rows and records structured validation errors to a log file (`validation_errors.log`).
- **Data Hygiene** — Avoids exposing sensitive values during validation error reporting.
- **Reusable Job Configuration** — Includes a structured JSON template for defining automation jobs (`job_template.json`).

---

## Project Structure

```text
Arzens-safe-automation-lab/
├── Safe_Use_Policy.pdf      # Formal AI & Automation Safe Use Policy
├── validator.py             # Python CSV schema validation script
├── sample_data.csv          # Sample CSV input dataset
├── job_template.json        # Structured JSON automation job template
├── validation_errors.log    # Sample validation error log output
├── LICENSE
└── README.md
```

---

## Getting Started

```bash
git clone https://github.com/RamishFaraz-007/Arzens-safe-automation-lab.git
cd Arzens-safe-automation-lab
python validator.py
```

### Technologies Used
- Python 3 (`csv`, `logging`, `json`)

---

## Author

**Ramish Faraz**  
BS Computer Engineering — Air University, Islamabad

# Expense Tracker (CLI)

A command-line based expense tracker built using Python to manage daily expenses efficiently.
This project focuses on clean architecture, modular design, and practical data analysis.

---

##  Features

* Add, view, and delete expenses
* Category-wise expense tracking
* Monthly spending analysis using pandas
* Budget limit warning system
* Input validation using pydantic
* Clean and interactive CLI using rich

---

##  Tech Stack

* Python
* rich → CLI interface
* pandas → data analysis
* pydantic → data validation

---

##  Project Structure

```
expense_tracker/
│
├── coref/        # Data models
├── servicesf/    # Business logic
├── storagef/     # File/database handling
├── interfacef/   # CLI interface
├── utilsf/       # Helpers and constants
├── testsf/       # Test files
├── data/         # JSON storage
│
├── app.py        # Entry point
├── config.py
└── requirements.txt
```

---

## ▶ How to Run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the application:

```bash
python app.py
```

---

##  Key Functionalities

* Tracks expenses with categories
* Generates summaries and reports
* Provides insights into spending patterns
* Ensures valid data using structured validation

---

##  Future Improvements

* GUI version
* Database integration (SQLite)
* Export reports (CSV/PDF)
* User authentication

---

##  Note

This project was built as a structured learning project with focus on clean code and modular design rather than over-engineering.

---

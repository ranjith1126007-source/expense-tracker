# Expense Tracker

A simple portfolio-ready expense tracking web application built with Python, Flask, and SQLite.

## Features
- Add income and expense transactions
- Store records in SQLite
- View transaction history
- Calculate total income, expenses, and balance
- Delete transactions
- Basic input validation, exception handling, and logging
- Health endpoint at `/health`

## Project structure
```text
expense-tracker/
├── app.py
├── database.py
├── requirements.txt
├── render.yaml
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment:
   - Windows: `python -m venv venv`
   - Windows: `venv\\Scripts\\activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Start: `python app.py`
5. Open `http://127.0.0.1:5000`

## Database schema
`transactions`
| Column | Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| title | TEXT | Transaction description |
| kind | TEXT | Income or Expense |
| amount | REAL | Positive amount |
| category | TEXT | Category name |
| tx_date | TEXT | Transaction date |

## Architecture
Browser → Flask routes (`app.py`) → SQLite operations (`database.py`) → `expenses.db`

## Deployment
This repository includes `render.yaml` for Render deployment. Connect the repository to Render and deploy as a Python web service. For persistent data on deployment, configure a persistent disk and set the database path to that disk; otherwise the SQLite file may not persist across service redeployments.

## Demo video
Record a short screen capture showing: add income, add expense, dashboard totals, transaction history, and delete transaction.

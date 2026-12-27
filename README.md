
# SubSentry – Smart Subscription Leak Detector

## Project Overview

SubSentry is a Python Flask web application designed to
help users track recurring subscriptions and understand
their monthly and annual subscription expenses.

It calculates recurring costs, displays subscription
details and identifies high-cost subscriptions.

## Objectives

- Track recurring subscriptions.
- Calculate monthly subscription expenses.
- Estimate annual subscription expenses.
- Identify expensive subscriptions.
- Validate user inputs.

## Technologies Used

- Python 3.14
- Flask 3.1.3
- HTML5
- CSS3
- Jinja2
- Werkzeug

## Features

1. Add subscription details.
2. Select monthly or yearly billing.
3. Calculate monthly expenses.
4. Calculate estimated annual expenses.
5. Display all subscriptions.
6. Identify subscriptions costing more than
   ₹500 per month.
7. Validate empty and incorrect inputs.
8. Display friendly error messages.

## Project Structure

SubSentry/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   └── result.html
│
└── static/
    └── css/
        └── style.css

## Installation and Execution

### 1. Clone or download the project

### 2. Create a virtual environment

python -m venv .venv

### 3. Activate the environment

Windows PowerShell:

.venv\Scripts\activate

### 4. Install dependencies

python -m pip install -r requirements.txt

### 5. Run the application

python app.py

### 6. Open in browser

http://127.0.0.1:5000/

## Application Routes

| Route | Method | Description |
|-------|--------|-------------|
| / | GET | Homepage |
| /add | POST | Add subscription |
| /summary | GET | Expense summary |

## Testing

The following tests were performed:

- Application startup.
- Homepage loading.
- Subscription submission.
- Monthly expense calculation.
- Annual expense calculation.
- Empty input validation.
- Zero and negative amount validation.
- Expense summary display.

## Calculation Method

Monthly subscription:
Monthly Cost = Subscription Amount

Yearly subscription:
Monthly Cost = Subscription Amount / 12

Annual Expenses = Monthly Expenses × 12

## Limitations

- Subscription information is stored temporarily
  in memory.
- Data is cleared when the application restarts.
- Database integration is not included.

## Conclusion

SubSentry demonstrates the practical implementation
of Python Flask concepts, including routing, GET and
POST methods, HTML forms, input validation and
dynamic result generation.

The application provides a simple approach to
understanding and monitoring recurring expenses.

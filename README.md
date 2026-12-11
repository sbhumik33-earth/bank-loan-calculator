# 🏦 Bank Loan Calculator Using Python

## 📌 Project Introduction

The Bank Loan Calculator is a Python-based project designed to calculate
the monthly EMI (Equated Monthly Instalment) of a bank loan.

This project helps users calculate their monthly loan payments, total
payable amount, total interest, and check their loan eligibility based
on their monthly income.

## 🎯 Project Objectives

-   Calculate monthly loan EMI.
-   Calculate total payable loan amount.
-   Calculate total interest.
-   Check loan eligibility.
-   Validate user inputs.
-   Handle invalid inputs using exception handling.

## Project mentor

-   Mentored by : Mr.Satyaprakash Sethy
-   Github : @SATYAPRAKASHSETHY https://github.com/SATYAPRAKASHSETHY
-   Role : Python Mentor/ Technical guide
## 🛠️ Technologies Used

-   Python 3
-   Python IDLE / VS Code
-   Basic Python Programming

## ⚙️ Features

1.  User-friendly input system.
2.  EMI calculation.
3.  Total interest calculation.
4.  Loan eligibility checking.
5.  Input validation.
6.  Error handling using `try-except`.

## 📥 User Inputs

The program asks the user to enter:

-   Loan Amount (Principal)
-   Annual Interest Rate
-   Loan Tenure (Months)
-   Monthly Income

## 🧮 EMI Formula

**EMI = \[P × R × (1 + R)\^N\] / \[(1 + R)\^N - 1\]**

Where:

-   **P** = Principal Loan Amount
-   **R** = Monthly Interest Rate
-   **N** = Loan Tenure in Months

## 📊 Loan Eligibility

The project considers 40% of monthly income as the maximum allowed EMI.

**Maximum EMI = Monthly Income × 40%**

If the calculated EMI is within this limit, the loan is marked as
eligible. Otherwise, the loan is marked as not eligible.

## ▶️ How to Run the Project

1.  Install Python 3 on your computer.
2.  Download or clone this repository.
3.  Open the project folder in VS Code or Python IDLE.
4.  Open the Python file.
5.  Run the program.
6.  Enter the required loan details.
7.  View your loan calculation results.

## 💻 Sample Output

``` text
===== BANK LOAN CALCULATOR =====

Enter loan amount: 500000
Enter annual interest rate: 10
Enter loan tenure in months: 60
Enter monthly income: 50000

===== LOAN DETAILS =====

EMI: Rs. 10623.52
Total Payable: Rs. 637411.20
Total Interest: Rs. 137411.20

Eligible: Yes
```

## 📚 Python Concepts Used

-   Functions
-   Variables
-   Conditional Statements
-   Arithmetic Operators
-   User Input
-   Return Statements
-   Exception Handling
-   Input Validation

## 🚀 Future Improvements

-   Add a graphical user interface (GUI).
-   Add a loan comparison feature.
-   Generate loan reports.
-   Store loan calculation history.
-   Add different loan types.

## 🎓 Project Information

-   **Project Title:** Bank Loan Calculator
-   **Programming Language:** Python
-   **Project Type:** College Academic Project
-   **Domain:** Banking and Finance

## 👨‍💻 Author

Created as a college project using Python.

## 📄 License

This project is created for educational purposes.

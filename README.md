# Campus Wallet Tracker

### What the Program Does
This is a lightweight, zero-dependency Python command-line tool designed for college students to log and monitor their daily expenses (like UPI payments, food, and mobile recharges) completely offline. It automatically tracks total spending, identifies the category with the highest expenditures, and checks user spending against a customizable monthly budget to flag instant warnings if they overspend.
### How to Run It
1. Ensure you have Python 3 installed on your system.
2. Open your terminal or command prompt.
3. Navigate to the folder containing the file and run :- python expense_tracker.py
### Future Improvements
If given more time, I would implement persistent data storage using Python's built-in `csv` or `json` modules. Currently, expenses are stored in system memory and clear out when the program exits; saving them to a local file would allow students to permanently keep their transaction history across multiple sessions.
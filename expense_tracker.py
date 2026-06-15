from datetime import datetime

# Initialize the data structures with sample expenses
# Format: {"date": "YYYY-MM-DD", "amount": float, "category": string}
expenses = [
    {"date": "2026-06-10", "amount": 150.0, "category": "Food"},
    {"date": "2026-06-12", "amount": 350.0, "category": "Travel"},
    {"date": "2026-06-13", "amount": 199.0, "category": "Recharge"},
]

# Set a monthly budget (Bonus Feature)
monthly_budget = 2000.0


def calculate_total():
    """Helper function to calculate total expenses."""
    return sum(exp["amount"] for exp in expenses)


def add_expense():
    """Prompts user and adds a new expense."""
    print("\n--- Add New Expense ---")

    # Get amount
    while True:
        try:
            amount = float(input("Enter amount (₹): "))
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    # Get category
    categories = {1: "Food", 2: "Travel", 3: "Recharge", 4: "Other"}
    print("Select Category:")
    for key, val in categories.items():
        print(f"  {key}. {val}")

    while True:
        try:
            cat_choice = int(input("Enter choice (1-4): "))
            if cat_choice in categories:
                category = categories[cat_choice]
                break
            print("Invalid choice. Please select between 1 and 4.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    # Get date (Defaults to today)
    date_str = input(
        "Enter date (YYYY-MM-DD) or press Enter for today: "
    ).strip()
    if not date_str:
        date_str = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            # Validate format
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            print("Invalid format. Defaulting to today's date.")
            date_str = datetime.today().strftime("%Y-%m-%d")

    # Save expense
    expenses.append({"date": date_str, "amount": amount, "category": category})
    print(f"✅ Successfully added: ₹{amount} for {category} on {date_str}")

    # Check budget warning
    total = calculate_total()
    if total > monthly_budget:
        print(
            f"⚠️  WARNING: You have exceeded your budget of ₹{monthly_budget}! Total spent: ₹{total:.2f}"
        )


def view_expenses():
    """Displays all recorded expenses in a clean table format."""
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'Date':<12} | {'Category':<10} | {'Amount':<10}")
    print("-" * 38)
    for exp in expenses:
        print(f"{exp['date']:<12} | {exp['category']:<10} | ₹{exp['amount']:<10.2f}")
    print("-" * 38)


def view_insights():
    """Displays total spending and the highest spending category."""
    print("\n--- Spending Insights ---")
    if not expenses:
        print("No expenses to analyze.")
        return

    # Total Spending
    total = calculate_total()
    print(f"💰 Total Amount Spent: ₹{total:.2f}")
    print(f"📅 Monthly Budget: ₹{monthly_budget:.2f}")
    print(f"📉 Remaining Budget: ₹{max(0.0, monthly_budget - total):.2f}")

    # Category Breakdown
    cat_totals = {}
    for exp in expenses:
        cat = exp["category"]
        cat_totals[cat] = cat_totals.get(cat, 0) + exp["amount"]

    # Highest Spending Category
    highest_cat = max(cat_totals, key=cat_totals.get)
    print(
        f"🔥 Highest Spending Category: '{highest_cat}' (₹{cat_totals[highest_cat]:.2f})"
    )


def main():
    """Main program loop."""
    while True:
        print("\n=============================")
        print("    CAMPUS WALLET TRACKER    ")
        print("=============================")
        print("1. Add an Expense")
        print("2. View All Expenses")
        print("3. View Insights & Budget")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_insights()
        elif choice == "4":
            print("\nGoodbye! Keep tracking your spending. 👋")
            break
        else:
            print("Invalid choice. Please pick an option from 1 to 4.")


if __name__ == "__main__":
    main()
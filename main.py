import math

def get_monthly_budget():
    while True:
        try:
            budget = float(input("Enter your monthly budget: "))
            if budget <= 0 or not math.isfinite(budget): raise ValueError("Budget must be a normal number greater than 0.")
        except ValueError as err: print(f"Invalid budget input ({err}). Please enter a positive number.")
        else:
            print(f"Monthly budget accepted: {round(budget, 2)}")
            return budget

def ask_yes_no(prompt):
    while True:
        ans = input(prompt).strip().lower()
        if ans in ("y", "n"): return ans
        print("Invalid choice. Please enter 'y' for yes or 'n' for no.")

def add_expense(amounts, categories, descriptions):
    while True:
        try:
            amount = float(input("Enter expense amount: "))
            if amount <= 0 or not math.isfinite(amount): raise ValueError("Amount must be a normal number greater than 0.")
        except ValueError as err: print(f"Invalid amount input ({err}). Please enter a positive number.")
        else:
            amounts.append(amount)
            categories.append(input("Enter expense category: ").strip().title() or "General")
            descriptions.append(input("Enter short description: ").strip() or "No description")
            print("Expense added successfully.")
            return

def get_category_totals(amounts, categories):
    names, totals = [], []
    for i in range(len(amounts)):
        if categories[i] in names: totals[names.index(categories[i])] += amounts[i]
        else:
            names.append(categories[i])
            totals.append(amounts[i])
    return names, totals

def calculate_summary(budget, amounts, categories, descriptions):
    total = sum(amounts, 0.0)
    try:
        avg = total / len(amounts)
    except ZeroDivisionError:
        print("\nNo expenses recorded. Average expense set to 0.0 (cannot divide by zero).")
        avg, highest = 0.0, "None"
    else:
        hi = amounts.index(max(amounts))
        highest = f"{round(amounts[hi], 2)} - {descriptions[hi]} - {categories[hi]}"
    finally: print("Summary calculation completed.")
    return {"total": total, "remaining": round(budget - total, 2) + 0.0, "average": avg, "highest": highest, "categories": get_category_totals(amounts, categories)}

def display_report(budget, amounts, categories, descriptions, summary):
    print("\nAll Expenses:")
    for i in range(len(amounts)): print(i + 1, "-", descriptions[i], "|", categories[i], "|", round(amounts[i], 2))
    if not amounts: print("No expenses were recorded.")
    print("\nCategory-wise Expenses:")
    names, totals = summary["categories"]
    for i in range(len(names)): print(names[i], ":", round(totals[i], 2))
    if not names: print("No categories to display.")
    total = summary["total"]
    print(f"\nFinal Expense Summary:\nMonthly Budget: {round(budget, 2)}\nNumber of Expenses: {len(amounts)}\nTotal Expenditure: {round(total, 2)}\nRemaining Budget: {round(summary['remaining'], 2)}\nAverage Expense: {round(summary['average'], 2)}\nHighest Expense: {summary['highest']}")
    if round(total, 2) > round(budget, 2): print(f"\nWarning: You have exceeded your budget by {round(total - budget, 2)}")
    elif round(total, 2) == round(budget, 2): print("\nNote: You used your full budget.")
    else: print("\nGood job! You are within your budget.")

def main():
    try:
        print("Personal Expense Calculator")
        budget, amounts, categories, descriptions = get_monthly_budget(), [], [], []
        while ask_yes_no("Add another expense? (y/n): " if amounts else "Do you want to add an expense? (y/n): ") == "y":
            add_expense(amounts, categories, descriptions)
        display_report(budget, amounts, categories, descriptions, calculate_summary(budget, amounts, categories, descriptions))
    except KeyboardInterrupt: print("\n\nProgram interrupted by user (Ctrl+C). Exiting safely...")
    else: print("\nSession completed successfully.")
    finally: print("Thank you for using Personal Expense Calculator. Goodbye!")

if __name__ == "__main__": main()

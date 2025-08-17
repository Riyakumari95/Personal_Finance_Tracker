
# finance_tracker.py
from __future__ import annotations
import json, os
from dataclasses import dataclass, asdict
from typing import List

DATA_FILE = "transactions.json"

@dataclass
class Transaction:
    date: str      # YYYY-MM-DD
    type: str      # "income" or "expense"
    category: str
    amount: float
    note: str = ""

def load_data() -> List[Transaction]:
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        raw = json.load(f)
    return [Transaction(**t) for t in raw]

def save_data(trans: List[Transaction]):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([asdict(t) for t in trans], f, indent=2)

def add_transaction(trans: List[Transaction]):
    date = input("Date (YYYY-MM-DD): ").strip()
    type_ = input("Type (income/expense): ").strip().lower()
    category = input("Category: ").strip()
    amount = float(input("Amount: ").strip())
    note = input("Note (optional): ").strip()
    trans.append(Transaction(date, type_, category, amount, note))
    print("✔ Added.")

def list_transactions(trans: List[Transaction]):
    if not trans:
        print("No transactions yet.")
        return
    print(f"{'#':<3} {'Date':<10} {'Type':<7} {'Category':<12} {'Amount':>10}  Note")
    for i, t in enumerate(trans, 1):
        print(f"{i:<3} {t.date:<10} {t.type:<7} {t.category:<12} {t.amount:>10.2f}  {t.note}")

def sort_transactions(trans: List[Transaction]):
    print("Sort by: 1) date  2) amount  3) type  4) category")
    ch = input("> ").strip()
    key = {
        "1": lambda t: t.date,
        "2": lambda t: t.amount,
        "3": lambda t: t.type,
        "4": lambda t: t.category.lower()
    }.get(ch, lambda t: t.date)
    trans.sort(key=key)
    print("✔ Sorted.")

def search_filter(trans: List[Transaction]):
    print("Filter options:")
    print("1) expenses over X")
    print("2) by category")
    print("3) by date range (YYYY-MM-DD to YYYY-MM-DD)")
    ch = input("> ").strip()
    results = []
    if ch == "1":
        x = float(input("Show expenses > amount: ").strip())
        results = [t for t in trans if t.type == "expense" and t.amount > x]
    elif ch == "2":
        c = input("Category equals: ").strip().lower()
        results = [t for t in trans if t.category.lower() == c]
    elif ch == "3":
        start = input("Start date: ").strip()
        end = input("End date: ").strip()
        results = [t for t in trans if start <= t.date <= end]
    else:
        print("❌ Invalid.")
        return
    list_transactions(results)

def summary(trans: List[Transaction]):
    income = sum(t.amount for t in trans if t.type == "income")
    expense = sum(t.amount for t in trans if t.type == "expense")
    print(f"Income:  {income:.2f}")
    print(f"Expense: {expense:.2f}")
    print(f"Savings: {income - expense:.2f}")

def ascii_monthly_spend_chart(trans: List[Transaction]):
    monthly = {}
    for t in trans:
        if t.type != "expense":
            continue
        y_m = t.date[:7]
        monthly[y_m] = monthly.get(y_m, 0.0) + t.amount
    if not monthly:
        print("No expenses to chart.")
        return
    max_amt = max(monthly.values())
    scale = max_amt / 50 if max_amt > 50 else 1
    print("\nMonthly Expense Chart")
    for month in sorted(monthly.keys()):
        amt = monthly[month]
        bars = int(amt / scale)
        print(f"{month} | " + "#" * bars + f"  {amt:.2f}")
    print()

def main():
    trans = load_data()
    while True:
        print("\n=== Personal Finance Tracker ===")
        print("1) Add transaction")
        print("2) List transactions")
        print("3) Sort")
        print("4) Search/Filter")
        print("5) Summary")
        print("6) ASCII bar chart (monthly spend)")
        print("7) Save")
        print("8) Load")
        print("9) Exit")
        ch = input("> ").strip()
        if ch == "1": add_transaction(trans)
        elif ch == "2": list_transactions(trans)
        elif ch == "3": sort_transactions(trans)
        elif ch == "4": search_filter(trans)
        elif ch == "5": summary(trans)
        elif ch == "6": ascii_monthly_spend_chart(trans)
        elif ch == "7": save_data(trans); print("✔ Saved.")
        elif ch == "8": trans = load_data(); print("✔ Loaded.")
        elif ch == "9": break
        else: print("❌ Invalid choice.")

if __name__ == "__main__":
    main()

"""
Budget & Expense Management module for LifeSync.
Calculates income, expenses, remaining balances, and category breakdowns.
Supports exporting expense reports into CSV format.
"""

from models.entities import TransactionItem
from modules.storage import StorageManager
from modules.helpers import (
    print_banner,
    print_subbanner,
    get_string_input,
    get_int_input,
    get_float_input,
    get_date_input,
    get_choice,
    pause_prompt,
)


class BudgetManager:
    """Handles personal financial tracking: income, expenses, budgets, and balance calculations."""

    TRANSACTIONS_FILE = "transactions.json"

    def __init__(self):
        self.transactions = []
        self.load()

    def load(self):
        data = StorageManager.load_json(self.TRANSACTIONS_FILE, default_data=[])
        self.transactions = [TransactionItem.from_dict(d) for d in data]

    def save(self):
        StorageManager.save_json(self.TRANSACTIONS_FILE, [t.to_dict() for t in self.transactions])

    def _next_id(self) -> int:
        return max([t.item_id for t in self.transactions], default=0) + 1

    def calculate_balance(self) -> tuple:
        """
        Uses tuple and dictionary aggregation.
        Returns: (total_income, total_expense, net_balance)
        """
        total_income = sum(t.amount for t in self.transactions if t.t_type.lower() == "income")
        total_expense = sum(t.amount for t in self.transactions if t.t_type.lower() == "expense")
        net_balance = total_income - total_expense
        return (total_income, total_expense, net_balance)

    def add_transaction(self, default_type: str = None):
        print_subbanner("Record Financial Transaction")
        t_type = default_type or get_choice("Select Transaction Type:", ["Income", "Expense"])

        if t_type == "Income":
            category = get_string_input("Income Source / Category (e.g., Allowance, Salary, Freelance)", default="Allowance")
        else:
            category = get_choice("Expense Category:", TransactionItem.CATEGORIES)

        amount = get_float_input("Enter Amount (₹ / $)", min_val=0.01)
        date = get_date_input("Date", default_today=True)
        note = get_string_input("Note / Description", required=False, default="None")

        item = TransactionItem(
            item_id=self._next_id(),
            t_type=t_type,
            category=category,
            amount=amount,
            date=date,
            note=note,
        )
        self.transactions.append(item)
        self.save()
        StorageManager.log_activity(f"Recorded {t_type}: ₹{amount:.2f} under '{category}'")
        print(f"\n[+] {t_type} entry of ₹{amount:.2f} recorded successfully!")

    def view_summary(self):
        print_subbanner("Financial Overview & Balance")
        total_income, total_expense, net_balance = self.calculate_balance()

        print(f"Total Income Recorded   : ₹{total_income:>10.2f}")
        print(f"Total Expenses Recorded : ₹{total_expense:>10.2f}")
        print("-" * 38)
        balance_sign = "+" if net_balance >= 0 else "-"
        print(f"Current Net Balance     : ₹{net_balance:>10.2f} ({'SURPLUS' if net_balance >= 0 else 'DEFICIT'})")

        # Category-wise expenses
        expense_by_cat = {}
        for t in self.transactions:
            if t.t_type.lower() == "expense":
                expense_by_cat[t.category] = expense_by_cat.get(t.category, 0.0) + t.amount

        if expense_by_cat:
            print("\nExpense Breakdown By Category:")
            for cat, amt in sorted(expense_by_cat.items(), key=lambda x: x[1], reverse=True):
                pct = (amt / total_expense * 100) if total_expense > 0 else 0
                print(f"  - {cat:<18}: ₹{amt:>8.2f} ({pct:5.1f}%)")

    def view_transactions(self, filter_type: str = None):
        print_subbanner("Transaction History" if not filter_type else f"{filter_type} History")
        if not self.transactions:
            print("No transaction records found.")
            return

        filtered = [t for t in self.transactions if filter_type is None or t.t_type.lower() == filter_type.lower()]
        filtered.sort(key=lambda x: x.date, reverse=True)

        if not filtered:
            print(f"No records found for type: {filter_type}.")
            return

        print(f"{'ID':<4} | {'Date':<12} | {'Type':<8} | {'Category':<16} | {'Amount (₹)':<12} | {'Note'}")
        print("-" * 80)
        for t in filtered:
            amt_str = f"{t.amount:.2f}"
            print(f"{t.item_id:<4} | {t.date:<12} | {t.t_type:<8} | {t.category[:15]:<16} | {amt_str:<12} | {t.note}")

    def delete_transaction(self):
        self.view_transactions()
        if not self.transactions:
            return

        tid = get_int_input("\nEnter Transaction ID to delete")
        initial_len = len(self.transactions)
        self.transactions = [t for t in self.transactions if t.item_id != tid]
        if len(self.transactions) < initial_len:
            self.save()
            StorageManager.log_activity(f"Deleted transaction ID {tid}")
            print("\n[+] Transaction record deleted successfully!")
        else:
            print(f"[!] Transaction ID {tid} not found.")

    def export_csv_report(self):
        """Exports all financial records to a CSV file."""
        if not self.transactions:
            print("[!] No transaction data to export.")
            return

        filename = "expenses_report.csv"
        headers = ["id", "date", "type", "category", "amount", "note"]
        rows = [t.to_dict() for t in self.transactions]
        try:
            filepath = StorageManager.export_csv(filename, headers, rows)
            print(f"\n[+] Successfully exported CSV report to:\n    {filepath}")
        except Exception as e:
            print(f"[!] Failed to export CSV: {e}")

    def run_menu(self):
        while True:
            print_banner("Budget & Expense Management")
            print("1. View Financial Summary & Balance")
            print("2. Add Expense")
            print("3. Add Income")
            print("4. View All Transactions")
            print("5. View Expenses Only")
            print("6. Delete a Transaction")
            print("7. Export Expense Report to CSV")
            print("0. Back to Main Menu")

            choice = get_string_input("Select an option", required=True)
            if choice == "1":
                self.view_summary()
                pause_prompt()
            elif choice == "2":
                self.add_transaction(default_type="Expense")
                pause_prompt()
            elif choice == "3":
                self.add_transaction(default_type="Income")
                pause_prompt()
            elif choice == "4":
                self.view_transactions()
                pause_prompt()
            elif choice == "5":
                self.view_transactions(filter_type="Expense")
                pause_prompt()
            elif choice == "6":
                self.delete_transaction()
                pause_prompt()
            elif choice == "7":
                self.export_csv_report()
                pause_prompt()
            elif choice == "0":
                break
            else:
                print("[!] Invalid option. Please try again.")

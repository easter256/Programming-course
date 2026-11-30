import csv
import os
from datetime import datetime

FILENAME = "Rolex.csv"
HEADERS = ["date", "type", "category", "description", "amount"]

def create_csv_file():
    if not os.path.exists(FILENAME) or os.path.getsize(FILENAME) == 0:
        with open(FILENAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)
        print(f"{FILENAME} created successfully.")
        return

    with open(FILENAME, mode='r', newline='') as file:
        existing_rows = list(csv.reader(file))

    if existing_rows and existing_rows[0] == HEADERS:
        print(f"{FILENAME} already exists.")
        return

    with open(FILENAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(HEADERS)
        writer.writerows(existing_rows)
    print(f"{FILENAME} headers restored successfully.")

def save_transaction(date, transaction_type, category, description, amount):
    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, transaction_type, category, description, amount])
    print("Transaction saved successfully.")

def get_valid_amount():
    while True:
        amount_str = input("Enter the amount: ")
        try:
            amount = float(amount_str)
            return amount
        except ValueError:
            print("Invalid amount. Please enter a valid number.")

def record_transaction():
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    transaction_type = input("Enter the transaction type (Income/Expense): ")
    category = input("Enter the category: ")
    description = input("Enter the description: ")
    amount = get_valid_amount()
    
    save_transaction(date, transaction_type, category, description, amount)

def view_pnl_summary():
    total_income = 0.0
    total_expense = 0.0

    with open(FILENAME, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            amount = float(row["amount"])
            if row["type"].lower() == "income":
                total_income += amount
            elif row["type"].lower() == "expense":
                total_expense += amount

    pnl_summary = {
        "Total Income": total_income,
        "Total Expense": total_expense,
        "Net Profit/Loss": total_income - total_expense
    }

    print("\nP&L Summary:")
    for key, value in pnl_summary.items():
        print(f"{key}: {value:.2f}")

def view_records_for_date():
    selected_date = input("Enter the date to view (YYYY-MM-DD): ").strip()
    try:
        datetime.strptime(selected_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    with open(FILENAME, mode='r', newline='') as file:
        records = [
            row for row in csv.DictReader(file)
            if row["date"].startswith(selected_date)
        ]

    if not records:
        print(f"No transactions found for {selected_date}.")
        return

    print(f"\nTransactions for {selected_date}:")
    for record in records:
        print(
            f"{record['date']} | {record['type']} | {record['category']} | "
            f"{record['description']} | {record['amount']}"
        )

def main():
    os.system("cls" if os.name == "nt" else "clear")
    create_csv_file()
    while True:
        print("\nMenu:")
        print("1. Record a transaction")
        print("2. View P&L summary")
        print("3. View transactions for a date")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            record_transaction()
        elif choice == '2':
            view_pnl_summary()
        elif choice == '3':
            view_records_for_date()
        elif choice == '4':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
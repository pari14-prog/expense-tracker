# Expense Tracker - Python Project
# By Pari Pande

import pandas as pd
from tabulate import tabulate
from datetime import datetime
import os

# ── File to save expenses ──────────────────────────
FILE = 'expenses.csv'

# ── Load existing expenses ─────────────────────────
def load_expenses():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)
    else:
        return pd.DataFrame(columns=['Date', 'Category', 'Description', 'Amount'])

# ── Save expenses to file ──────────────────────────
def save_expenses(df):
    df.to_csv(FILE, index=False)
    print("✅ Expenses saved!")

# ── Add new expense ────────────────────────────────
def add_expense(df):
    print("\n── Add New Expense ──")
    date = datetime.today().strftime('%Y-%m-%d')
    print(f"Date: {date}")
    
    print("\nCategories: Food, Transport, Shopping, Bills, Entertainment, Other")
    category = input("Enter category: ").strip().capitalize()
    description = input("Enter description: ").strip()
    
    while True:
        try:
            amount = float(input("Enter amount (₹): "))
            break
        except ValueError:
            print("❌ Invalid amount! Please enter a number.")
    
    new_expense = pd.DataFrame([[date, category, description, amount]],
                               columns=['Date', 'Category', 'Description', 'Amount'])
    df = pd.concat([df, new_expense], ignore_index=True)
    save_expenses(df)
    print(f"✅ Expense of ₹{amount} added successfully!")
    return df

# ── View all expenses ──────────────────────────────
def view_expenses(df):
    if df.empty:
        print("\n❌ No expenses found!")
        return
    print("\n── All Expenses ──")
    print(tabulate(df, headers='keys', tablefmt='rounded_outline', showindex=False))
    print(f"\n💰 Total Spent: ₹{df['Amount'].sum():.2f}")

# ── View summary by category ───────────────────────
def category_summary(df):
    if df.empty:
        print("\n❌ No expenses found!")
        return
    print("\n── Spending by Category ──")
    summary = df.groupby('Category')['Amount'].sum().reset_index()
    summary.columns = ['Category', 'Total Amount']
    summary = summary.sort_values('Total Amount', ascending=False)
    print(tabulate(summary, headers='keys', tablefmt='rounded_outline', showindex=False))

# ── Delete an expense ──────────────────────────────
def delete_expense(df):
    if df.empty:
        print("\n❌ No expenses to delete!")
        return df
    view_expenses(df)
    try:
        index = int(input("\nEnter row number to delete (starting from 0): "))
        df = df.drop(index).reset_index(drop=True)
        save_expenses(df)
        print("✅ Expense deleted!")
    except:
        print("❌ Invalid selection!")
    return df

# ── Monthly summary ────────────────────────────────
def monthly_summary(df):
    if df.empty:
        print("\n❌ No expenses found!")
        return
    df['Month'] = pd.to_datetime(df['Date']).dt.strftime('%Y-%m')
    summary = df.groupby('Month')['Amount'].sum().reset_index()
    summary.columns = ['Month', 'Total Spent']
    print("\n── Monthly Summary ──")
    print(tabulate(summary, headers='keys', tablefmt='rounded_outline', showindex=False))

# ── Main menu ──────────────────────────────────────
def main():
    print("=" * 40)
    print("   💰 Personal Expense Tracker")
    print("=" * 40)
    
    df = load_expenses()
    
    while True:
        print("\n── Menu ──")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category Summary")
        print("4. Monthly Summary")
        print("5. Delete Expense")
        print("6. Exit")
        
        choice = input("\nEnter choice (1-6): ").strip()
        
        if choice == '1':
            df = add_expense(df)
        elif choice == '2':
            view_expenses(df)
        elif choice == '3':
            category_summary(df)
        elif choice == '4':
            monthly_summary(df)
        elif choice == '5':
            df = delete_expense(df)
        elif choice == '6':
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please enter 1-6.")

if __name__ == "__main__":
    main()
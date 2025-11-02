import tkinter as tk
from tkinter import messagebox, filedialog
import csv
import os
import numpy as np
import plotly.graph_objects as go
from datetime import datetime

# -----------------------------
# Smart Expense Tracker
# -----------------------------

FILENAME = "expenses.csv"
BUDGET_LIMIT = 5000  # Default limit (you can change it)

# Create CSV if not exists
if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount"])

# Load expenses from CSV
def load_expenses():
    expenses = []
    with open(FILENAME, newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                expenses.append({
                    "Date": row["Date"],
                    "Category": row["Category"],
                    "Amount": float(row["Amount"])
                })
            except:
                pass
    return expenses

# Add expense to CSV
def add_expense():
    date = date_entry.get()
    category = category_entry.get()
    amount = amount_entry.get()

    if not date or not category or not amount:
        messagebox.showwarning("Input Error", "Please fill all fields.")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Input Error", "Amount must be a number.")
        return

    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount])

    # Budget alert
    total_spent = sum([e["Amount"] for e in load_expenses()])
    if total_spent > BUDGET_LIMIT:
        messagebox.showwarning("Budget Alert", f"⚠️ You exceeded your budget limit of ₹{BUDGET_LIMIT}!")

    messagebox.showinfo("Success", "Expense Added!")
    date_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

# Show summary using NumPy
def show_summary():
    expenses = load_expenses()
    if not expenses:
        messagebox.showinfo("No Data", "No expenses recorded.")
        return

    amounts = np.array([e["Amount"] for e in expenses])
    total = np.sum(amounts)
    avg = np.mean(amounts)
    messagebox.showinfo("Summary", f"Total: ₹{total:.2f}\nAverage: ₹{avg:.2f}")

# Interactive Plotly bar chart
def show_bar_chart():
    expenses = load_expenses()
    if not expenses:
        messagebox.showinfo("No Data", "No data to visualize.")
        return

    totals = {}
    for e in expenses:
        totals[e["Category"]] = totals.get(e["Category"], 0) + e["Amount"]

    fig = go.Figure([go.Bar(x=list(totals.keys()), y=list(totals.values()), marker_color="skyblue")])
    fig.update_layout(title="Category-wise Expenses", xaxis_title="Category", yaxis_title="Total (₹)")
    fig.show()

# Interactive Plotly pie chart
def show_pie_chart():
    expenses = load_expenses()
    if not expenses:
        messagebox.showinfo("No Data", "No data to visualize.")
        return

    totals = {}
    for e in expenses:
        totals[e["Category"]] = totals.get(e["Category"], 0) + e["Amount"]

    fig = go.Figure(data=[go.Pie(labels=list(totals.keys()), values=list(totals.values()), hole=0.3)])
    fig.update_layout(title="Spending Distribution")
    fig.show()

# Export backup
def export_backup():
    backup_name = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    os.system(f"copy {FILENAME} {backup_name}")
    messagebox.showinfo("Backup Created", f"Backup saved as {backup_name}")

# -----------------------------
# GUI Setup
# -----------------------------
root = tk.Tk()
root.title("Smart Expense Tracker")
root.geometry("420x400")
root.config(bg="#e9f5f5")

tk.Label(root, text="📅 Date (DD-MM-YYYY):", bg="#e9f5f5", font=("Arial", 10, "bold")).pack(pady=5)
date_entry = tk.Entry(root, width=35)
date_entry.pack()

tk.Label(root, text="📂 Category:", bg="#e9f5f5", font=("Arial", 10, "bold")).pack(pady=5)
category_entry = tk.Entry(root, width=35)
category_entry.pack()

tk.Label(root, text="💵 Amount (₹):", bg="#e9f5f5", font=("Arial", 10, "bold")).pack(pady=5)
amount_entry = tk.Entry(root, width=35)
amount_entry.pack()

tk.Button(root, text="Add Expense", command=add_expense, bg="#9df59d", width=20).pack(pady=8)
tk.Button(root, text="Show Summary", command=show_summary, bg="#87ceeb", width=20).pack(pady=8)
tk.Button(root, text="Bar Chart", command=show_bar_chart, bg="#ffb347", width=20).pack(pady=8)
tk.Button(root, text="Pie Chart", command=show_pie_chart, bg="#dda0dd", width=20).pack(pady=8)
tk.Button(root, text="Export Backup", command=export_backup, bg="#f08080", width=20).pack(pady=8)

root.mainloop()

import tkinter as tk
from tkinter import messagebox

transactions = []

# Add transaction
def add_transaction():
    t_type = type_var.get()
    amount = amount_entry.get()
    category = category_entry.get()

    if not amount or not category:
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        amount = float(amount)
    except:
        messagebox.showerror("Error", "Enter valid amount")
        return

    transactions.append({
        "type": t_type,
        "amount": amount,
        "category": category
    })

    update_list()
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)

# Update list display
def update_list():
    listbox.delete(0, tk.END)
    for t in transactions:
        listbox.insert(tk.END, f"{t['type']} - {t['amount']} ({t['category']})")

# Show balance
def show_balance():
    income = sum(t["amount"] for t in transactions if t["type"] == "income")
    expense = sum(t["amount"] for t in transactions if t["type"] == "expense")
    balance = income - expense

    messagebox.showinfo("Balance",
                        f"Income: {income}\nExpense: {expense}\nBalance: {balance}")

# Delete selected transaction
def delete_transaction():
    selected = listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Select a transaction")
        return

    transactions.pop(selected[0])
    update_list()

# GUI Setup
root = tk.Tk()
root.title("Financial Application")
root.geometry("400x400")

# Type
type_var = tk.StringVar(value="income")
tk.Label(root, text="Type").pack()
tk.OptionMenu(root, type_var, "income", "expense").pack()

# Amount
tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

# Category
tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

# Buttons
tk.Button(root, text="Add Transaction", command=add_transaction).pack(pady=5)
tk.Button(root, text="Show Balance", command=show_balance).pack(pady=5)
tk.Button(root, text="Delete Selected", command=delete_transaction).pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

root.mainloop()                                          

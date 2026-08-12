import tkinter as tk
from tkinter import ttk, messagebox

members = []
expenses = {}
descriptions = {}

# --- Functions ---
def add_member():
    name = entry_member.get()
    if name:
        members.append(name)
        messagebox.showinfo("Success", f"Member '{name}' added!")
        entry_member.delete(0, tk.END)
        update_member_list()
    else:
        messagebox.showwarning("Error", "Please enter a member name.")

def add_expense():
    if not members:
        messagebox.showwarning("Error", "No members available. Add members first.")
        return
    member = combo_member.get()
    description = entry_description.get()
    try:
        expense = float(entry_expense.get())
    except ValueError:
        messagebox.showwarning("Error", "Enter a valid expense amount.")
        return
    
    if member in members:
        expenses[member] = expense
        descriptions[member] = description
        messagebox.showinfo("Success", f"Expense added for {member}")
        entry_description.delete(0, tk.END)
        entry_expense.delete(0, tk.END)
        update_expense_list()
    else:
        messagebox.showwarning("Error", "Member not found.")

def view_total_expenses():
    if not expenses:
        messagebox.showinfo("Report", "No expenses recorded.")
        return
    total = sum(expenses.values())
    report = f"💰 Total expenses: {total}\n\n"
    for member, amount in expenses.items():
        report += f"{member}: {amount}\n"
    messagebox.showinfo("Total Expenses Report", report)

def view_individual_expenses():
    if not expenses:
        messagebox.showinfo("Report", "No expenses recorded.")
        return
    report = "📊 Individual Expenses:\n\n"
    for member in members:
        report += f"{member}: {descriptions.get(member, 'No description')} - {expenses.get(member, 0)}\n"
    messagebox.showinfo("Individual Expenses Report", report)

def calculate_per_member():
    if not expenses:
        messagebox.showinfo("Report", "No expenses recorded.")
        return
    total_expense = sum(expenses.values())
    num_members = len(members)
    if num_members == 0:
        messagebox.showinfo("Report", "No members available.")
        return
    amount_per_member = total_expense / num_members
    report = f"💵 Total expense: {total_expense}\nEach member should pay: {amount_per_member}\n\n"
    for member in members:
        balance = expenses.get(member, 0) - amount_per_member
        if balance > 0:
            report += f"{member} should receive {balance}\n"
        elif balance < 0:
            report += f"{member} should pay {-balance}\n"
        else:
            report += f"{member} is settled up.\n"
    messagebox.showinfo("Settlement Report", report)

def update_member_list():
    list_members.delete(0, tk.END)
    for m in members:
        list_members.insert(tk.END, m)

def update_expense_list():
    list_expenses.delete(0, tk.END)
    for m, e in expenses.items():
        list_expenses.insert(tk.END, f"{m}: {e} ({descriptions.get(m,'')})")

# --- GUI Setup ---
root = tk.Tk()
root.title("🎨 Smart Expense Splitter")
root.geometry("600x500")
root.configure(bg="#f0f8ff")  # Light blue background

style = ttk.Style()
style.configure("TButton", font=("Arial", 12), padding=6)
style.configure("TLabel", font=("Arial", 12), background="#f0f8ff")

# --- Member Section ---
frame_members = tk.LabelFrame(root, text="👥 Members", bg="#e6f7ff", font=("Arial", 14, "bold"))
frame_members.pack(fill="x", padx=10, pady=10)

entry_member = tk.Entry(frame_members, width=30)
entry_member.pack(side="left", padx=5, pady=5)
ttk.Button(frame_members, text="Add Member", command=add_member).pack(side="left", padx=5)

list_members = tk.Listbox(frame_members, height=5, width=40, bg="#ffffff", fg="#000080")
list_members.pack(padx=5, pady=5)

# --- Expense Section ---
frame_expenses = tk.LabelFrame(root, text="💸 Expenses", bg="#e6ffe6", font=("Arial", 14, "bold"))
frame_expenses.pack(fill="x", padx=10, pady=10)

combo_member = ttk.Combobox(frame_expenses, values=members, width=25)
combo_member.pack(padx=5, pady=5)

entry_description = tk.Entry(frame_expenses, width=30)
entry_description.pack(padx=5, pady=5)
entry_description.insert(0, "Description")

entry_expense = tk.Entry(frame_expenses, width=30)
entry_expense.pack(padx=5, pady=5)
entry_expense.insert(0, "Amount")

ttk.Button(frame_expenses, text="Add Expense", command=add_expense).pack(pady=5)

list_expenses = tk.Listbox(frame_expenses, height=5, width=50, bg="#fff0f5", fg="#800000")
list_expenses.pack(padx=5, pady=5)

# --- Reports Section ---
frame_reports = tk.LabelFrame(root, text="📑 Reports", bg="#ffffe6", font=("Arial", 14, "bold"))
frame_reports.pack(fill="x", padx=10, pady=10)

ttk.Button(frame_reports, text="View Total Expenses", command=view_total_expenses).pack(pady=5)
ttk.Button(frame_reports, text="View Individual Expenses", command=view_individual_expenses).pack(pady=5)
ttk.Button(frame_reports, text="Calculate Settlement", command=calculate_per_member).pack(pady=5)

# --- Exit ---
ttk.Button(root, text="Exit", command=root.quit).pack(pady=10)

root.mainloop()

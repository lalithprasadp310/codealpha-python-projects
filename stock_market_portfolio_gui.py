import tkinter as tk
from tkinter import messagebox

prices = {"AAPL": 180, "TSLA": 250}
portfolio = {}

def add():
    stock = stock_entry.get().upper()
    qty = qty_entry.get()

    if stock not in prices:
        messagebox.showerror("Error", "Invalid stock")
        return

    try:
        qty = int(qty)
    except:
        messagebox.showerror("Error", "Enter number")
        return

    portfolio[stock] = portfolio.get(stock, 0) + qty
    messagebox.showinfo("Added", "Stock added!")

def show():
    if not portfolio:
        messagebox.showinfo("Portfolio", "Empty")
        return

    result = ""
    total = 0

    for s, q in portfolio.items():
        val = prices[s] * q
        total += val
        result += f"{s}: {q} = ${val}\n"

    result += f"\nTotal: ${total}"
    messagebox.showinfo("Portfolio", result)

root = tk.Tk()
root.title("Stock Tracker")

tk.Label(root, text="Stock").pack()
stock_entry = tk.Entry(root)
stock_entry.pack()

tk.Label(root, text="Quantity").pack()
qty_entry = tk.Entry(root)
qty_entry.pack()

tk.Button(root, text="Add", command=add).pack()
tk.Button(root, text="Show Portfolio", command=show).pack()

root.mainloop()
import tkinter as tk
from tkinter import messagebox
from forex_python.converter import CurrencyRates

def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_curr = from_currency_entry.get().upper()
        to_curr = to_currency_entry.get().upper()
        result = c.convert(from_curr, to_curr, amount)
        result_label.config(text=f"{amount:.2f} {from_curr} = {result:.2f} {to_curr}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

c = CurrencyRates()

root = tk.Tk()
root.title("Currency Converter")

tk.Label(root, text="From Currency (e.g. USD):").grid(row=0, column=0)
from_currency_entry = tk.Entry(root)
from_currency_entry.grid(row=0, column=1)

tk.Label(root, text="To Currency (e.g. EUR):").grid(row=1, column=0)
to_currency_entry = tk.Entry(root)
to_currency_entry.grid(row=1, column=1)

tk.Label(root, text="Amount:").grid(row=2, column=0)
amount_entry = tk.Entry(root)
amount_entry.grid(row=2, column=1)

convert_button = tk.Button(root, text="Convert", command=convert_currency)
convert_button.grid(row=3, column=0, columnspan=2)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.grid(row=4, column=0, columnspan=2)

root.mainloop()

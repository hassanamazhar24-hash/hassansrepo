import tkinter as tk
from tkinter import ttk
import requests 

response = requests.get("https://open-rates.currencyfreaks.com/rates")

currenciesdict = response.json()

rates = currenciesdict["rates"]

root = tk.Tk()
root.geometry("500x500")

root.grid_columnconfigure(0, weight=1)

title = tk.Label(root, text="Currency Converter")
title.grid(column = 0, row = 0, pady=20)

to_currency_button_label = tk.Label(root, text="To:")
to_currency_button_label.grid(column = 0, row = 12, padx=(0, 110), pady=(50, 0))
to_currency_textbox = tk.Entry(root)
to_currency_textbox.grid(column = 0, row = 12, padx=(0, 10), pady=(85,0))
root.mainloop()
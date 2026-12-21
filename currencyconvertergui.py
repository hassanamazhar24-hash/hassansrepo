import tkinter as tk
from tkinter import ttk
import requests 

response = requests.get("https://open-rates.currencyfreaks.com/rates")

currenciesdict = response.json()

rates = currenciesdict["rates"]

root = tk.Tk()
frame = tk.Frame(root, width=300, height=300)
frame.grid(column = 0, row = 0)


title = tk.Label(frame, text="Currency Converter")
title.grid(column = 2, row = 2)

root.mainloop()
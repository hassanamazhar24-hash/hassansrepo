import tkinter as tk
from tkinter import ttk
import requests 

response = requests.get("https://open-rates.currencyfreaks.com/rates")

currenciesdict = response.json()

rates = currenciesdict["rates"]

root = tk.Tk()
frame = tk.Frame(root, width=300, height=300)
widgframe = tk.Frame(frame)

title = tk.Label(widgframe, text="Currency Converter")
title.grid(row=0, column = 3)



root.mainloop()
import os
import tkinter as tk
from tkinter import filedialog, messagebox
import core

folder_path = os.path.dirname(os.path.abspath(__file__))
products_path = os.path.join(folder_path, "product_data.csv")

visible_products = []

frame = tk.Tk()
frame.title("Product Management System")
frame.geometry("800x600")
frame.mainloop()
import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import core

folder_path = os.path.dirname(os.path.abspath(__file__))
products_path = os.path.join(folder_path, "product_data.csv")

#Every thing which is needed by the functions in the GUI is stored in this dictionary. This is to avoid using global variables.
container = {}
visible_products = []

def num_to_str(value):
    return f"{value:g}"


def make_frame():
    frame = tk.Tk()
    container["frame"] = frame
    frame.title("Product Management System")
    frame.geometry("800x600")

    look_and_feel = ttk.Style()
    look_and_feel.theme_use("clam")
    look_and_feel.configure("Treeview", background="#D3D3D3", foreground="black", rowheight=25, fieldbackground="#D3D3D3")

    tk.Label(frame, text="Inventory Management", font=("Montserrat", 20, "bold")).pack(anchor="w", padx=10, pady=10)

    titles = ("S.I", "Product Name", "Price", "Quantity", "Date Added")
    positions = (50, 250, 400, 500, 600)
    chart = ttk.Treeview(frame, columns=titles, show="headings", selectmode="browse", height=20)

    for i in 







   """ 
    frame = tk.Tk()
    frame.title("Product Management System")
    frame.geometry("800x600")

    frame.mainloop()
    """
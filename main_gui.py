import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import core

folder_path = os.path.dirname(os.path.abspath(__file__))
products_path = os.path.join(folder_path, "product_data.csv")

#Every thing which is needed by the functions in the GUI is stored in this dictionary. This is to avoid using global variables.
container = {}
visible_products = []

#Here we define a function to convert a number to a string with no trailing zeros after the decimal point
def num_to_str(value):
    return f"{value:g}"

def chart_reloader():
    chart = container["chart"]
    chart.delete(*chart.get_children())
    visible_products.clear()
    visible_products.extend(core.get_visible_products())

    for i, product in enumerate(visible_products, start=1):
        total = sum(product["price"] * product["quantity"] for product in visible_products)
        chart.insert("", "end", values=(i, product["Product Name"], str(product["Date Added"]), num_to_str(product["quantity"]),f'${num_to_str(product["price"])}'))

        count, quant, total_price = core.total_inventory_value()
        container["Total"].config(text=f"Total: ${num_to_str(total)}       Quantity: {num_to_str(quant)}       Total Price: {total_price:.2f}")

def product_selected():
    chart = container["chart"]
    selected_item = chart.selection()
    if selected_item:
        index = chart.index(selected_item)
        product = visible_products[index]
        container["selected_product"] = product
    else:
        container["selected_product"] = None

def make_frame():
    frame = tk.Tk()
    container["frame"] = frame
    frame.title("Product Management System")
    frame.geometry("800x600")

    look_and_feel = ttk.Style(frame)
    look_and_feel.theme_use("clam")
    look_and_feel.configure("Treeview", background="#D3D3D3", foreground="black", rowheight=25, fieldbackground="#D3D3D3")

    tk.Label(frame, text="Inventory Management", font=("Montserrat", 20, "bold")).pack(anchor="w", padx=10, pady=10)

    titles = ("S.I", "Product Name", "Price", "Quantity", "Date Added")
    #positions = (50, 250, 400, 500, 600)
    chart = ttk.Treeview(frame, columns=titles, show="headings", selectmode="browse", height=12)

    for i in range(len(titles)):
        chart.heading(titles[i], text=titles[i])
        chart.column(titles[i], width=150, anchor="w" if i < 3 else "center")
    chart.pack(fill="both", expand=True, padx=10, pady=10)
    container["chart"] = chart

    container["Total"] = tk.Label(frame, text="Total: $0.00", font=("Montserrat", 14, "bold"))
    container["Total"].pack(anchor="e", padx=10, pady=10)

    add_button = tk.Button(frame, text="Add Product")
    add_button.pack(fill="x", padx=10, pady=5)
    top_titles = ["Product Name", "Price", "Quantity", "Date Added (blank for today)"]
    functions_names = ["enter_product_name",  "enter_product_quantity", "enter_product_price", "enter_product_date"]
    inner_box = [26, 10, 10, 16]
    for title in range(len(top_titles)):
        tk.Label(frame, text=top_titles[title], font=("Montserrat", 12)).pack(anchor="w", padx=10, pady=5)
        container[functions_names[title]] = tk.Entry(frame, width=inner_box[title])
        container[functions_names[title]].grid(row=title + 1, column=1, padx=10, pady=5, sticky="w")
    tk.Button(add_button, text="Submit", command=core.add_product).pack(pady=10)

    function_activity = ttk.LabelFrame(frame, text="Product Selected")
    function_activity.pack(fill="x", padx=10, pady=5)
    tk.Label(function_activity, text="Product Quantity:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
    tk.Label(function_activity, text="Date Selling:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
    container["sell_product_quantity"] = tk.Entry(function_activity, width=10)
    container["date_selling"] = tk.Entry(function_activity, width=16)
    container["sell_product_quantity"].grid(row=0, column=1, padx=10, pady=5, sticky="w")
    container["date_selling"].grid(row=1, column=1, padx=10, pady=5, sticky="w")
    tk.Button(function_activity, text="Sell Product", command=core.sell_product).grid(row=0, column=2, padx=10, pady=5, sticky="w")
    tk.Button(function_activity, text="Delete Product", command=core.delete_product).grid(row=1, column=2, padx=10, pady=5, sticky="w")
    tk.Button(function_activity, text="Remove Product Quantity", command=core.update_product).grid(row=2, column=2, padx=10, pady=5, sticky="w")

    frame.protocol("WM_DELETE_WINDOW", core.on_closing)
    return frame

def main():
    frame = tk.Tk()
    frame.title("Product Management System")
    frame.geometry("800x600")

    frame.mainloop()

if __name__ == "__main__":
    main()
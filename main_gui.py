# GenAI Acknowledgement:
# I acknowledge the use of Claude (Claude Opus 5.5, Anthropic, https://claude.ai/)
# as a GenAI-assisted reviewer.
# It provided feedback on potential improvements.
# I reviewed the suggestion, checked the code, and tested it myself.

import os
import tkinter as tk
from tkinter import messagebox, ttk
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
    visible_products.extend(core.product_in_stock())

    for i, product in enumerate(visible_products, start=1):
        chart.insert("", "end", values=(i, product["Product Name"], f'£{num_to_str(product["Price"])}', num_to_str(product["Quantity"]), str(product["Date Added"])))

    count, quant, total_price = core.total_values()
    container["Total"].config(text=f"Products: {count}       Quantity: {num_to_str(quant)}       Total Price: {total_price:.2f}")

def product_selected():
    chart = container["chart"]
    selected_item = chart.selection()
    if len(selected_item) == 0:
        messagebox.showwarning("No Selection", "Please select a product from the list.")
        return None
    else:
        return visible_products[chart.index(selected_item[0])]

def clean_chart(*tags):
    for tag in tags:
        container[tag].delete(0, "end")

def click_add_product():
    try:
        productquantity = int(container["add_quantity"].get())
        productprice = float(container["add_price"]. get())
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numeric values for quantity and price.")
        return
    try:
        products = core.add_product(
            container["add_name"].get(),
            productquantity,
            productprice,
            container["add_date"].get()
        )
    except ValueError as e:
        messagebox.showerror("Error", str(e))
        return
    clean_chart("add_name", "add_quantity", "add_price", "add_date")
    chart_reloader()
    messagebox.showinfo("Success", "Product added successfully!")

def click_sell_product():
    product = product_selected()
    if product is None:
        return
    try:
        quantity = int(container["sell_product_quantity"].get())
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter a valid numeric value for quantity.")
        return
    try:
        core.sell_product(product, quantity, container["date_selling"].get())
    except ValueError as e:
        messagebox.showerror("Error", str(e))
        return
    clean_chart("sell_product_quantity", "date_selling")
    chart_reloader()
    messagebox.showinfo("Success", "Product sold successfully!")

def click_remove_product():
    product = product_selected()
    if product is None:
        return
    try:
        productamount = int(container["sell_product_quantity"].get())
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter a valid numeric value for quantity.")
        return
    try:
        whole_product_deleted = core.remove_product_quantity(product, productamount)
    except ValueError as e:
        messagebox.showerror("Error", str(e))
        return
    clean_chart("sell_product_quantity", "date_selling")
    chart_reloader()
    if whole_product_deleted:
        messagebox.showinfo("Success", "Product deleted successfully!")
    else:
        messagebox.showinfo("Success", "Product quantity updated successfully!")

def click_delete_product():
    product = product_selected()
    if product is None:
        return
    if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this product?"):
        core.delete_product(product)
        chart_reloader()
        messagebox.showinfo("Success", "Product deleted successfully!")

def do_while_exit():
    prompt = messagebox.askyesno("Exit", "Do you want to save changes before exiting?")
    if prompt is None:
        return
    if prompt and core.product_data:
        try:
            core.save_product_data(products_path)
        except OSError:
            messagebox.showerror("Error", "The file is already open, hence, it could not be saved.")
            return
    container["frame"].destroy()

def product_loader():
    try:
        core.load_product_data(products_path)
    except FileNotFoundError:
        messagebox.showwarning("File Not Found", "Product data file not found. Starting with an empty inventory.")
    except (ValueError, TypeError) as e:
        messagebox.showerror("Error", f"Failed to load product data: {e}")
        core.product_data.clear()

def make_frame():
    frame = tk.Tk()
    container["frame"] = frame
    frame.title("Product Management System")
    frame.geometry("850x760")

    look_and_feel = ttk.Style(frame)
    look_and_feel.theme_use("clam")
    look_and_feel.configure("Treeview", background="#D3D3D3", foreground="black", rowheight=25, fieldbackground="#D3D3D3")

    tk.Label(frame, text="Inventory Management", font=("Montserrat", 20, "bold")).pack(anchor="w", padx=10, pady=10)

    titles = ("S.I", "Product Name", "Price", "Quantity", "Date Added")
    chart = ttk.Treeview(frame, columns=titles, show="headings", selectmode="browse", height=8)

    for i in range(len(titles)):
        chart.heading(titles[i], text=titles[i])
        chart.column(titles[i], width=150, anchor="w" if i < 3 else "center")
    chart.pack(fill="both", expand=True, padx=10, pady=10)
    container["chart"] = chart

    container["Total"] = tk.Label(frame, text="", font=("Montserrat", 14, "bold"))
    container["Total"].pack(anchor="e", padx=10, pady=5)

    add_button = ttk.LabelFrame(frame, text="Add Product")
    add_button.pack(fill="x", padx=10, pady=5)
    top_titles = ["Product Name", "Price", "Quantity", "Date Added (blank for today)"]
    #functions_names = ["enter_product_name",  "enter_product_quantity", "enter_product_price", "enter_product_date"]
    functions_names = ["add_name", "add_price", "add_quantity", "add_date"]
    inner_box = [26, 10, 10, 16]
    
    for column in range(len(top_titles)):
        tk.Label(add_button, text=top_titles[column], font=("Montserrat", 12)).grid(row=column +1, column=0, padx=10, pady=5, sticky="w")
        container[functions_names[column]] = tk.Entry(add_button, width=inner_box[column])
        container[functions_names[column]].grid(row=column + 1, column=1, padx=10, pady=5, sticky="w")
    tk.Button(add_button, text="Submit", command=click_add_product).grid(row=1, column=4, padx=10, pady=5)

    function_activity = ttk.LabelFrame(frame, text="Product Selected")
    function_activity.pack(fill="x", padx=10, pady=5)
    tk.Label(function_activity, text="Product Quantity:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
    tk.Label(function_activity, text="Date Selling:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
    container["sell_product_quantity"] = tk.Entry(function_activity, width=10)
    container["date_selling"] = tk.Entry(function_activity, width=16)
    container["sell_product_quantity"].grid(row=0, column=1, padx=10, pady=5, sticky="w")
    container["date_selling"].grid(row=1, column=1, padx=10, pady=5, sticky="w")
    tk.Button(function_activity, text="Sell Product", command=click_sell_product).grid(row=0, column=2, padx=10, pady=5, sticky="w")
    tk.Button(function_activity, text="Delete Product", command=click_delete_product).grid(row=1, column=2, padx=10, pady=5, sticky="w")
    tk.Button(function_activity, text="Remove Product Quantity", command=click_remove_product).grid(row=2, column=2, padx=10, pady=5, sticky="w")

    frame.protocol("WM_DELETE_WINDOW", do_while_exit)
    return frame

def main():
    frame = make_frame()
    product_loader()
    chart_reloader()
    frame.mainloop()

if __name__ == "__main__":
    main()
# GenAI Acknowledgement:
# I acknowledge the use of Claude (Claude Opus 5.5, Anthropic, https://claude.ai/)
# as a GenAI-assisted reviewer.
# It provided feedback on potential improvements.
# I reviewed the suggestion, checked the code, and tested it myself.

import os
import csv
from datetime import datetime, date

product_data = []
sale_history_data = []

def product_date(text):
    text = text.strip()
    if text == "":
        return date.today()
    try:
        return datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Invalid date format. Please use YYYY-MM-DD.")

def load_product_data(data_set):
    product_data.clear()
    try:
        with open(data_set, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file, skipinitialspace=True)
            for row in reader:
                try:
                    product_data.append({
                        "Product ID": row["Product ID"],
                        "Product Name": row["Product Name"],
                        "Price": float(row["Price"]),
                        "Quantity": float(row["Quantity"]),
                        "Date Added": product_date(row["Date Added"])
                })
                except KeyError:
                    raise ValueError("Missing required fields in the dataset. Please check the file.")
    except FileNotFoundError:
        pass

def save_product_data(data_set):
    with open(data_set, mode='w', newline='', encoding='utf-8') as file:
        fieldnames = ["Product ID", "Product Name", "Price", "Quantity", "Date Added"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for product in product_data:
            writer.writerow({
                "Product ID": product["Product ID"],
                "Product Name": product["Product Name"],
                "Price": product["Price"],
                "Quantity": product["Quantity"],
                "Date Added": product["Date Added"].isoformat()
            })

def product_sorting(product):
    return product["Product Name"].lower()

def product_in_stock(sort_text = ""):
    show_data = []

    for product in product_data:
        if product["Quantity"] > 0 and sort_text.lower() in product["Product Name"].lower():
            show_data.append(product)

    show_data.sort(key = product_sorting)
    return show_data

def product_si():
    initial_product = 0
    for product in product_data:
        if int(product["Product ID"]) > initial_product:
            initial_product = int(product["Product ID"])
    return str(initial_product + 1)

def add_product(product_name, product_quantity, product_price, pdt_date = ""):
    product_name = product_name.strip()
    if product_name == "":
        raise ValueError("Please input a name for the product!!")
    if product_quantity < 0:
        raise ValueError("Please enter a value greater than zero (0)")
    if product_price <= 0:
        raise ValueError("Invalid price, please enter a value greater than zero")
    product = {
            "Product ID": product_si(),
            "Product Name": product_name,
            "Price": product_price,
            "Quantity": product_quantity,
            "Date Added": product_date(pdt_date)
    }
    product_data.append(product)
    return product

def delete_product(product):
    product_data.remove(product)

def remove_product_quantity(product, amount):
    if amount <= 0:
        raise ValueError("Please enter a product quantity above zero (0)")
    if amount >= product["Quantity"]:
        product_data.remove(product)
        return True
    product["Quantity"] -= amount
    return False

def sell_product(product, quantity, sale_date = ""):
    if quantity <= 0:
        raise ValueError("The quantity of the product must be above zero (0)")
    if quantity > product["Quantity"]:
        raise ValueError(f'The total amount of the product is {product["Quantity"]}, please try again!')
    sold_date = product_date(sale_date)
    if sold_date < product["Date Added"]:
        raise ValueError("The sale date cannot be added for the product added date, please try again")
    product["Quantity"] -= quantity
    sell_data = {
        "Product Name": product["Product Name"],
        "Sell Date": sold_date,
        "Quantity Sold": quantity,
        "Product Price": product["Price"],
        "Total Sale": quantity * product["Price"]
    }
    sale_history_data.append(sell_data)
    return sell_data

def total_values():
    stock = product_in_stock()
    units = 0
    values = 0
    for product in stock:
        units += product["Quantity"]
        values += product["Quantity"] * product["Price"]
    return len(stock), units, values
# GenAI Acknowledgement:
# I acknowledge the use of Claude (Claude Opus 5.5, Anthropic, https://claude.ai/)
# as a GenAI-assisted reviewer.
# It provided feedback on potential improvements.
# I reviewed the suggestion, checked the code, and tested it myself.

import os
import core

frame_width = 75

#These lists are already implimented in the core.py file and are used to store the product dataset and sale history dataset.
#product_data = []
#sale_history_data = []

program_folder = os.path.dirname(os.path.abspath(__file__))
product_data_file = os.path.join(program_folder, "product_data.csv")

def preload_datasets():
    #New preload function, the core.py file is now responsible for preloading the product dataset and read from the CSV file.
    try:
        core.load_product_data(product_data_file)
    except ValueError as e:
        print(f"Error loading product data: {e}")
        print("Starting with an empty product dataset.")
        pass

def enter_product_date(inputed_date):
    # Prompt the user to enter a date in the format YYYY-MM-DD
    while True:
        date_string = input(inputed_date).strip()
        try:
            # Validate the date format using the core.product_date function
            core.product_date(date_string)
            return date_string
        except ValueError:
            print("Invalid date format. Please enter the date in YYYY-MM-DD format.")

def add_inventory():
    def number_of_products():
        while True:
            try:
                num_products = int(input("Enter the number of products to add: "))
                if num_products <= 0:
                    print("Please enter a positive integer.")
                else:
                    return num_products
            except ValueError:
                print("Invalid input. Please enter a valid integer.")

    def get_product_price():
        while True:
            try:
                price = float(input("Enter the product price: "))
                if price < 0:
                    print("Price cannot be negative. Please enter a valid price.")
                else:
                    return price
            except ValueError:
                print("Invalid input. Please enter a valid number.")

    def get_product_quantity(i):
        while True:
            try:
                quantity = int(input(f"Enter the quantity of product {i}: "))
                if quantity < 0:
                    print("Quantity cannot be negative. Please enter a valid quantity.")
                else:
                    return quantity
            except ValueError:
                print("Invalid input. Please enter a valid integer.")

    print("Add Inventory")
    num_products = number_of_products()           
    #Extra unnecessary code removed to avoid redundancy. The price is now collected for each product individually.
    #price = get_product_price()

    # Add the product to the inventory
    product_added = []

    for i in range(1, num_products + 1):
        while True:
            product_name = input(f"Enter the name of product {i}: ")
            product_quantity = get_product_quantity(i)
            product_date = enter_product_date(f"Enter the date for product {i} (YYYY-MM-DD) or leave blank for today: ")
            # Use the same price for all products added in this batch
            product_price = get_product_price()

            try:
                product = core.add_product(product_name, product_quantity, product_price, product_date)
                product_added.append(product)
                break  # Exit the loop if the product is added successfully
            except ValueError as e:
                print(f"Error adding product: {e}. Please try again.")

    print("=" * frame_width)
    print(f'{"#":<15}{"Add Inventory":^{frame_width - 30}}{"#":>15}')
    print("=" * frame_width)
    #print("\n" + "=" * frame_width)
    print(f"{"S.I":<6}{"Product Name":<20}{"Date":<15}{"Quantity":<10}{"Price":<10}{"Total":<12}")
    print("=" * frame_width)

    gross_price = 0
    for index, product in enumerate(product_added, start=1):
        total_price = product["Quantity"] * product["Price"]
        gross_price += total_price
        print(f"{index:<6}{product['Product Name']:<20}{str(product['Date Added']):<15}{product['Quantity']:<10}{product['Price']:<10.2f}{total_price:<12.2f}")

    print("=" * frame_width)
    print(f"{"Gross Price#":<6}{"":<20}{"":<15}{"":<10}{"":<10}{gross_price:<2.2f}")
    print("=" * frame_width)

    input("\nPress Enter to return to the main menu...")

# This helper function is to get the products that are in stock (quantity > 0) and sort them alphabetically by product name.
"""
def ready_products():
    product_in_stock = []

    for product in product_data:
        #in stock product are only shown in the inventory for this condition.
        if product["Quantity"] > 0:
            product_in_stock.append(product)

    #Sorting operation in alphabetical order of the product names to make it easier for the user to find a specific product in stock.
    product_in_stock.sort(key=lambda product: product["Name"])
    return product_in_stock
"""

def view_inventory():
    products_ready_for_sale = core.product_in_stock()  # Use the core.product_in_stock function to get products in stock
    if not products_ready_for_sale:
        print("No products in inventory.")
        input("Press Enter to return to the main menu...")
        return

    print("=" * frame_width)
    print(f'{"#":<15}{"View Inventory":^{frame_width - 30}}{"#":>15}')
    print("=" * frame_width)
    #print("\n" + "=" * frame_width)
    print(f"{"S.I":<6}{"Product Name":<20}{"Date":<15}{"Quantity":<10}{"Price":<10}{"Total":<12}")
    print("=" * frame_width)
    
    #for index, product in enumerate(product_data, start=1):
    for index, product in enumerate(products_ready_for_sale, start=1):
        total_price = product["Quantity"] * product["Price"]
        print(f"{index:<6}{product['Product Name']:<20}{str(product['Date Added']):<15}{product['Quantity']:<10}{product['Price']:<10.2f}{total_price:<12.2f}")

    count, units, gross_price = core.total_values()
    print("=" * frame_width)
    print(f"{"Gross Price#":<6}{"":<20}{"":<15}{"":<10}{"":<10}{gross_price:<2.2f}")
    print("=" * frame_width)

    input("\nPress Enter to return to the main menu...")

def save_inventory():
    # Use the core.product_in_stock function to get products in stock
    products_ready_for_sale = core.product_in_stock()
    """
    if not products_ready_for_sale:
        print("No products in inventory to save.")
        return
    """
    if not core.product_data:
        print("No products to save.")
        return

    try:
        core.save_product_data(product_data_file)
        with open("inventory_data.txt", "w") as file:
            file.write("=" * frame_width + "\n")
            file.write(f'{"#":<15}{"Inventory Data":^{frame_width - 30}}{"#":>15}\n')
            file.write("=" * frame_width + "\n")

            file.write(f"{"S.I":<6}{"Product Name":<20}{"Date":<15}{"Quantity":<10}{"Price":<10}{"Total":<12}\n")
            file.write("=" * frame_width + "\n")

            for index, product in enumerate(products_ready_for_sale, start=1):
                total_price = product["Quantity"] * product["Price"]
                file.write(f"{index:<6}{product['Product Name']:<20}{str(product['Date Added']):<15}{product['Quantity']:<10}{product['Price']:<10.2f}{total_price:<12.2f}")

            count, units, gross_price = core.total_values()
            file.write("=" * frame_width + "\n")
            file.write(f"{"Gross Price#":<6}{"":<20}{"":<15}{"":<10}{"":<10}{gross_price:<2.2f}\n")
            file.write("=" * frame_width + "\n")

        print("Inventory data saved to 'inventory_data.txt' also in 'product_data.csv' successfully.")

    except Exception as error_occured:
        print(f"An error occurred while saving inventory data: {error_occured}")

def delete_inventory():
    products_ready_for_sale = core.product_in_stock()
    if not products_ready_for_sale:
        print("No products in inventory to delete.")
        input("Press Enter to return to the main menu...")
        return

    print("=" * frame_width)
    print(f'{"#":<15}{"Delete Inventory":^{frame_width - 30}}{"#":>15}')
    print("=" * frame_width)
    #print("\n" + "=" * frame_width)
    print(f"{"S.I":<6}{"Product Name":<20}{"Date":<15}{"Quantity":<10}{"Price":<10}{"Total":<12}")
    print("=" * frame_width)
    #Options to delete a product completely or delete a specific quantity of a product
    print("1. Delete a product completely")
    print("2. Delete a specific quantity of a product")
    print("3. Return back to the main menu")
    print("=" * frame_width)
    user_choice = input("Enter your choice (1-3): ")

    if user_choice == '3':
        print("Returning to the main menu...")
        return

    elif user_choice not in ['1', '2']:
        print("Invalid choice. Returning to the main menu...")
        return

    print("=" * frame_width)
    print(f"{"S.I":<6}{"Product Name":<20}{"Date":<15}{"Quantity":<10}{"Price":<10}{"Total":<12}")
    print("=" * frame_width)

    for index, product in enumerate(products_ready_for_sale, start=1):
        total_price = product["Quantity"] * product["Price"]
        print(f"{index:<6}{product['Product Name']:<20}{str(product['Date Added']):<15}{product['Quantity']:<10}{product['Price']:<10.2f}{total_price:<12.2f}")

    print("=" * frame_width)

    try:
        delete_index = int(input("Enter the S.I of the product to delete (or 0 to cancel): "))
        if delete_index == 0:
            print("Deletion cancelled.")
        elif 1 <= delete_index <= len(products_ready_for_sale):
            deleted_product = products_ready_for_sale[delete_index - 1]

            product_deleted = None
            product_existing = 0

            if user_choice == '1':
                #Here the product is deleted completely from the inventory
                product_deleted = deleted_product["Quantity"]
                core.delete_product(deleted_product)
                print(f"Deleted product: {deleted_product['Product Name']}")
            elif user_choice == '2':
                """
                Here the user is prompted to enter the quantity to delete from the selected product. 
                If the quantity to delete is greater than or equal to the current quantity, the product is deleted completely. 
                Otherwise, the specified quantity is subtracted from the product's quantity.
                """
                quantity_to_delete = int(input("Enter the quantity to delete: "))
                try:
                    if core.remove_product_quantity(deleted_product, quantity_to_delete):
                        quantity_to_delete = deleted_product["Quantity"]
                        #print(f"Deleted product: {deleted_product['Product Name']}")
                    else:
                        product_deleted = quantity_to_delete
                        product_existing = deleted_product["Quantity"]
                        #print(f"Deleted {quantity_to_delete} from product: {deleted_product['Product Name']}")
                except ValueError as e:
                    print(f"Invalid input. Please enter a valid integer: {e}")
            if product_deleted is not None:
                total_deleted = product_deleted * deleted_product["Price"]
                print("=" * frame_width)
                print(f'{"#":<15}{"Deleted Inventory":^{frame_width - 30}}{"#":>15}')
                print("=" * frame_width)
                print(f"{"Product Name":<20}{"Quantity Deleted":<20}{"Price":<15}{"Total Value":<15}")
                print("=" * frame_width)
                print(f"{deleted_product['Product Name']:<20}{product_deleted:<20}{deleted_product['Price']:<15.2f}{total_deleted:<15.2f}")
                print("=" * frame_width)
        else:
            print("Invalid S.I. Please enter a valid number.")
    except ValueError:
        print("Invalid input. Please enter a valid integer.\n")
    input("Press Enter to return to the main menu...")

def sale_inventory():
    products_ready_for_sale = core.product_in_stock()

    if not products_ready_for_sale:
        print("No products in stock for sale.")
        input("Press Enter to return to the main menu...")
        return

    print("=" * frame_width)
    print(f'{"#":<15}{"Sale Inventory":^{frame_width - 30}}{"#":>15}')
    print("=" * frame_width)
    print(f"{"S.I":<6}{"Product Name":<20}{"Date":<15}{"Quantity":<10}{"Price":<10}{"Total":<12}")
    print("=" * frame_width)

    for index, product in enumerate(products_ready_for_sale, start=1):
        total_price = product["Quantity"] * product["Price"]
        print(f"{index:<6}{product['Product Name']:<20}{str(product['Date Added']):<15}{product['Quantity']:<10}{product['Price']:<10.2f}{total_price:<12.2f}")
    print("=" * frame_width)

    try:
        sale_index = int(input("Enter the S.I of the product to sell (or 0 to cancel): "))

        if sale_index == 0:
            print("Sale cancelled.")
            return
        elif 1 <= sale_index <= len(products_ready_for_sale):
            selected_product = products_ready_for_sale[sale_index - 1]
            quantity_to_sell = int(input(f"Enter the quantity to sell for {selected_product['Product Name']}: "))
            product_sale_date = enter_product_date(f"Enter the sale date for {selected_product['Product Name']} (YYYY-MM-DD) or leave blank for today: ")
            try:
                sale_record = core.sell_product(selected_product, quantity_to_sell, product_sale_date)
                print("=" * frame_width)
                print(f'{"#":<15}{"Sale Record":^{frame_width - 30}}{"#":>15}')
                print("=" * frame_width)
                print(f"{"Product Name":<20}{"Sell Date":<15}{"Quantity Sold":<15}{"Product Price":<15}{"Total Sale":<15}")
                print("=" * frame_width)
                print(f"{sale_record['Product Name']:<20}{str(sale_record['Sell Date']):<15}{sale_record['Quantity Sold']:<15}{sale_record['Product Price']:<15.2f}{sale_record['Total Sale']:<15.2f}")
                print("=" * frame_width)
                print("\n" + f"Sold {quantity_to_sell} of {selected_product['Product Name']} on {sale_record['Sell Date']}.\nTotal Sale: {sale_record['Total Sale']:.2f}")
            except ValueError as e:
                print(f"Error: {e}")
        else:
            print("Invalid S.I. Please enter a valid number.")
    except ValueError:
        print("Invalid input. Please enter a valid integer.\n")
    input("Press Enter to return to the main menu...")

def product_sale_performance_graph():
    print("Function 'Product Sale Performance Graph' is not yet implemented.")
    print("Press Enter to return to the main menu...")
    input()


def main():
    # Define the main menu options
    main_menu = [
        "1. View Inventory",
        "2. Add Inventory",
        "3. Delete Inventory",
        "4. Sale Inventory",
        "5. Product Sale Performance Graph",
        "6. Exit"
    ]

    while True:
        os.system('cls' if os.name == 'nt' else 'clear')

        # Print the main menu with a frame
        print("=" * frame_width)
        print(f'{"#":<15}{"Inventory Management System":^{frame_width - 30}}{"#":>15}')
        print("=" * frame_width)
        #print()

        for option in main_menu:
            print(f"{"#":<15}{option:^{frame_width - 30}}{"#":>15}")
        
        print("=" * frame_width)

        choice = input("Enter your choice (1-6): ")

        # Here the functions view_inventory, add_inventory, delete_inventory, sale_inventory, and sale_history
        # should be defined elsewhere in the code and is not yet made.
        if choice == '1':
            os.system('cls' if os.name == 'nt' else 'clear')
            view_inventory()   
        elif choice == '2':
            os.system('cls' if os.name == 'nt' else 'clear')
            add_inventory()
        elif choice == '3':
            os.system('cls' if os.name == 'nt' else 'clear')
            delete_inventory()
        elif choice == '4':
            os.system('cls' if os.name == 'nt' else 'clear')
            sale_inventory()
        elif choice == '5':
            os.system('cls' if os.name == 'nt' else 'clear')
            product_sale_performance_graph()
        elif choice == '6':
            while True:
                save_choice = input("Do you want to save the inventory data before exiting? (y/n): ").strip().lower()
                if save_choice == 'y':
                    save_inventory()
                    break
                elif save_choice == 'n':
                    break
                else:
                    print("Invalid input. Please enter 'y' for yes or 'n' for no.")
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again by entring a number from 1-6.")
            input("Press Enter to proceed...")

if __name__ == "__main__":
    preload_datasets()
    main()
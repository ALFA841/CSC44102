# GenAI Acknowledgement:
# I acknowledge the use of Claude (Claude Opus 5.5, Anthropic, https://claude.ai/)
# as a GenAI-assisted reviewer.
# It provided feedback on potential improvements.
# I reviewed the suggestion, checked the code, and tested it myself.

import core
import os
import unittest
from datetime import datetime, date
import tempfile


def temp_dataset(string):
    file = tempfile.mkdtemp()
    path = os.path.join(file, "test_product_dataset.csv")
    with open(path, "w") as dataset:
        dataset.write(string)
    return path

class Core_Testing(unittest.TestCase):
    #Here the clear-cache runs before every test to make sure the list is empty.
    def setUp(again):
        core.product_data.clear()
        core.sale_history_data.clear()

    #testing the add_product function
    def test_add_product(again):
        product = core.add_product("Trimmer",2, 65.55, "2023-03-11")

        again.assertEqual(product["Product Name"], "Trimmer")
        again.assertEqual(product["Quantity"], 2)
        again.assertEqual(product["Price"], 65.55)
        again.assertEqual(product["Date Added"], date(2023, 3, 11))
        again.assertEqual(len(core.product_data), 1)

    def test_add_product_raise_value_error_when(again):
        product = core.add_product("Trimmer",2, 65.55, "2023-03-11")
        with again.assertRaises(ValueError):
            core.add_product("",2, 65.55, "2023-03-11")
        with again.assertRaises(ValueError):
                core.add_product("Trimmer",-2, 65.55, "2023-03-11")
        with again.assertRaises(ValueError):
                core.add_product("Trimmer",2, -65.55, "2023-03-11")
        with again.assertRaises(ValueError):
                core.add_product("Trimmer",2, 65.55, "Empty")

    def test_sold_sort_function(again):
        core.add_product("Product 1", 3, 6, "2023-03-11")
        core.add_product("Product 2", 3, 6, "2023-03-11")
        core.add_product("Product NULL", 0, 6, "2023-03-11")
        product_name = [pro["Product Name"] for pro in core.product_in_stock()]
        again.assertEqual(product_name, ["Product 1", "Product 2"])

    def test_search_operation(again):
        core.add_product("Product 1", 3, 6, "2026-08-06")
        core.add_product("Product 2", 3, 6, "2026-08-07")
        located = core.product_in_stock("Product 1")
        again.assertEqual(len(located), 1)

    def test_decrement_sales_log_sales(again):
        product = core.add_product("Product 1", 3, 6, "2023-03-11")
        logs = core.sell_product(product, 3, "2023-03-12")
        again.assertIn(product, core.product_data)
        again.assertEqual(core.product_in_stock(), [])
        again.assertEqual(len(core.sale_history_data), 1)
        again.assertEqual(logs["Total Sale"], 18)

    def test_sell_product_raise_value_error_when(again):
        product = core.add_product("Trimmer",2, 65.55, "2023-03-11")
        #Flag is selling item is more than the inventory quantity
        with again.assertRaises(ValueError):
            core.sell_product(product, 5, "2023-03-11")
        #Flag if product quantity value is already zero
        with again.assertRaises(ValueError):
                core.sell_product(product, 0, "2023-03-11")
        #Flag if product sold date is before the added date
        with again.assertRaises(ValueError):
                core.sell_product(product, 1, "2023-03-10")
        again.assertEqual(product["Quantity"], 2)     

    def test_delete_product(again):
        product = core.add_product("Trimmer",2, 65.55, "2023-03-11")
        core.delete_product(product)
        again.assertEqual(core.product_data, [])

    def test_remove_product_quantity(again):
        product = core.add_product("Trimmer",7, 65.55, "2023-03-11")
        again.assertFalse(core.remove_product_quantity(product, 3))
        again.assertEqual(product["Quantity"], 4)
        again.assertTrue(core.remove_product_quantity(product, 5))
        again.assertEqual(core.product_data, [])

    def test_total_amount(again):
        core.add_product("Trimmer",2, 5, "2023-03-11")
        core.add_product("Shaver",2, 5, "2023-03-11")
        core.add_product("Fan",4, 5, "2023-03-11")
        again.assertEqual(core.total_values(), (3, 8, 40))

    def test_product_date(again):
        again.assertEqual(core.product_date("2023-03-11"), date(2023, 3, 11))
        again.assertEqual(core.product_date(""), date.today())
        with again.assertRaises(ValueError):
             core.product_date("11-03-2023")

    def test_save_reload(again):
        core.add_product("Trimmer",2, 5, "2023-03-11")
        core.add_product("Shaver",2, 5, "2023-03-11")
        core.add_product("Fan",4, 5, "2023-03-11")
        path = os.path.join(tempfile.mkdtemp(), "test_product_dataset.csv")
        core.save_product_data(path)
        core.product_data.clear()
        core.load_product_data(path)
        again.assertEqual(len(core.product_data), 3)

    def test_save_reload_empty(again):
        path = os.path.join(tempfile.mkdtemp(), "test_product_dataset.csv")
        core.save_product_data(path)
        core.load_product_data(path)
        again.assertEqual(len(core.product_data), 0)

    def test_save_reload_invalid(again):
        path = temp_dataset("Invalid data\nSample Text\n")
        with again.assertRaises(ValueError):
            core.load_product_data(path)

if __name__ == "__main__":
     unittest.main()
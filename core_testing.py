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
    def clear_cache(again):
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
        with again.assertRaises(ValueError):
            core.add_product("",2, 65.55, "2023-03-11")
        with again.assertRaises(ValueError):
                core.add_product("Trimmer",-2, 65.55, "2023-03-11")
        with again.assertRaises(ValueError):
                core.add_product("Trimmer",2, -65.55, "2023-03-11")
        with again.assertRaises(ValueError):
                core.add_product("Trimmer",2, 65.55, "Empty")

    def _sold_sort_function(again):
        core.add_product("Product 1", 3, 6, "2023-03-11")
        core.add_product("Product 2", 3, 6, "2023-03-11")
        core.add_product("Product NULL", 0, 6, "2023-03-11")
        product_name = [pro["Object"] for pro in core.product_in_stock()]
        again.assertEqual(product_name, ["Product 1", "Product 2"])




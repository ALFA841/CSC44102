import core
import os
import unittest
from datetime import datetime, date
import tempfile


def temp_dataset(string):
    file = tempfile.mkdtemp()
    path = ps.path.join(file, "test_product_dataset.csv")
    with open(path, "w") as dataset:
        dataset.write(string)
    return path
import unittest
from analytics import check_inventory_status

class TestInventory(unittest.TestCase):

    def test_input_validity(self):
        self.assertEqual(check_inventory_status(-5, 50, 100, 10), "Invalid Input")
        self.assertEqual(check_inventory_status(55, -50, 100, 10), "Invalid Input")
        self.assertEqual(check_inventory_status(55, 50, -100, 10), "Invalid Input")
        self.assertEqual(check_inventory_status(55, 50, 100, -10), "Invalid Input")
        
    def test_overstocked(self):
        self.assertEqual(check_inventory_status(100, 50, 100, 10), "OVERSTOCKED")

    def test_critical(self):
        self.assertEqual(check_inventory_status(50, 55, 100, 10), "CRITICAL")

    def test_reorder(self):
        self.assertEqual(check_inventory_status(55, 60, 100, 10), "REORDER")
        self.assertEqual(check_inventory_status(60, 60, 100, 10), "REORDER")

    def test_low_stock(self):
        self.assertEqual(check_inventory_status(60, 70, 100, 10), "LOW STOCK")

    def test_optimal(self):
        self.assertEqual(check_inventory_status(80, 70, 100, 10), "OPTIMAL")
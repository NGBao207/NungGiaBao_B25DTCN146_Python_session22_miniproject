import unittest

from enrgy import calculate_energy_financials


class TestEnergy(unittest.TestCase):

    def test_no_discount(self):

        devices = [
            {
                "id": "A",
                "location": "X",
                "old_index": 0,
                "new_index": 10000,
                "status": "Normal"
            }
        ]

        total, discount, money = (calculate_energy_financials(devices))

        self.assertEqual(total, 10000)

        self.assertEqual(discount, 0)

        self.assertEqual(money, 30000000)

    def test_discount(self):

        devices = [
            {
                "id": "A",
                "location": "X",
                "old_index": 0,
                "new_index": 60000,
                "status": "Normal"
            }
        ]

        total, discount, money = (calculate_energy_financials(devices))
        self.assertEqual(total, 60000)
        self.assertEqual(discount, 3)
        self.assertEqual(money, 174600000)

    def test_boundary(self):

        devices = [
            {
                "id": "A",
                "location": "X",
                "old_index": 0,
                "new_index": 50000,
                "status": "Normal"
            }
        ]

        total, discount, money = (calculate_energy_financials(devices))
        self.assertEqual(total, 50000)
        self.assertEqual(discount, 3)


if __name__ == "__main__":
    unittest.main()
import unittest
from Lessons.computer_functions import validate_computer

class TestValidateComputer(unittest.TestCase):
    def setUp(self):
        self.computer = {
            "brand": "Gaming PC",
            "ram": 64,
            "storage": 2000
        }

    def test_valid_computer(self):
        self.assertTrue(validate_computer(self.computer))
    
    def test_negative_ram(self):
        self.computer["ram"] = -64
        with self.assertRaises(ValueError):
            validate_computer(self.computer)

    def test_negative_storage(self):
        self.computer["storage"] = -2000
        with self.assertRaises(ValueError):
            validate_computer(self.computer)

    def test_empty_brand(self):
        self.computer["brand"] = "   "
        with self.assertRaises(ValueError):
            validate_computer(self.computer)

    def test_ram_string(self):
        self.computer["ram"] = "64"
        with self.assertRaises(TypeError):
            validate_computer(self.computer)

    def test_missing_storage(self):
        del self.computer["storage"]
        with self.assertRaises(ValueError):
            validate_computer(self.computer)

    def test_invalid_input_type(self):
        computer = "Gaming PC"
        with self.assertRaises(TypeError):
            validate_computer(computer)

    def test_storage_string(self):
        self.computer["storage"] = "2000"
        with self.assertRaises(TypeError):
            validate_computer(self.computer)

if __name__== "__main__":
    unittest.main()

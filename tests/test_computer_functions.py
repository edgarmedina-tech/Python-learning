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
        self.assertFalse(validate_computer(self.computer))

    def test_negative_storage(self):
        self.computer["storage"] = -2000
        self.assertFalse(validate_computer(self.computer))

    def test_empty_brand(self):
        self.computer["brand"] = "   "
        self.assertFalse(validate_computer(self.computer))

    def test_ram_string(self):
        self.computer["ram"] = "64"
        self.assertFalse(validate_computer(self.computer))

    def test_missing_storage(self):
        del self.computer["storage"]
        self.assertFalse(validate_computer(self.computer))

    def test_invalid_input_type(self):
        computer = "Gaming PC"
        self.assertFalse(validate_computer(computer))

if __name__== "__main__":
    unittest.main()
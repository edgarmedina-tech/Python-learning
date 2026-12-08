import unittest
from Lessons.computer_functions import validate_computer

class TestValidateComputer(unittest.TestCase):

    def test_valid_computer(self):
        computer = {
            "brand": "Gaming PC",
            "ram": 64,
            "storage": 2000
        }

        self.assertTrue(validate_computer(computer))

if __name__== "__main__":
    unittest.main()
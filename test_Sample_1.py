import unittest
from unittest.mock import patch
from io import StringIO

class TestSample1(unittest.TestCase):

    @patch('builtins.input', side_effect=['3', '5'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_sum(self, mock_stdout, mock_input):
        # Simulate the input and capture the output
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        sum_result = num1 + num2
        print(f"Sum: {sum_result}")

        # Check the output
        self.assertEqual(mock_stdout.getvalue().strip(), "Sum: 8.0")

if __name__ == '__main__':
    unittest.main()
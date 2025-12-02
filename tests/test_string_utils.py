"""
Tests for string_utils module
"""

import unittest
from src.string_utils import process_text, combine_strings


class TestStringUtils(unittest.TestCase):
    
    def test_process_text_with_str_and_float(self):
        """Test process_text function with string and float parameters"""
        result = process_text("Hi", 3.0)
        self.assertEqual(result, "HiHiHi")
        self.assertIsInstance(result, str)
    
    def test_process_text_with_zero_count(self):
        """Test process_text with zero count"""
        result = process_text("Test", 0.0)
        self.assertEqual(result, "")
    
    def test_process_text_with_empty_string(self):
        """Test process_text with empty string"""
        result = process_text("", 5.0)
        self.assertEqual(result, "")
    
    def test_combine_strings(self):
        """Test combine_strings function"""
        result = combine_strings("Hello", "World")
        self.assertEqual(result, "Hello-World")
        self.assertIsInstance(result, str)
    
    def test_combine_strings_with_empty(self):
        """Test combine_strings with empty strings"""
        result = combine_strings("", "")
        self.assertEqual(result, "-")


if __name__ == '__main__':
    unittest.main()


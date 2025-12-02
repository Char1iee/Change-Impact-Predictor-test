"""
Tests for math_utils module
"""

import unittest
from src.math_utils import foo, bar, baz


class TestMathUtils(unittest.TestCase):
    
    def test_foo_with_int_and_int(self):
        """Test foo function with int and int parameters"""
        result = foo(5, 3)
        self.assertEqual(result, 8)
        self.assertIsInstance(result, int)
    
    def test_foo_with_zero(self):
        """Test foo function with zero values"""
        result = foo(0, 0)
        self.assertEqual(result, 0)
    
    def test_foo_with_negative(self):
        """Test foo function with negative values"""
        result = foo(-5, -2)
        self.assertEqual(result, -7)
    
    def test_bar_with_str_and_str(self):
        """Test bar function with string and string parameters"""
        result = bar("Hello", "World")
        self.assertEqual(result, "HelloWorld")
        self.assertIsInstance(result, str)
    
    def test_bar_with_empty_string(self):
        """Test bar function with empty string"""
        result = bar("", "test")
        self.assertEqual(result, "test")
    
    def test_baz_with_int_and_float(self):
        """Test baz function with int and float parameters"""
        result = baz(2, 3.0)
        self.assertEqual(result, 6.0)
        self.assertIsInstance(result, float)
    
    def test_baz_with_zero(self):
        """Test baz function with zero"""
        result = baz(0, 5.0)
        self.assertEqual(result, 0.0)


if __name__ == '__main__':
    unittest.main()


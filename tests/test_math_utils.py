"""
Tests for math_utils module
"""

import unittest
from src.math_utils import foo, bar, baz


class TestMathUtils(unittest.TestCase):
    
    def test_foo_with_int_and_float(self):
        """Test foo function with int and float parameters"""
        result = foo(5, 3.5)
        self.assertEqual(result, 8.5)
        self.assertIsInstance(result, float)
    
    def test_foo_with_zero(self):
        """Test foo function with zero values"""
        result = foo(0, 0.0)
        self.assertEqual(result, 0.0)
    
    def test_foo_with_negative(self):
        """Test foo function with negative values"""
        result = foo(-5, -2.5)
        self.assertEqual(result, -7.5)
    
    def test_bar_with_str_and_int(self):
        """Test bar function with string and int parameters"""
        result = bar("Hello", 42)
        self.assertEqual(result, "Hello42")
        self.assertIsInstance(result, str)
    
    def test_bar_with_empty_string(self):
        """Test bar function with empty string"""
        result = bar("", 10)
        self.assertEqual(result, "10")
    
    def test_baz_with_floats(self):
        """Test baz function with float parameters"""
        result = baz(2.5, 3.0)
        self.assertEqual(result, 7.5)
        self.assertIsInstance(result, float)
    
    def test_baz_with_zero(self):
        """Test baz function with zero"""
        result = baz(0.0, 5.0)
        self.assertEqual(result, 0.0)


if __name__ == '__main__':
    unittest.main()


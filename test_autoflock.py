# test_autoflock.py
"""
Tests for AutoFlock module.
"""

import unittest
from autoflock import AutoFlock

class TestAutoFlock(unittest.TestCase):
    """Test cases for AutoFlock class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AutoFlock()
        self.assertIsInstance(instance, AutoFlock)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AutoFlock()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

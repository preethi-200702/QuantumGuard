
import sys
import os
import unittest

# Add the src folder to Python's import path
sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "src")
    )
)

from quantum_random import generate_quantum_bits

class TestQuantumRandom(unittest.TestCase):

    def test_correct_number_of_bits(self):
        bits, counts = generate_quantum_bits(1000)

        self.assertEqual(len(bits), 1000)

    def test_only_binary_values(self):
        bits, counts = generate_quantum_bits(100)

        self.assertTrue(all(bit in "01" for bit in bits))

    def test_counts_are_correct(self):
        bits, counts = generate_quantum_bits(100)

        self.assertEqual(counts["0"], bits.count("0"))
        self.assertEqual(counts["1"], bits.count("1"))

    def test_invalid_zero_input(self):
        with self.assertRaises(ValueError):
            generate_quantum_bits(0)

    def test_invalid_negative_input(self):
        with self.assertRaises(ValueError):
            generate_quantum_bits(-10)

if __name__ == "__main__":
    unittest.main()
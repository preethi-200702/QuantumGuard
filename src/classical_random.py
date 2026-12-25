
import random

def generate_classical_bits(number_of_bits=1000):
    """
    Generate random bits using Python's
    classical random number generator.
    """

    if number_of_bits <= 0:
        raise ValueError("Number of bits must be positive.")

    bits = "".join(
        random.choice("01")
        for _ in range(number_of_bits)
    )

    counts = {
        "0": bits.count("0"),
        "1": bits.count("1")
    }

    return bits, counts

if __name__ == "__main__":
    bits, counts = generate_classical_bits(1000)

    print("QUANTUMGUARD - CLASSICAL RANDOM NUMBER GENERATOR")
    print("-" * 50)
    print("Total bits generated:", len(bits))
    print("Number of zeros:", counts["0"])
    print("Number of ones:", counts["1"])
    print("First 50 generated bits:", bits[:50])
from src.noise_simulation import generate_noisy_quantum_bits

def von_neumann_debias(bits):
    """
    Reduce bias using Von Neumann's debiasing method.

    01 -> 0
    10 -> 1
    00 -> discarded
    11 -> discarded
    """

    if not bits or any(bit not in "01" for bit in bits):
        raise ValueError("Input must contain only 0s and 1s.")

    unbiased_bits = []

    # Process bits in pairs
    for index in range(0, len(bits) - 1, 2):

        pair = bits[index:index + 2]

        if pair == "01":
            unbiased_bits.append("0")

        elif pair == "10":
            unbiased_bits.append("1")

        # 00 and 11 are discarded

    return "".join(unbiased_bits)

if __name__ == "__main__":

    # Generate noisy quantum bits
    original_bits, original_counts = generate_noisy_quantum_bits(1000)

    # Apply Von Neumann debiasing
    processed_bits = von_neumann_debias(original_bits)

    print("QUANTUMGUARD - VON NEUMANN DEBIASING")
    print("-" * 45)

    print("\nBEFORE DEBIASING")
    print("Total bits:", len(original_bits))
    print("Zeros:", original_counts["0"])
    print("Ones:", original_counts["1"])

    print("\nAFTER DEBIASING")
    print("Total bits:", len(processed_bits))
    print("Zeros:", processed_bits.count("0"))
    print("Ones:", processed_bits.count("1"))

    print("\nFirst 50 processed bits:")
    print(processed_bits[:50])

import matplotlib.pyplot as plt

from randomness_statistics import calculate_entropy
from post_processing import von_neumann_debias
from noise_simulation import generate_noisy_quantum_bits
from quantum_random import generate_quantum_bits
from classical_random import generate_classical_bits

def visualize_randomness():

    # Generate 1000 bits from both generators
    quantum_bits, quantum_counts = generate_quantum_bits(1000)

    classical_bits, classical_counts = generate_classical_bits(1000)
    noisy_bits, noisy_counts = generate_noisy_quantum_bits(1000)

    # Prepare graph data
    categories = ["Zeros", "Ones"]

    quantum_values = [
        quantum_counts["0"],
        quantum_counts["1"]
    ]

    classical_values = [
        classical_counts["0"],
        classical_counts["1"]
    ]


        # Apply Von Neumann debiasing
    processed_bits = von_neumann_debias(noisy_bits)

    before_values = [
        noisy_bits.count("0"),
        noisy_bits.count("1")
    ]

    after_values = [
        processed_bits.count("0"),
        processed_bits.count("1")
    ]


        # Calculate entropy for all four sequences
    entropy_values = [
        calculate_entropy(quantum_bits),
        calculate_entropy(classical_bits),
        calculate_entropy(noisy_bits),
        calculate_entropy(processed_bits)
    ]

    labels = [
        "Quantum",
        "Classical",
        "Noisy Quantum",
        "Debiased"
    ]

    # Create comparison chart
    x = range(len(categories))
    width = 0.35

    plt.figure(figsize=(9, 5))

    plt.bar(
        [i - width / 2 for i in x],
        quantum_values,
        width,
        label="Quantum"
    )

    plt.bar(
        [i + width / 2 for i in x],
        classical_values,
        width,
        label="Classical"
    )

    plt.title("Quantum vs Classical Randomness")
    plt.xlabel("Bit Type")
    plt.ylabel("Number of Bits")

    plt.xticks(list(x), categories)
    plt.legend()
    plt.grid(axis="y", alpha=0.3)


        # Ideal Quantum vs Noisy Quantum comparison
    plt.figure(figsize=(9, 5))

    noisy_values = [
        noisy_counts["0"],
        noisy_counts["1"]
    ]

    plt.bar(
        categories,
        quantum_values,
        label="Ideal Quantum"
    )

    plt.bar(
        categories,
        noisy_values,
        label="Noisy Quantum",
        alpha=0.7
    )

    plt.title("Ideal Quantum vs Noisy Quantum")
    plt.xlabel("Bit Type")
    plt.ylabel("Number of Bits")
    plt.legend()
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig("results/ideal_vs_noisy.png")
    plt.show()

        # Before vs After Debiasing
    plt.figure(figsize=(9, 5))

    positions = range(2)
    width = 0.35

    plt.bar(
        [i - width / 2 for i in positions],
        before_values,
        width,
        label="Before Debiasing"
    )

    plt.bar(
        [i + width / 2 for i in positions],
        after_values,
        width,
        label="After Debiasing"
    )

    plt.title("Von Neumann Debiasing Comparison")
    plt.xlabel("Bit Type")
    plt.ylabel("Number of Bits")
    plt.xticks(list(positions), categories)
    plt.legend()
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig("results/debiasing_comparison.png")
    plt.show()


        # Entropy Comparison
    plt.figure(figsize=(9, 5))

    plt.bar(labels, entropy_values)

    plt.title("Randomness Entropy Comparison")
    plt.xlabel("Random Bit Generator")
    plt.ylabel("Shannon Entropy (bits)")
    plt.ylim(0, 1.1)

    plt.grid(axis="y", alpha=0.3)

    for index, value in enumerate(entropy_values):
        plt.text(
            index,
            value + 0.02,
            f"{value:.4f}",
            ha="center"
        )

    plt.tight_layout()
    plt.savefig("results/entropy_comparison.png")
    plt.show()

    plt.tight_layout()

    plt.savefig("results/quantum_vs_classical.png")

    plt.show()

if __name__ == "__main__":
    visualize_randomness()
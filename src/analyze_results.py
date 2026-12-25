
from quantum_random import generate_quantum_bits
from classical_random import generate_classical_bits
from randomness_statistics import analyze_random_bits

def run_experiment():
    quantum_bits, _ = generate_quantum_bits(1000)
    classical_bits, _ = generate_classical_bits(1000)

    for title, bits in [
        ("QUANTUM", quantum_bits),
        ("CLASSICAL", classical_bits)
    ]:
        results = analyze_random_bits(bits)

        print(f"\n{title} RESULTS")
        print("-" * 35)
        print("Entropy:", round(results["entropy"], 5))
        print("Chi-square p-value:", round(results["chi_p_value"], 5))
        print("Runs:", results["runs"])
        print("Runs p-value:", round(results["runs_p_value"], 5))

if __name__ == "__main__":
    print("QUANTUMGUARD - REPEATED STATISTICAL ANALYSIS")
    run_experiment()
    run_experiment()
    run_experiment()
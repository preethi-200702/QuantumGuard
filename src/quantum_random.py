
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator


def generate_quantum_bits(number_of_bits=1000):
    """
    Generate random bits using a Hadamard gate
    and the Qiskit Aer quantum simulator.
    """

    if number_of_bits <= 0:
        raise ValueError("Number of bits must be positive.")

    # Create one qubit and one classical bit
    circuit = QuantumCircuit(1, 1)

    # Create an equal superposition
    circuit.h(0)

    # Measure the qubit
    circuit.measure(0, 0)

    # Execute the circuit once per bit
    simulator = AerSimulator()
    compiled_circuit = transpile(circuit, simulator)

    job = simulator.run(
        compiled_circuit,
        shots=number_of_bits,
        memory=True
    )

    result = job.result()

    # Retrieve individual measurement results in shot order
    bit_list = result.get_memory()

    # Join results into one bit string
    bit_string = "".join(bit_list)

    # Count zeros and ones
    counts = {
        "0": bit_string.count("0"),
        "1": bit_string.count("1")
    }

    return bit_string, counts


if __name__ == "__main__":
    bits, counts = generate_quantum_bits(1000)

    print("QUANTUMGUARD - QUANTUM RANDOM NUMBER GENERATOR")
    print("-" * 45)
    print("Total bits generated:", len(bits))
    print("Number of zeros:", counts["0"])
    print("Number of ones:", counts["1"])
    print("First 50 generated bits:", bits[:50])

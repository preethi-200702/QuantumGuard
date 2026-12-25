
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, amplitude_damping_error

def generate_noisy_quantum_bits(
    number_of_bits=1000,
    damping_probability=0.2
):
    """
    Generate quantum bits using a simulator
    with amplitude damping noise.
    """

    if number_of_bits <= 0:
        raise ValueError("Number of bits must be positive.")

    if not 0 <= damping_probability <= 1:
        raise ValueError("Damping probability must be between 0 and 1.")

    # Create a quantum noise model
    noise_model = NoiseModel()

    # Add amplitude damping error after the Hadamard gate
    damping_error = amplitude_damping_error(damping_probability)

    noise_model.add_all_qubit_quantum_error(
        damping_error,
        ["h"]
    )

    # Create a noisy quantum simulator
    simulator = AerSimulator(noise_model=noise_model)

    # Create the quantum circuit
    circuit = QuantumCircuit(1, 1)

    # Create equal superposition
    circuit.h(0)

    # Measure the qubit
    circuit.measure(0, 0)

    # Compile and execute
    compiled_circuit = transpile(circuit, simulator)

    result = simulator.run(
        compiled_circuit,
        shots=number_of_bits,
        memory=True
    ).result()

    # Retrieve generated bits
    bit_list = result.get_memory()
    bit_string = "".join(bit_list)

    counts = {
        "0": bit_string.count("0"),
        "1": bit_string.count("1")
    }

    return bit_string, counts

if __name__ == "__main__":
    bits, counts = generate_noisy_quantum_bits(1000)

    print("QUANTUMGUARD - NOISY QUANTUM SIMULATION")
    print("-" * 45)
    print("Total bits generated:", len(bits))
    print("Number of zeros:", counts["0"])
    print("Number of ones:", counts["1"])
    print("First 50 generated bits:", bits[:50])
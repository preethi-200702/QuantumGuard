
# ⚛️ QuantumGuard
### Quantum Randomness & Security Testing System

QuantumGuard is an educational quantum computing project that explores quantum random bit generation, compares quantum and classical randomness, simulates quantum noise, and applies statistical testing and bias reduction techniques.

## 🎯 Project Objectives

- Generate random binary sequences using Qiskit.
- Compare quantum-simulator output with classical random output.
- Simulate amplitude damping noise.
- Apply the Von Neumann debiasing algorithm.
- Evaluate randomness using statistical tests.
- Visualize and explore results through an interactive Streamlit dashboard.

## ✨ Features

### 1. Quantum Random Bit Generator
Uses a Hadamard gate and quantum measurement to generate binary sequences using the Qiskit Aer simulator.

### 2. Classical Random Bit Generator
Generates binary sequences using Python's random module for comparison.

### 3. Quantum Noise Simulation
Uses amplitude damping noise to demonstrate how simulated noise can affect measurement probabilities.

### 4. Von Neumann Bias Reduction
Reduces bias by processing bit pairs:
- 00 and 11 are discarded.
- 01 becomes 0.
- 10 becomes 1.

### 5. Statistical Analysis
Evaluates generated sequences using:
- Shannon Entropy
- Chi-Square Test
- Runs Test

### 6. Interactive Dashboard
Provides an interactive interface built with Streamlit, including bit generation, statistical results and visualizations.

## 🛠️ Technologies Used

- Python
- Qiskit
- Qiskit Aer
- NumPy
- SciPy
- Matplotlib
- Pandas
- Streamlit
- Plotly

## 📁 Project Structure

```text
QuantumGuard/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── src/
│   ├── quantum_random.py
│   ├── classical_random.py
│   ├── randomness_statistics.py
│   ├── noise_simulation.py
│   ├── post_processing.py
│   ├── analyze_results.py
│   └── visualize_results.py
├── tests/
│   └── test_quantum_random.py
├── results/
└── screenshots/
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/preethi-200702/QuantumGuard
cd QuantumGuard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 🧪 Run Tests

```bash
python -m unittest discover -s tests -v
```

## 📊 Results and Visualizations

The project generates visual comparisons covering:

- Quantum versus classical bit distribution.
- Ideal versus noisy quantum output.
- Before and after Von Neumann debiasing.
- Shannon entropy comparison.

Generated result images are stored in the `results/` directory.

## 🧠 Quantum Computing Concepts

- Qubits
- Hadamard gate
- Superposition
- Quantum measurement
- Quantum noise
- Amplitude damping
- Quantum circuit simulation

## ⚠️ Important Scientific Limitation

QuantumGuard currently uses the Qiskit Aer simulator. It demonstrates quantum circuit behavior and measurement probabilities but does not obtain physical quantum entropy from a real quantum device.

Statistical tests provide useful diagnostics but cannot prove that a sequence is truly random or cryptographically secure. Python's `random` module is used only as a classical comparison.

## 🎓 Project Purpose

Developed as an educational quantum computing project to explore quantum randomness, simulation, statistical testing and data visualization.

## 👩‍💻 Author

**Preethi E**

B.E. Computer Science and Engineering

## 📜 Acknowledgements

- IBM Quantum and Qiskit documentation
- Python documentation
- SciPy and Streamlit documentation

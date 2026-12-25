
import streamlit as st
from src.randomness_statistics import analyze_random_bits
from src.post_processing import von_neumann_debias
from src.noise_simulation import generate_noisy_quantum_bits
from src.quantum_random import generate_quantum_bits
from src.classical_random import generate_classical_bits

# Page configuration
st.set_page_config(
    page_title="QuantumGuard",
    page_icon="⚛️",
    layout="wide"
)

# Dashboard title
st.title("⚛️ QuantumGuard")
st.subheader("Quantum Randomness & Security Testing System")

st.markdown("""
Welcome to **QuantumGuard**!

This application explores quantum randomness through
quantum simulation, classical comparison, noise testing,
statistical analysis, and bias reduction.
""")

st.divider()

# Sidebar
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a section",
    [
        "Home",
        "Quantum Random Generator",
        "Classical Random Generator",
        "Noise Simulation",
        "Bias Reduction",
        "Statistical Analysis"
    ]
)

# Home page
if page == "Home":

    st.header("Welcome to QuantumGuard")

    st.write(
        "QuantumGuard is an educational project that "
        "demonstrates quantum random bit generation "
        "and statistical randomness testing."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Technology", "Qiskit")

    with col2:
        st.metric("Language", "Python")

    with col3:
        st.metric("Dashboard", "Streamlit")

    st.info(
        "This project uses a quantum simulator. "
        "It does not claim to generate physical quantum "
        "entropy from real quantum hardware."
    )


    # Quantum Random Generator page
elif page == "Quantum Random Generator":

    st.header("Quantum Random Bit Generator")

    st.write(
        "Generate random binary bits using a Hadamard "
        "gate and quantum measurement."
    )

    number_of_bits = st.slider(
        "Select number of bits",
        min_value=100,
        max_value=5000,
        value=1000,
        step=100
    )

    if st.button("Generate Quantum Bits"):

        with st.spinner("Generating quantum bits..."):

            bits, counts = generate_quantum_bits(number_of_bits)

        st.success("Quantum bits generated successfully!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Bits", len(bits))
        col2.metric("Zeros", counts["0"])
        col3.metric("Ones", counts["1"])

        st.subheader("Generated Bit Sequence")

        st.code(bits[:200])

        st.caption("Showing the first 200 bits.")

        st.subheader("Bit Distribution")

        st.bar_chart({
            "Count": {
                "Zeros": counts["0"],
                "Ones": counts["1"]
            }
        })


# Classical Random Generator page
elif page == "Classical Random Generator":

    st.header("Classical Random Bit Generator")

    st.write(
        "Generate random binary bits using Python's "
        "classical random module."
    )

    number_of_bits = st.slider(
        "Select number of bits",
        min_value=100,
        max_value=5000,
        value=1000,
        step=100,
        key="classical_bits"
    )

    if st.button("Generate Classical Bits"):

        with st.spinner("Generating classical bits..."):

            bits, counts = generate_classical_bits(number_of_bits)

        st.success("Classical bits generated successfully!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Bits", len(bits))
        col2.metric("Zeros", counts["0"])
        col3.metric("Ones", counts["1"])

        st.subheader("Generated Bit Sequence")

        st.code(bits[:200])

        st.caption("Showing the first 200 bits.")

        st.subheader("Bit Distribution")

        st.bar_chart({
            "Count": {
                "Zeros": counts["0"],
                "Ones": counts["1"]
            }
        })
# Noise Simulation page
elif page == "Noise Simulation":

    st.header("Quantum Noise Simulation")

    st.write(
        "Observe how amplitude damping noise affects "
        "quantum-generated random bits."
    )

    number_of_bits = st.slider(
        "Select number of bits",
        min_value=100,
        max_value=5000,
        value=1000,
        step=100,
        key="noisy_bits"
    )

    damping_probability = st.slider(
        "Amplitude Damping Probability",
        min_value=0.0,
        max_value=1.0,
        value=0.2,
        step=0.05
    )

    if st.button("Run Noise Simulation"):

        with st.spinner("Simulating quantum noise..."):

            bits, counts = generate_noisy_quantum_bits(
                number_of_bits,
                damping_probability
            )

        st.success("Noise simulation completed!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Bits", len(bits))
        col2.metric("Zeros", counts["0"])
        col3.metric("Ones", counts["1"])

        st.subheader("Noisy Bit Sequence")

        st.code(bits[:200])

        st.caption("Showing the first 200 bits.")

        st.subheader("Noisy Bit Distribution")

        st.bar_chart({
            "Count": {
                "Zeros": counts["0"],
                "Ones": counts["1"]
            }
        })

        st.info(
            "Amplitude damping introduces simulated energy "
            "loss, which can increase the probability of "
            "measuring zero."
        )


# Bias Reduction page
elif page == "Bias Reduction":

    st.header("Von Neumann Bias Reduction")

    st.write(
        "Reduce bias in noisy quantum bit sequences "
        "using the Von Neumann debiasing algorithm."
    )

    number_of_bits = st.slider(
        "Select number of bits",
        min_value=100,
        max_value=5000,
        value=1000,
        step=100,
        key="debias_bits"
    )

    damping_probability = st.slider(
        "Amplitude Damping Probability",
        min_value=0.0,
        max_value=1.0,
        value=0.2,
        step=0.05,
        key="debias_noise"
    )

    if st.button("Generate and Debias Bits"):

        with st.spinner("Generating and processing bits..."):

            original_bits, original_counts = generate_noisy_quantum_bits(
                number_of_bits,
                damping_probability
            )

            processed_bits = von_neumann_debias(original_bits)

        st.success("Debiasing completed successfully!")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Before Debiasing")
            st.metric("Total Bits", len(original_bits))
            st.metric("Zeros", original_counts["0"])
            st.metric("Ones", original_counts["1"])

        with col2:
            st.subheader("After Debiasing")
            st.metric("Total Bits", len(processed_bits))
            st.metric("Zeros", processed_bits.count("0"))
            st.metric("Ones", processed_bits.count("1"))

        st.subheader("Bit Distribution Comparison")

        st.bar_chart({
            "Before": {
                "Zeros": original_counts["0"],
                "Ones": original_counts["1"]
            },
            "After": {
                "Zeros": processed_bits.count("0"),
                "Ones": processed_bits.count("1")
            }
        })

        st.subheader("Processed Bit Sequence")
        st.code(processed_bits[:200])

        st.caption("Showing the first 200 processed bits.")

        st.info(
            "Von Neumann debiasing discards 00 and 11 pairs "
            "and converts 01 to 0 and 10 to 1."
        )



# Statistical Analysis page
elif page == "Statistical Analysis":

    st.header("Randomness Statistical Analysis")

    st.write(
        "Evaluate generated bit sequences using "
        "Shannon entropy, Chi-Square and Runs tests."
    )

    selected_type = st.selectbox(
        "Choose a bit generator",
        [
            "Quantum",
            "Classical",
            "Noisy Quantum",
            "Debiased Quantum"
        ]
    )

    number_of_bits = st.slider(
        "Select number of bits",
        min_value=100,
        max_value=5000,
        value=1000,
        step=100,
        key="analysis_bits"
    )

    damping_probability = 0.2

    if selected_type in ["Noisy Quantum", "Debiased Quantum"]:

        damping_probability = st.slider(
            "Amplitude Damping Probability",
            min_value=0.0,
            max_value=1.0,
            value=0.2,
            step=0.05,
            key="analysis_noise"
        )

    if st.button("Run Statistical Analysis"):

        with st.spinner("Analyzing randomness..."):

            if selected_type == "Quantum":
                bits, _ = generate_quantum_bits(number_of_bits)

            elif selected_type == "Classical":
                bits, _ = generate_classical_bits(number_of_bits)

            else:
                bits, _ = generate_noisy_quantum_bits(
                    number_of_bits,
                    damping_probability
                )

                if selected_type == "Debiased Quantum":
                    bits = von_neumann_debias(bits)

            results = analyze_random_bits(bits)

        st.success("Statistical analysis completed!")

        st.subheader("Analysis Summary")

        st.metric("Generator", selected_type)
        st.metric("Total Analyzed Bits", len(bits))

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Shannon Entropy",
                f"{results['entropy']:.5f}"
            )

        with col2:
            st.metric(
                "Chi-Square p-value",
                f"{results['chi_p_value']:.5f}"
            )

        with col3:
            st.metric(
                "Runs Test p-value",
                f"{results['runs_p_value']:.5f}"
            )

        st.subheader("Detailed Statistical Results")

        st.write(
            "**Chi-Square Statistic:**",
            round(results["chi_square"], 5)
        )

        st.write(
            "**Number of Runs:**",
            results["runs"]
        )

        st.write(
            "**Runs Test Z-score:**",
            round(results["runs_z_score"], 5)
        )

        st.subheader("Entropy Interpretation")

        if results["entropy"] > 0.95:
            st.success(
                "The bit distribution has high Shannon entropy."
            )
        else:
            st.warning(
                "The bit distribution has lower Shannon entropy."
            )

        st.subheader("Statistical Test Interpretation")

        if results["chi_p_value"] < 0.05:
            st.warning(
                "Chi-Square test: Evidence against a balanced "
                "50:50 bit distribution at the 5% significance level."
            )
        else:
            st.success(
                "Chi-Square test: No significant evidence against "
                "a balanced 50:50 bit distribution."
            )

        if results["runs_p_value"] < 0.05:
            st.warning(
                "Runs test: Evidence of an unusual run pattern "
                "at the 5% significance level."
            )
        else:
            st.success(
                "Runs test: No significant evidence of an unusual "
                "run pattern."
            )

        st.info(
            "A high entropy or a non-significant statistical test "
            "does not prove that a sequence is truly random or secure. "
            "These are basic statistical checks, not a complete "
            "cryptographic randomness certification."
        )

        st.subheader("Generated Bit Sequence")
        st.code(bits[:200])
        st.caption("Showing the first 200 analyzed bits.")

st.divider()

st.caption("QuantumGuard | Educational Quantum Computing Project")

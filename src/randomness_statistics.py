
import math
from scipy.stats import chisquare, norm


def calculate_entropy(bits):
    """Calculate Shannon entropy per bit."""

    if not bits or any(bit not in "01" for bit in bits):
        raise ValueError("Input must contain only 0s and 1s.")

    total = len(bits)
    probabilities = [
        bits.count("0") / total,
        bits.count("1") / total
    ]

    entropy = 0

    for probability in probabilities:
        if probability > 0:
            entropy -= probability * math.log2(probability)

    return entropy


def chi_square_test(bits):
    """Test whether zeros and ones follow a 50:50 distribution."""

    if not bits or any(bit not in "01" for bit in bits):
        raise ValueError("Input must contain only 0s and 1s.")

    zeros = bits.count("0")
    ones = bits.count("1")

    statistic, p_value = chisquare(
        [zeros, ones],
        f_exp=[len(bits) / 2, len(bits) / 2]
    )

    return statistic, p_value


def runs_test(bits):
    """Perform a simple Wald-Wolfowitz runs test."""

    if len(bits) < 2 or any(bit not in "01" for bit in bits):
        raise ValueError("Provide at least two binary bits.")

    n0 = bits.count("0")
    n1 = bits.count("1")

    if n0 == 0 or n1 == 0:
        return 0, 0.0, 0.0

    runs = 1

    for index in range(1, len(bits)):
        if bits[index] != bits[index - 1]:
            runs += 1

    total = n0 + n1

    expected_runs = 1 + (2 * n0 * n1) / total

    variance = (
        2 * n0 * n1 * (2 * n0 * n1 - total)
        / (total**2 * (total - 1))
    )

    z_score = (runs - expected_runs) / math.sqrt(variance)
    p_value = 2 * norm.sf(abs(z_score))

    return runs, z_score, p_value


def analyze_random_bits(bits):
    """Run all statistical tests."""

    entropy = calculate_entropy(bits)
    chi_stat, chi_p = chi_square_test(bits)
    runs, runs_z, runs_p = runs_test(bits)

    return {
        "entropy": entropy,
        "chi_square": chi_stat,
        "chi_p_value": chi_p,
        "runs": runs,
        "runs_z_score": runs_z,
        "runs_p_value": runs_p
    }

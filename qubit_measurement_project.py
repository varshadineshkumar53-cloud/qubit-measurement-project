"""
Project 4: Representing Qubit States & Measurement Basics
Author: Varshaa D
Purpose: Demonstrate basis states, superposition, probabilities, and measurement collapse.

Install once:
    pip install qiskit qiskit-aer numpy matplotlib

Run:
    python qubit_measurement_project.py
"""

import os
import numpy as np
import matplotlib.pyplot as plt

from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator

OUTPUT_DIR = "results"
SHOTS = 2000
os.makedirs(OUTPUT_DIR, exist_ok=True)

simulator = AerSimulator()

def show_state(label, circuit):
    """Print the statevector and its measurement probabilities."""
    state = Statevector.from_instruction(circuit)
    probabilities = state.probabilities_dict()
    print(f"\n{label}")
    print("Statevector:", np.round(state.data, 3))
    print("Probabilities:", {k: round(float(v), 3) for k, v in probabilities.items()})
    return probabilities

def run_measurement(circuit, label, filename):
    """Run a measured circuit and save a histogram."""
    measured = circuit.copy()
    measured.measure_all()
    compiled = transpile(measured, simulator)
    result = simulator.run(compiled, shots=SHOTS).result()
    counts = result.get_counts()

    print(f"\n{label} ({SHOTS} shots)")
    print("Counts:", counts)

    labels = list(counts.keys())
    values = [counts[k] for k in labels]
    plt.figure(figsize=(6, 4))
    plt.bar(labels, values)
    plt.title(label)
    plt.xlabel("Measurement outcome")
    plt.ylabel("Number of shots")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, filename), dpi=160)
    plt.close()
    return counts

# EXPERIMENT 1: Basis state |0>
zero = QuantumCircuit(1)
p0 = show_state("EXPERIMENT 1: Initial |0> state", zero)
run_measurement(zero, "Experiment 1 - Measuring |0>", "01_basis_zero.png")

# EXPERIMENT 2: X gate changes |0> into |1>
one = QuantumCircuit(1)
one.x(0)
p1 = show_state("EXPERIMENT 2: X gate creates |1>", one)
run_measurement(one, "Experiment 2 - Measuring |1>", "02_basis_one.png")

# EXPERIMENT 3: Hadamard gate creates equal superposition
superposition = QuantumCircuit(1)
superposition.h(0)
p_super = show_state("EXPERIMENT 3: H|0> creates superposition", superposition)
run_measurement(superposition, "Experiment 3 - Equal superposition", "03_superposition.png")

# EXPERIMENT 4: Measure the same qubit twice, without preparing it again.
# The first measurement collapses the qubit; the second reads the collapsed state.
twice = QuantumCircuit(1, 2)
twice.h(0)
twice.measure(0, 0)
twice.measure(0, 1)
compiled = transpile(twice, simulator)
result = simulator.run(compiled, shots=SHOTS).result()
collapse_counts = result.get_counts()
print(f"\nEXPERIMENT 4: Two measurements without re-preparation ({SHOTS} shots)")
print("Counts (two classical bits):", collapse_counts)
print("The two recorded bits should match in every shot.")

# EXPERIMENT 5: Re-apply H between measurements.
# This prepares a fresh equal superposition before the second measurement.
reprepare = QuantumCircuit(1, 2)
reprepare.h(0)
reprepare.measure(0, 0)
reprepare.h(0)
reprepare.measure(0, 1)
compiled = transpile(reprepare, simulator)
result = simulator.run(compiled, shots=SHOTS).result()
reprepare_counts = result.get_counts()
print(f"\nEXPERIMENT 5: H applied again between measurements ({SHOTS} shots)")
print("Counts (two classical bits):", reprepare_counts)
print("The second recorded bit can differ because H prepares a new superposition.")

# Compare theoretical probabilities for |0>, |1>, and H|0>.
names = ["|0>", "|1>", "H|0>"]
prob0 = [float(p0.get("0", 0)), float(p1.get("0", 0)), float(p_super.get("0", 0))]
prob1 = [float(p0.get("1", 0)), float(p1.get("1", 0)), float(p_super.get("1", 0))]

x = np.arange(len(names))
width = 0.35
plt.figure(figsize=(7, 4))
plt.bar(x - width/2, prob0, width, label="P(0)")
plt.bar(x + width/2, prob1, width, label="P(1)")
plt.xticks(x, names)
plt.ylim(0, 1.05)
plt.ylabel("Theoretical probability")
plt.title("Measurement probabilities from state amplitudes")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "04_probability_comparison.png"), dpi=160)
plt.close()

# Save readable circuit diagrams as text files.
circuits = {
    "circuit_01_zero.txt": zero,
    "circuit_02_one.txt": one,
    "circuit_03_superposition.txt": superposition,
    "circuit_04_measure_twice.txt": twice,
    "circuit_05_reprepare.txt": reprepare,
}
for filename, circuit in circuits.items():
    with open(os.path.join(OUTPUT_DIR, filename), "w", encoding="utf-8") as f:
        f.write(str(circuit.draw(output="text")))

print("\nFinished. Check the 'results' folder for histograms, probability graph, and circuit diagrams.")

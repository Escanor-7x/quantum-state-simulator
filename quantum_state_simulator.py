# quantum_simulator.py
# A simple 1-qubit quantum simulator using Qiskit
# Demonstrates superposition, measurement, and basic quantum circuit setup

# Import necessary libraries
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# -------------------------
# Create a 1-qubit quantum circuit
# -------------------------
qc = QuantumCircuit(1, 1)  # 1 qubit, 1 classical bit
qc.h(0)  # Apply Hadamard gate to put qubit into superposition
qc.measure(0, 0)  # Measure qubit into classical bit

# -------------------------
# Initialize the simulator
# -------------------------
simulator = AerSimulator()

# -------------------------
# Run the circuit
# -------------------------
job = simulator.run(qc, shots=1024)  # Repeat 1024 times
result = job.result()
counts = result.get_counts()  # Get measurement results

# -------------------------
# Output results
# -------------------------
print("✅ Qiskit is fully working!")
print("Measurement results:", counts)

# Example output might look like:
# Measurement results: {'0': 513, '1': 511}

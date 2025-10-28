from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(3, 3)

qc.h([0, 1, 2])
qc.cx(0, 1)
qc.cx(1, 2)
qc.x(0)
qc.z(2)
qc.h(1)
qc.measure([0, 1, 2], [0, 1, 2])

simulator = AerSimulator()

job = simulator.run(qc, shots=2048)
result = job.result()
counts = result.get_counts()

print("✅ Advanced 3-qubit Qiskit simulation is fully working!")
print("Measurement results:", counts)

qc2 = QuantumCircuit(4, 4)
qc2.h([0, 1, 2, 3])
qc2.cx(0, 1)
qc2.cx(1, 2)
qc2.cx(2, 3)
qc2.x(0)
qc2.z(3)
qc2.h(1)
qc2.measure([0, 1, 2, 3], [0, 1, 2, 3])

job2 = simulator.run(qc2, shots=2048)
result2 = job2.result()
counts2 = result2.get_counts()

print("✅ 4-qubit experimental Qiskit simulation is fully working!")
print("Measurement results:", counts2)

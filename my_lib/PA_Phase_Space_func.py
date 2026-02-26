import numpy as np
from qiskit import QuantumCircuit

def PA_Phase_Space(n_encode, n_add):
    circuit = QuantumCircuit(n_encode)

    theta = 0
    for i in reversed(range(n_encode)):
        theta = theta/2 + n_add[i]*np.pi
        circuit.p(theta, i)

    return circuit

def PA_Phase_Space_inv(n_encode, n_add):
    circuit = QuantumCircuit(n_encode)

    theta = 0
    for i in reversed(range(n_encode)):
        theta = theta/2 - n_add[i]*np.pi
        circuit.p(theta, i)

    return circuit

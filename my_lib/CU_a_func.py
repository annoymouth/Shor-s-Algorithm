from qiskit import QuantumCircuit
from my_lib import CMM_func as cmm

def CU_a_func(n_encode, a, a_inv, N):
    #parent_circuit
    circuit = QuantumCircuit(2*n_encode+1)

    circuit.append(cmm.CMM_func(n_encode, a, N).to_gate(), circuit.qubits[0:2*n_encode+1])

    for i in range(n_encode-1):
        circuit.cswap(0, i+1, i+n_encode)

    circuit.append(cmm.CMM_inv_func(n_encode, a_inv, N).to_gate(), circuit.qubits[0:2*n_encode+1])

    return circuit
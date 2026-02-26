from qiskit import QuantumCircuit
from my_lib import QFT_func as qft
from my_lib import PA_Phase_Space_func as pa

def AM_Phase_Space(n_encode, b, N):
    #QFT
    qft_circuit = QuantumCircuit(n_encode, name='QFT')
    qft.qft(qft_circuit, n_encode)
    qft_circuit = qft_circuit.to_gate(label='QFT')

    #inversed_QFT
    inv_qft_circuit = QuantumCircuit(n_encode, name='QFT_inv')
    qft.qft_inv(inv_qft_circuit, n_encode)
    inv_qft_circuit = inv_qft_circuit.to_gate(label='QFT_inv')

    #PA_Phase_Space_circuit
    cpa_b = pa.PA_Phase_Space(n_encode, b).to_gate(label='PA(b)').control(2)
    cpa_N = pa.PA_Phase_Space(n_encode, N).to_gate(label='PA(N)').control(1)

    #PA_Phase_Space_inv_circuit
    cpa_inv_b = pa.PA_Phase_Space_inv(n_encode, b).to_gate(label='PA_inv(b)').control(2)
    cpa_inv_N = pa.PA_Phase_Space_inv(n_encode, N).to_gate(label='PA_inv(N)')

    #parent_circuit
    circuit = QuantumCircuit(n_encode+3)

    circuit.append(cpa_b, circuit.qubits[0:n_encode+2])

    circuit.append(cpa_inv_N, circuit.qubits[2:n_encode+2])

    circuit.append(inv_qft_circuit, circuit.qubits[2:n_encode+2])

    circuit.cx(n_encode+1, n_encode+2)

    circuit.append(qft_circuit, circuit.qubits[2:n_encode+2])

    circuit.append(cpa_N, [n_encode+2]+circuit.qubits[2:n_encode+2])

    circuit.append(cpa_inv_b, circuit.qubits[0:n_encode+2])

    circuit.append(inv_qft_circuit, circuit.qubits[2:n_encode+2])

    circuit.x(n_encode+1)
    circuit.cx(n_encode+1, n_encode+2)
    circuit.x(n_encode+1)

    circuit.append(qft_circuit, circuit.qubits[2:n_encode+2])

    circuit.append(cpa_b, circuit.qubits[0:n_encode+2])

    return circuit

def AM_Phase_Space_inv(n_encode, b, N):
    #QFT
    qft_circuit = QuantumCircuit(n_encode, name='QFT')
    qft.qft(qft_circuit, n_encode)
    qft_circuit = qft_circuit.to_gate(label='QFT')

    #inversed_QFT
    inv_qft_circuit = QuantumCircuit(n_encode, name='QFT_inv')
    qft.qft_inv(inv_qft_circuit, n_encode)
    inv_qft_circuit = inv_qft_circuit.to_gate(label='QFT_inv')

    #PA_Phase_Space_circuit
    cpa_b = pa.PA_Phase_Space(n_encode, b).to_gate(label='PA(b)').control(2)
    cpa_N = pa.PA_Phase_Space(n_encode, N).to_gate(label='PA(N)')

    #PA_Phase_Space_inv_circuit
    cpa_inv_b = pa.PA_Phase_Space_inv(n_encode, b).to_gate(label='PA_inv(b)').control(2)
    cpa_inv_N = pa.PA_Phase_Space_inv(n_encode, N).to_gate(label='PA_inv(N)').control(1)

    #parent_circuit
    circuit = QuantumCircuit(n_encode+3)

    circuit.append(cpa_inv_b, circuit.qubits[0:n_encode+2])

    circuit.append(inv_qft_circuit, circuit.qubits[2:n_encode+2])

    circuit.x(n_encode+1)
    circuit.cx(n_encode+1, n_encode+2)
    circuit.x(n_encode+1)

    circuit.append(qft_circuit, circuit.qubits[2:n_encode+2])

    circuit.append(cpa_b, circuit.qubits[0:n_encode+2])

    circuit.append(cpa_inv_N, [n_encode+2]+circuit.qubits[2:n_encode+2])

    circuit.append(inv_qft_circuit, circuit.qubits[2:n_encode+2])

    circuit.cx(n_encode+1, n_encode+2)

    circuit.append(qft_circuit, circuit.qubits[2:n_encode+2])

    circuit.append(cpa_N, circuit.qubits[2:n_encode+2])

    circuit.append(cpa_inv_b, circuit.qubits[0:n_encode+2])

    return circuit
from qiskit import QuantumCircuit
from my_lib import QFT_func as qft_func
from my_lib import AM_Phase_Space_func as am

def CMM_func(n_encode, a_add, N):
    #QFT
    qft_circuit = QuantumCircuit(n_encode, name='QFT')
    qft_func.qft(qft_circuit, n_encode) 
    qft = qft_circuit.to_gate(label='QFT')
    
    #inversed_QFT
    inv_qft_circuit = QuantumCircuit(n_encode, name='QFT_inv')
    qft_func.qft_inv(inv_qft_circuit, n_encode)
    qft_inv = inv_qft_circuit.to_gate(label='QFT_inv')
    
    #parent_circuit
    circuit = QuantumCircuit(2*n_encode+1)
        
    circuit.append(qft, circuit.qubits[n_encode:2*n_encode])
    
    for i in range(n_encode-1):
        AM = am.AM_Phase_Space(n_encode, a_add[i], N).to_gate(label='AM('+str(i)+')')
        circuit.append(AM, [0]+[i+1]+circuit.qubits[n_encode:2*n_encode+1])
    
    circuit.append(qft_inv, circuit.qubits[n_encode:2*n_encode])

    return circuit

def CMM_inv_func(n_encode, a_add, N):
    #QFT
    qft_circuit = QuantumCircuit(n_encode, name='QFT')
    qft_func.qft(qft_circuit, n_encode) 
    qft = qft_circuit.to_gate(label='QFT')
    
    #inversed_QFT
    inv_qft_circuit = QuantumCircuit(n_encode, name='QFT_inv')
    qft_func.qft_inv(inv_qft_circuit, n_encode)
    qft_inv = inv_qft_circuit.to_gate(label='QFT_inv')
    
    #parent_circuit
    circuit = QuantumCircuit(2*n_encode+1)
        
    circuit.append(qft, circuit.qubits[n_encode:2*n_encode])
    
    for i in range(n_encode-1):
        AM = am.AM_Phase_Space_inv(n_encode, a_add[i], N).to_gate(label='AM('+str(i)+')')
        circuit.append(AM, [0]+[i+1]+circuit.qubits[n_encode:2*n_encode+1])
    
    circuit.append(qft_inv, circuit.qubits[n_encode:2*n_encode])

    return circuit
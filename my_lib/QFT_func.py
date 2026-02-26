import numpy as np
import math

#QFT
def qft_rotate_single(circuit, i):
    circuit.h(i)
    for qubit in reversed(range(0, i)):
        circuit.cp(np.pi/2**(i - qubit), qubit, i)
        
def qft(circuit, n):
    for i in reversed(range(n)):
        qft_rotate_single(circuit, i)
    for i in range(math.floor(n/2)):
        circuit.swap(i, n - (i + 1))

#inversed QFT
def qft_rotate_single_inv(circuit, i, n):
    if n == 0:
        return circuit
    for qubit in range(0, i):
        circuit.cp(-np.pi/2**(i - qubit), qubit, i)
    circuit.h(i)
       
def qft_inv(circuit, n):
    for i in range(math.floor(n/2)):
        circuit.swap(i, n - (i + 1))
    for i in range(n):
        qft_rotate_single_inv(circuit, i, n)
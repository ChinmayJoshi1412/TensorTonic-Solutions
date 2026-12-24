import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    transpose = []
    for i in range (0,len(A[0])):
        temp = []
        for j in range(0,len(A)):
            temp.append(A[j][i])
        transpose.append(temp)
    return transpose
    pass

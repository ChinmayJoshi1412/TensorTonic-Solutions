import numpy as np
import math
def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    # Write code here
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
    def cal_norm(x,type):
        res = 0
        if type == "l1":
            for i in x:
                res+=abs(i)
        elif type == "l2":
            temp = 0
            for i in x:
                temp+=i*i
            res = math.sqrt(temp)
        elif type == "max":
            res = abs(x[0])
            for i in x:
                res = abs(i) if abs(i) > res else res
        return res
    if axis == 0:
        x_t = matrix_transpose(matrix)
        for i in range(len(x_t)):
            n = cal_norm(x_t[i],norm_type)
            if n==0:
                continue
            for j in range(len(x_t[i])):
                x_t[i][j] = x_t[i][j]/n
        return matrix_transpose(x_t)
    elif axis==None:
        temp_l = []
        for i in range(len(matrix)):
            temp_l.extend(matrix[i])
        n = cal_norm(temp_l,norm_type)
        if n==0:
            return matrix
        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                matrix[i][j] = matrix[i][j]/n
        return matrix
    for i in range(len(matrix)):
            n = cal_norm(matrix[i],norm_type)
            if n==0:
                continue
            for j in range(len(matrix[i])):
                matrix[i][j] = matrix[i][j]/n
    return matrix
    pass
import numpy as np

def zscore_standardize(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns population Z-scores as a NumPy array matching the shape of X.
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
    if axis==0:
        X = matrix_transpose(X)
    res = []
    for i in range(len(X)):
        temp = []
        mean = sum(X[i])/len(X[i])
        var = 0
        for j in X[i]:
            var+=(j-mean)*(j-mean)
        sd = math.sqrt(var/len(X[i]))
        for j in X[i]:
            if sd<=eps:
                temp.append(0)
            else:
                temp.append((j-mean)/sd)
        res.append(temp)
    if axis==0:
        return matrix_transpose(res)
    return res;
        
    pass
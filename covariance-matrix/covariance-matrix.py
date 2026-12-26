import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    """
    Returns the covariance matrix as a NumPy array.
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
        
    def dot_product(x: list, y: list) -> float:
        """
        Returns the dot product as a float.
        """
        product=0
        for i in range(0,len(x)):
            product+=x[i]*y[i]
        return product
        
    x_t = matrix_transpose(X)
    for i in range(len(x_t)):
        temp = sum(x_t[i])/len(x_t[i])
        for j in range(len(x_t[i])):
            x_t[i][j] = x_t[i][j]-temp

    res = []
    for i in range(len(x_t)):
        temp = []
        for j in range(len(x_t)):
            temp.append(dot_product(x_t[i],x_t[j])/(len(x_t[i])-1))
        res.append(temp)
    return res
    pass
    
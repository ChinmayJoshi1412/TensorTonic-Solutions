import numpy as np

def pca_projection(X: list, k: int) -> list:
    """
    Returns the centered data projected onto the top components.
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
    def covariance_matrix(X: list) -> np.ndarray:
        """
        Returns the covariance matrix as a NumPy array.
        """
        # Write code here
        
            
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
        return res, matrix_transpose(x_t)
    X_t, X = covariance_matrix(X)
    e_vals,e_vectors = np.linalg.eigh(X_t)
    e_vals = e_vals[::-1]
    e_vectors = e_vectors[:, ::-1]
    e_vectors_t = matrix_transpose(e_vectors)
    e_vector = matrix_transpose(e_vectors_t[0:k])
    res = np.array(X) @ np.array(e_vector)
    return res
    pass
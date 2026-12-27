import numpy as np
import math
def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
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
    sd_list = []
    for i in range(len(x_t)):
        temp = sum(x_t[i])/len(x_t[i])
        sd_row = 0
        for j in range(len(x_t[i])):
            x_t[i][j] = x_t[i][j]-temp
            sd_row+=x_t[i][j] * x_t[i][j]
        sd_list.append(math.sqrt(sd_row/(len(x_t[i])-1)))

    res = []
    for i in range(len(x_t)):
        temp = []
        for j in range(len(x_t)):
            if sd_list[i]!=0 and sd_list[j]!=0:
                temp.append(dot_product(x_t[i],x_t[j])/((len(x_t[i])-1)*sd_list[i]*sd_list[j]))
            else:
                temp.append(np.nan)
        res.append(temp)
    return res
    pass
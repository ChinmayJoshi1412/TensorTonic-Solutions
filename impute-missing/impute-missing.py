import numpy as np
import math

def is_2d_list(lst):
    if not isinstance(lst, list) or not lst:
        return False
    return all(
        isinstance(row, list) and not any(isinstance(item, list) for item in row)
        for row in lst
    )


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
def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    # Write code here
    if is_2d_list(X):
        ms = []
        X_t = np.array(matrix_transpose(X))
        if strategy == "mean":
            for i in range(len(X_t)):
                if np.isnan(X_t[i]).all():
                    ms.append(0.0)
                else:
                    s = 0
                    n = 0
                    for j in range(len(X_t[i])):
                        if np.isnan(X_t[i][j]):
                            continue
                        else:
                            s+=X_t[i][j]
                            n+=1
                    ms.append(s/n)
        elif strategy == "median":
            arr = np.array(X_t)
            X_t = np.sort(arr)
            for i in range(len(X_t)):
                if np.isnan(X_t[i]).all():
                    ms.append(0.0)
                else:
                    sorted_x = []
                    for j in range(len(X_t[i])):
                        if np.isnan(X_t[i][j]):
                            continue
                        else:
                            sorted_x.append(X_t[i][j])
                    median = 0
                    if len(sorted_x)%2==0:
                        median = (sorted_x[(len(sorted_x)-1)//2] + sorted_x[((len(sorted_x)-1)//2) + 1])/2
                    else:
                        median = sorted_x[(len(sorted_x))//2]
                    ms.append(median)
        res = np.array(X)
        for i in range(len(X)):
            for j in range(len(X[i])):
                if np.isnan(X[i][j]):
                    res[i][j] = ms[j]
        
        return res
    else:
        ms = 0
        X_t = np.array(X)
        if strategy == "mean":
            if np.isnan(X_t).all():
                ms = 0.0
            else:
                s = 0
                n = 0
                for i in range(len(X_t)):
                    if np.isnan(X_t[i]):
                        continue
                    else:
                        s+=X_t[i]
                        n+=1
                ms = s/n
        elif strategy == "median":
            arr = np.array(X_t)
            X_t = np.sort(arr)
            if np.isnan(X_t).all():
                ms = 0.0
            else:
                sorted_x = []
                for i in range(len(X_t)):
                    if np.isnan(X_t[i]):
                        continue
                    else:
                        sorted_x.append(X_t[i])
                median = 0
                if len(sorted_x)%2==0:
                    median = (sorted_x[(len(sorted_x)-1)//2] + sorted_x[((len(sorted_x)-1)//2) + 1])/2
                else:
                    median = sorted_x[(len(sorted_x))//2]
                ms = median
        res = np.array(X)
        for i in range(len(X)):
                if np.isnan(X[i]):
                    res[i] = ms
        return res
    pass
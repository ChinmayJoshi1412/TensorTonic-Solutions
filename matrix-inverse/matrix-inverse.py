import numpy as np

def matrix_inverse(A: list) -> np.ndarray | None:
    """
    Returns the inverse as a NumPy array, or None.
    """
    # Write code here
    aug_matrix = np.concatenate((A, np.eye(len(A))), axis=1)
    for col in range(len(aug_matrix)):
        pivot_row = col + np.argmax(np.abs(aug_matrix[col:, col]))
        if pivot_row!=col:
            aug_matrix[[col,pivot_row]] = aug_matrix[[pivot_row,col]]
        div = aug_matrix[col][col]
        if div==0:
            return None
        aug_matrix[col] = [x/div for x in aug_matrix[col]]
        for row in range(len(aug_matrix)):
            if row==col:
                continue
            mul = 0 - aug_matrix[row][col]
            aug_matrix[row] = np.add(aug_matrix[row],[mul*x for x in aug_matrix[col]])
    # return aug_matrix
    res = []
    for i in range(len(aug_matrix)):
        temp_l = []
        for j in range(len(A),len(aug_matrix[i])):
            temp_l.append(aug_matrix[i][j])
        res.append(temp_l)
    return np.array(res)
    pass
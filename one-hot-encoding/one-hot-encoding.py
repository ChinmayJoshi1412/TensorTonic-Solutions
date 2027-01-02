import numpy as np

def one_hot(y: list, num_classes=None) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, K).
    """
    # Write code here
    if num_classes==None:
        num_classes = len(set(y))
    res = []
    for i in y:
        temp = [0]*num_classes
        temp[i] = 1
        res.append(temp)
    return res
    pass
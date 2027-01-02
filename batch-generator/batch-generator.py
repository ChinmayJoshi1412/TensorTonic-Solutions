import numpy as np

def batch_generator(X: list, y: list, batch_size: int, seed: int = 42, drop_last: bool = False):
    """
    Returns a generator of (X_batch, y_batch) tuples.
    """
    # Write code here
    rng = np.random.default_rng(seed)
    indices = rng.permutation(list(range(len(X))))
    shuffled_x = [X[i] for i in indices]
    shuffled_y = [y[i] for i in indices]
    res = []
    for i in range(batch_size,len(shuffled_x)+batch_size,batch_size):
        temp1 = shuffled_x[i-batch_size:i]
        if len(temp1)<batch_size and drop_last:
            continue
        temp2 = shuffled_y[i-batch_size:i]
        yield (np.asarray(temp1),np.asarray(temp2))
    pass
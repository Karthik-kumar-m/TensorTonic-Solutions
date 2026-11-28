import math

def log_transform(values: list) -> list:
    """
    Returns the log1p-transformed values. Rounding to four decimals is optional.
    """
    y=np.asarray(values,dtype=float)
    return np.log(1+y)
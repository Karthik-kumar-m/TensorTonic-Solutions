from collections import Counter
def frequency_encoding(values: list) -> list:
    """
    Returns the relative frequency of every input value.
    """
    d=Counter(values)
    res=[]
    for i in values:
        res.append(d[i]/len(values))
    return res

def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    res=[]
    for i in values:
        res.append(ordering.index(i))
    return res
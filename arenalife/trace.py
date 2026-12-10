def trace(values):
    values=tuple(values)
    if len({item.name for item in values})!=len(values):
        raise ValueError('duplicate tensor name')
    return values

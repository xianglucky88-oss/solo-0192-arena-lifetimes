def capacities(caps):
    caps={} if caps is None else dict(caps)
    if any(type(size) is not int or size<0 for size in caps.values()):
        raise ValueError('invalid pool capacity')
    return caps

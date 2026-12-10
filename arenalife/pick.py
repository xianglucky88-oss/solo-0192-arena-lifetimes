def select(options,strategy):
    options=tuple(options)
    if strategy=='first':
        return options[0][0]
    if strategy=='tight':
        return min(options,key=lambda slot:(slot[1] is None,slot[1] or 0,slot[0]))[0]
    raise ValueError('unknown placement strategy')

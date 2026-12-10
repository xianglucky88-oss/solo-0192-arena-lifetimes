def order(tensors,mode):
    if mode=='time':
        return sorted(tensors,key=lambda t:(t.first,-t.size,t.name))
    if mode=='size':
        return sorted(tensors,key=lambda t:(-t.size,t.first,t.name))
    raise ValueError('unknown schedule order')

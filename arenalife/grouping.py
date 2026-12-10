from collections import defaultdict

def by_pool(tensors):
    groups=defaultdict(list)
    for tensor in tensors:
        groups[tensor.pool].append(tensor)
    return {name:tuple(rows) for name,rows in sorted(groups.items())}

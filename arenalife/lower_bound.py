from .grouping import by_pool
from .sweep import demand

def bounds(tensors):
    return {pool:max((count for _,count in demand(rows)),default=0) for pool,rows in by_pool(tensors).items()}

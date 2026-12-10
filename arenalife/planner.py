from .capacity import capacities
from .lower_bound import bounds
from .outcome import Plan
from .schedule import order
from .trace import trace
from .trial import place

def plan(tensors,caps=None,strategy='first',mode='time'):
    tensors=trace(tensors)
    if strategy not in {'first','tight'}:
        raise ValueError('unknown placement strategy')
    caps=capacities(caps)
    placed,missed=[],[]
    for tensor in order(tensors,mode):
        p=place(tensor,placed,strategy,caps.get(tensor.pool))
        if p is None:
            missed.append(tensor.name)
        else:
            placed.append(p)
    return Plan(tuple(placed),tuple(missed),tuple(bounds(tensors).items()))

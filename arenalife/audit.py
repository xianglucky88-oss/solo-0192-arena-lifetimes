from itertools import combinations
from .capacity import capacities
from .conflicts import collision
from .trace import trace

def audit(tensors,plan,caps=None,complete=True):
    by_name={t.name:t for t in trace(tensors)}
    caps=capacities(caps)
    for p in plan.placements:
        t=p.tensor
        if by_name.pop(t.name,None)!=t or p.offset<0 or p.offset%t.alignment or p.stop>caps.get(t.pool,p.stop):
            return False
    if set(plan.missed)!=by_name.keys() or (complete and by_name):
        return False
    return all(not collision(a,b) for a,b in combinations(plan.placements,2))

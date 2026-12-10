from .footprint import footprints
from .planner import plan

def compare(tensors,caps=None):
    tensors=tuple(tensors)
    attempts={(mode,strategy):plan(tensors,caps,strategy,mode) for mode in ('time','size') for strategy in ('first','tight')}
    return tuple(sorted(attempts.items(),key=lambda pair:(len(pair[1].missed),sum(footprints(pair[1].placements).values()),pair[0])))

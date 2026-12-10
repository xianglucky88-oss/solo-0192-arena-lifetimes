def active(placements,step,pool=None):
    return tuple(p for p in placements if p.tensor.first<=step<p.tensor.stop and (pool is None or pool==p.tensor.pool))

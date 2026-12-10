def joint_peak(placements):
    from .visibility import active
    times=sorted({p.tensor.first for p in placements})
    return max(((sum(p.tensor.size for p in active(placements,time)),time) for time in times),default=(0,None))

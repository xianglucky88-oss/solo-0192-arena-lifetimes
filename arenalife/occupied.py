def occupied(placements):
    bounds=[]
    for start,stop in sorted((p.offset,p.stop) for p in placements):
        if bounds and start<=bounds[-1][1]:
            bounds[-1]=(bounds[-1][0],max(bounds[-1][1],stop))
        else:
            bounds.append((start,stop))
    return tuple(bounds)

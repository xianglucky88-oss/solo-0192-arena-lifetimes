def footprints(placements):
    pools={}
    for p in placements:
        pool=p.tensor.pool
        pools[pool]=max(p.stop,pools.get(pool,0))
    return pools

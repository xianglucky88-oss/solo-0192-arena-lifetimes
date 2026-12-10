from .footprint import footprints

def slack(plan,caps):
    used=footprints(plan.placements)
    return {pool:limit-used.get(pool,0) for pool,limit in caps.items()}

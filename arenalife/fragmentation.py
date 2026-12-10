from .footprint import footprints

def gaps(plan):
    span=footprints(plan.placements)
    return {pool:max(0,span.get(pool,0)-floor) for pool,floor in plan.lower}

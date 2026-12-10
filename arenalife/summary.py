from .footprint import footprints
from .fragmentation import gaps
from .peak import joint_peak

def summary(plan):
    return {'complete':plan.complete,'pools':footprints(plan.placements),'overhead':gaps(plan),'joint_live':joint_peak(plan.placements),'missed':plan.missed}

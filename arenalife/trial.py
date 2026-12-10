from .address import Placement
from .neighbors import neighbors
from .occupied import occupied
from .pick import select
from .slots import candidates

def place(tensor,placements,strategy,pool_capacity):
    blockers=occupied(neighbors(placements,tensor))
    options=[(offset,slack) for offset,slack in candidates(blockers,tensor.size,tensor.alignment) if pool_capacity is None or offset+tensor.size<=pool_capacity]
    return Placement(tensor,select(options,strategy)) if options else None

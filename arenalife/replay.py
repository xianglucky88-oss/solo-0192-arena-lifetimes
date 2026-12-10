def replay(plan,accesses):
    if not plan.complete:
        raise ValueError('cannot replay an incomplete plan')
    by_name={p.tensor.name:p for p in plan.placements}
    for access in accesses:
        p=by_name.get(access.name)
        if p is None or not p.tensor.first<=access.step<p.tensor.stop or access.offset+access.length>p.tensor.size:
            raise ValueError(f'invalid access to {access.name} at {access.step}')
        yield p.tensor.pool,p.offset+access.offset,access.length

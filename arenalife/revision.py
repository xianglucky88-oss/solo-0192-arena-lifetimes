def movement(old,new):
    before={p.tensor.name:(p.tensor.pool,p.offset) for p in old.placements}
    return {p.tensor.name:(before[p.tensor.name],(p.tensor.pool,p.offset)) for p in new.placements if p.tensor.name in before and before[p.tensor.name]!=(p.tensor.pool,p.offset)}

from dataclasses import dataclass

from .exact_layout import exact_layout
from .lower_bound import bounds
from .trace import trace


@dataclass(frozen=True)
class CapacityRange:
    """Proved lower bound and a tested upper layout for a single arena."""

    status: str
    lower: int
    upper: int | None
    plan: object
    trials: tuple


def minimum_capacity(tensors, ceiling, *, pinned=None, nodes=100_000):
    tensors = trace(tensors)
    if (type(ceiling) is not int or ceiling < 0 or type(nodes) is not int or nodes < 0):
        raise ValueError('capacity and node limits must be nonnegative integers')
    lower = bounds(tensors)
    if len(lower) > 1:
        raise ValueError('capacity search requires one pool')
    pool, lo = next(iter(lower.items()), ('default', 0))
    trials = []

    def trial(capacity):
        nonlocal nodes
        result = exact_layout(tensors, {pool: capacity}, pinned=pinned, nodes=nodes)
        trials.append((capacity, result.status, result.nodes))
        nodes -= result.nodes
        return result

    candidate = trial(ceiling)
    if candidate.plan is None:
        return CapacityRange(candidate.status, max(lo, ceiling + 1) if candidate.status == 'infeasible' else lo,
                             None, None, tuple(trials))
    hi, plan = ceiling, candidate.plan
    while lo < hi:
        mid = (lo + hi) // 2
        candidate = trial(mid)
        if candidate.plan is not None:
            hi, plan = mid, candidate.plan
        elif candidate.status == 'infeasible':
            lo = mid + 1
        else:
            return CapacityRange('budget', lo, hi, plan, tuple(trials))
    return CapacityRange('optimal', lo, hi, plan, tuple(trials))

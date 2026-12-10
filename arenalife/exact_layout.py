from dataclasses import dataclass

from .audit import audit
from .capacity import capacities
from .domains import address_domain, domain_size, ordered_addresses
from .address import Placement
from .lower_bound import bounds
from .outcome import Plan
from .trace import trace


@dataclass(frozen=True)
class ExactLayout:
    status: str
    plan: Plan | None
    move_cost: int | None
    nodes: int


def _named(values, names, field):
    pairs = {} if values is None else dict(values)
    if not pairs.keys() <= names or any(type(x) is not int or x < 0 for x in pairs.values()):
        raise ValueError(f'invalid {field}')
    return pairs


def exact_layout(tensors, caps, *, pinned=None, previous=None, move_weights=None, nodes=100_000):
    """Search aligned fixed-trace layouts, minimizing weighted relocations.

    A budget result can carry a feasible incumbent. Its cost is proven only
    when the result is optimal. Pinned addresses can never be relocated.
    """
    tensors = trace(tensors)
    caps = capacities(caps)
    names = {t.name for t in tensors}
    pinned = _named(pinned, names, 'pinned addresses')
    previous = _named(previous, names, 'previous addresses')
    weights = _named(move_weights, names, 'move weights')
    if not {t.pool for t in tensors} <= caps.keys():
        raise ValueError('exact layouts require finite capacity for every pool')
    if type(nodes) is not int or nodes < 0:
        raise ValueError('node budget must be a nonnegative integer')
    if len(tensors) > 256:
        raise ValueError('exact layouts accept at most 256 tensors')
    lower = bounds(tensors)
    if any(value > caps[key] for key, value in lower.items()):
        return ExactLayout('infeasible', None, None, 0)
    fixed = tuple(Placement(t, pinned[t.name]) for t in tensors if t.name in pinned)
    todo = tuple(t for t in tensors if t.name not in pinned)
    if not audit(tensors, Plan(fixed, tuple(t.name for t in todo), tuple(lower.items())), caps, complete=False):
        return ExactLayout('infeasible', None, None, 0)

    def penalty(tensor, offset):
        prior = previous.get(tensor.name)
        return weights.get(tensor.name, tensor.size) if prior is not None and offset != prior else 0

    used = 0
    best, best_cost = None, None

    def visit(placed, remaining, cost):
        nonlocal used, best, best_cost
        if not remaining:
            if best_cost is None or cost < best_cost:
                best, best_cost = placed, cost
            return True
        if used == nodes:
            return False
        used += 1
        forced = cost
        domains = []
        for tensor in remaining:
            domain = address_domain(tensor, placed, caps[tensor.pool])
            if not domain:
                return True
            prior = previous.get(tensor.name)
            if prior is not None and not any(prior in span for span in domain):
                forced += weights.get(tensor.name, tensor.size)
            domains.append((domain_size(domain), -tensor.size, tensor.name, tensor, domain))
        if best_cost is not None and forced >= best_cost:
            return True
        _, _, name, tensor, domain = min(domains)
        rest = tuple(t for t in remaining if t.name != name)
        for offset in ordered_addresses(domain, previous.get(name)):
            if best_cost is not None and forced >= best_cost:
                break
            value = cost + penalty(tensor, offset)
            if best_cost is not None and value >= best_cost:
                break
            if not visit((*placed, Placement(tensor, offset)), rest, value):
                return False
        return True

    proven = visit(fixed, todo, sum(penalty(p.tensor, p.offset) for p in fixed))
    result = Plan(best, (), tuple(lower.items())) if best is not None else None
    status = ('optimal' if result is not None else 'infeasible') if proven else 'budget'
    return ExactLayout(status, result, best_cost, used)

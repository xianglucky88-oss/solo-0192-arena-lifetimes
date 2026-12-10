"""Runnable checks for the advanced algorithm workflows."""

from .audit import audit
from .capacity_search import minimum_capacity
from .exact_layout import exact_layout
from .lifetime import Lifetime


def preserve_pinned():
    tensors = (Lifetime('external', 0, 3, 3, 2), Lifetime('temp', 1, 2, 2, 2))
    result = exact_layout(tensors, {'default': 9}, pinned={'external': 4})
    assert result.status == 'optimal' and audit(tensors, result.plan)
    assert {p.tensor.name: p.offset for p in result.plan.placements}['external'] == 4


def relocate_weighted():
    tensors = (Lifetime('hot', 0, 2, 2), Lifetime('cold', 0, 2, 2))
    result = exact_layout(tensors, {'default': 4}, previous={'hot': 0, 'cold': 0}, move_weights={'hot': 9, 'cold': 1})
    assert result.status == 'optimal' and result.move_cost == 1
    assert {p.tensor.name: p.offset for p in result.plan.placements} == {'hot': 0, 'cold': 2}


def prove_capacity():
    tensors = (Lifetime('a', 0, 1, 3, 4), Lifetime('b', 0, 1, 3, 4))
    result = minimum_capacity(tensors, 12)
    assert result.status == 'optimal' and result.lower == result.upper == 7
    assert audit(tensors, result.plan, {'default': 7})


def bound_layout_search():
    tensors = (Lifetime('a', 0, 2, 2), Lifetime('b', 0, 2, 2))
    assert exact_layout(tensors, {'default': 4}, nodes=0).status == 'budget'
    invalid = exact_layout(tensors, {'default': 4}, pinned={'a': 0, 'b': 1})
    assert invalid.status == 'infeasible' and invalid.nodes == 0

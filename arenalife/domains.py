"""Aligned address domains after excluding simultaneously live placements."""
from .alignment import align
from .conflicts import interfere


def address_domain(tensor, placed, capacity):
    cursor = 0
    occupied = sorted((p.offset, p.stop) for p in placed if interfere(tensor, p.tensor))
    ranges = []
    for start, stop in (*occupied, (capacity, capacity)):
        first = align(cursor, tensor.alignment)
        if first + tensor.size <= start:
            ranges.append(range(first, start - tensor.size + 1, tensor.alignment))
        cursor = max(cursor, stop)
    return tuple(ranges)


def domain_size(domain):
    return sum((span.stop - 1 - span.start) // span.step + 1 for span in domain)


def ordered_addresses(domain, previous):
    if previous is not None and any(previous in span for span in domain):
        yield previous
    for span in domain:
        for offset in span:
            if offset != previous:
                yield offset

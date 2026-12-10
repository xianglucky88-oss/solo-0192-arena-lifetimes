from .conflicts import interfere

def neighbors(placements,tensor):
    return [row for row in placements if interfere(row.tensor,tensor)]

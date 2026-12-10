from dataclasses import replace
from .trace import trace

def retime(tensors,changes):
    rows=trace(tensors)
    if not changes.keys()<={t.name for t in rows}:
        raise ValueError('unknown tensor in timing revision')
    return tuple(replace(t,first=changes[t.name][0],stop=changes[t.name][1]) if t.name in changes else t for t in rows)

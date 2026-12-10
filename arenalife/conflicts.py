from .overlap import overlap

def interfere(a,b):
    return a.pool==b.pool and overlap(a.first,a.stop,b.first,b.stop)

def collision(a,b):
    return interfere(a.tensor,b.tensor) and overlap(a.offset,a.stop,b.offset,b.stop)

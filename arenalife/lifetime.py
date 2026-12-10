from dataclasses import dataclass

@dataclass(frozen=True)
class Lifetime:
    name: str
    first: int
    stop: int
    size: int
    alignment: int=1
    pool: str='default'

    def __post_init__(self):
        if not self.name or not self.pool or any(type(v) is not int for v in (self.first,self.stop,self.size,self.alignment)):
            raise ValueError('invalid tensor identity or dimensions')
        if not 0<=self.first<self.stop or self.size<=0 or self.alignment<=0 or self.alignment&(self.alignment-1):
            raise ValueError('invalid lifetime size, time or alignment')

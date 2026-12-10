from dataclasses import dataclass

@dataclass(frozen=True)
class Access:
    step: int
    name: str
    offset: int
    length: int

    def __post_init__(self):
        if self.step<0 or self.offset<0 or self.length<=0:
            raise ValueError('invalid tensor access')

from dataclasses import dataclass

@dataclass(frozen=True)
class Placement:
    tensor: object
    offset: int

    @property
    def stop(self):
        return self.offset+self.tensor.size

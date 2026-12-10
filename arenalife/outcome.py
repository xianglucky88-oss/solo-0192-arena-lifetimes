from dataclasses import dataclass

@dataclass(frozen=True)
class Plan:
    placements: tuple
    missed: tuple
    lower: tuple

    @property
    def complete(self):
        return not self.missed

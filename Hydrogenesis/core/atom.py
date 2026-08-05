from dataclasses import dataclass


@dataclass(frozen=True)
class Atom:
    t: float
    u: float

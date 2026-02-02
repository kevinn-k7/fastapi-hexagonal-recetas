from dataclasses import dataclass
from typing import List


@dataclass
class Recipe:
    id: int
    message: str
    equipo_base: List[str]

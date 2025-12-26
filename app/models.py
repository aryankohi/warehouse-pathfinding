from pydantic import BaseModel
from typing import List, Tuple

class SimulationRequest(BaseModel):
    grid: List[List[int]]
    start: Tuple[int, int]
    end: Tuple[int, int]

class SimulationResult(BaseModel):
    path: List[Tuple[int, int]]
    cost: int

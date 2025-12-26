from fastapi import FastAPI
from app.pathfinding import dijkstra
from app.models import SimulationRequest, SimulationResult
from app.database import save_simulation

app = FastAPI(title="Warehouse Pathfinding API")

@app.post("/simulate", response_model=SimulationResult)
def simulate_path(request: SimulationRequest):
    path, cost = dijkstra(
        request.grid,
        request.start,
        request.end
    )

    save_simulation(request.start, request.end, cost)

    return {
        "path": path,
        "cost": cost
    }

import networkx as nx
from fastapi import APIRouter, Depends

from app.schemas import PickingRequest, PickingResponse
from app.utils.deps import get_current_user

router = APIRouter(prefix='/picking', tags=['picking'])


@router.post('/optimal', response_model=PickingResponse)
def optimal_picking(payload: PickingRequest, _=Depends(get_current_user)):
    graph = nx.Graph()
    for u, v, w in payload.edges:
        graph.add_edge(u, v, weight=w)

    remaining = payload.nodes[:]
    current = payload.start
    path = [current]
    total_cost = 0.0

    while remaining:
        target, dist = min(
            ((n, nx.shortest_path_length(graph, current, n, weight='weight')) for n in remaining),
            key=lambda x: x[1],
        )
        shortest = nx.shortest_path(graph, current, target, weight='weight')
        path.extend(shortest[1:])
        total_cost += dist
        current = target
        remaining.remove(target)

    return PickingResponse(path=path, cost=total_cost)

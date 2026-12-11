import heapq

from src.core.grid import Grid, Position


def manhattan_distance(point_a: Position, point_b: Position) -> int:
    """Heuristique de Manhattan adaptée aux déplacements à 4 directions."""
    return abs(point_a[0] - point_b[0]) + abs(point_a[1] - point_b[1])


def astar(grid: Grid, start: Position, goal: Position) -> list[Position]:
    """
    Cherche le plus court chemin entre `start` et `goal` via l'algorithme A*.
    Renvoie `[start, ..., goal]` ou `[]` s'il n'y a pas de chemin accessible.
    """
    if not grid.is_walkable(start) or not grid.is_walkable(goal):
        return []

    # File de priorité (min-heap) contenant des tuples (f_score, position)
    open_queue: list[tuple[int, Position]] = [(0, start)]
    # Retrace d'où l'on vient pour reconstruire l'itinéraire final
    parent_map: dict[Position, Position | None] = {start: None}
    # Coût réel accumulé g(n) depuis le départ
    g_costs: dict[Position, int] = {start: 0}

    while open_queue:
        _, current_cell = heapq.heappop(open_queue)

        # On s'arrête dès que l'objectif est extrait avec le meilleur score f
        if current_cell == goal:
            break

        for neighbor in grid.get_neighbors(current_cell):
            tentative_g = g_costs[current_cell] + 1
            if neighbor not in g_costs or tentative_g < g_costs[neighbor]:
                g_costs[neighbor] = tentative_g
                f_score = tentative_g + manhattan_distance(neighbor, goal)
                heapq.heappush(open_queue, (f_score, neighbor))
                parent_map[neighbor] = current_cell

    # Aucun chemin trouvé si `goal` n'a jamais été atteint
    if goal not in parent_map:
        return []

    # Reconstruction du chemin de l'arrivée vers le départ, puis inversion
    route: list[Position] = []
    step_pos: Position | None = goal
    while step_pos is not None:
        route.append(step_pos)
        step_pos = parent_map[step_pos]

    route.reverse()
    return route
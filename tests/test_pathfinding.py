from src.core.entities import BotState, PatrolBot
from src.core.grid import Grid
from src.core.pathfinding import astar


def test_astar_avoids_obstacle():
    # Grille 5x5 avec un mur vertical en x=2 (y=0..3)
    obstacles = {(2, 0), (2, 1), (2, 2), (2, 3)}
    grid = Grid(width=5, height=5, obstacles=obstacles)

    path = astar(grid, start=(0, 0), goal=(4, 0))

    assert path[0] == (0, 0)
    assert path[-1] == (4, 0)
    assert (2, 4) in path  # Doit contourner par le bas
    assert all(step not in obstacles for step in path)


def test_astar_returns_empty_when_blocked():
    obstacles = {(2, y) for y in range(5)}
    grid = Grid(width=5, height=5, obstacles=obstacles)

    assert astar(grid, start=(0, 0), goal=(4, 0)) == []


def test_bot_switches_to_chase_when_player_near():
    grid = Grid(width=10, height=10)
    bot = PatrolBot(pos=(0, 0), waypoints=[(0, 5)], detection_radius=3)

    bot.update(player_pos=(2, 0), grid=grid)

    assert bot.state == BotState.CHASE
    assert bot.pos == (1, 0)  # Se rapproche du joueur
from enum import Enum, auto

from src.core.grid import Grid, Position
from src.core.pathfinding import astar, manhattan_distance


class BotState(Enum):
    """États possibles de la machine à états finis (FSM) d'un bot."""

    PATROL = auto()
    CHASE = auto()


class Entity:
    """Classe de base pour tout objet positionné sur la grille."""

    def __init__(self, pos: Position) -> None:
        self.pos = pos


class Player(Entity):
    """Entité contrôlée par le joueur."""

    def __init__(self, pos: Position, beacons_collected: int = 0) -> None:
        super().__init__(pos)
        self.beacons_collected = beacons_collected

    def move(self, dx: int, dy: int, grid: Grid) -> bool:
        """Tente de déplacer le joueur de `(dx, dy)` si la case cible est libre."""
        next_pos = (self.pos[0] + dx, self.pos[1] + dy)
        if grid.is_walkable(next_pos):
            self.pos = next_pos
            return True
        return False


class PatrolBot(Entity):
    """Bot autonome alternant entre ronde sur waypoints et poursuite."""

    def __init__(
        self,
        pos: Position,
        waypoints: list[Position] | None = None,
        detection_radius: int = 4,
        state: BotState = BotState.PATROL,
        wp_index: int = 0,
        current_path: list[Position] | None = None,
    ) -> None:
        super().__init__(pos)
        self.waypoints: list[Position] = [] if waypoints is None else list(waypoints)
        self.detection_radius = detection_radius
        self.state = state
        self._wp_index = wp_index
        self.current_path: list[Position] = (
            [] if current_path is None else list(current_path)
        )

    def update(self, player_pos: Position, grid: Grid) -> None:
        """Met à jour l'état du bot, recalcule le chemin A* et avance d'une case."""
        dist_to_player = manhattan_distance(self.pos, player_pos)

        if dist_to_player <= self.detection_radius:
            self.state = BotState.CHASE
            target_pos = player_pos
        else:
            self.state = BotState.PATROL
            if not self.waypoints:
                return
            target_pos = self.waypoints[self._wp_index]
            # Si le waypoint courant est atteint, on passe au suivant (en boucle)
            if self.pos == target_pos:
                self._wp_index = (self._wp_index + 1) % len(self.waypoints)
                target_pos = self.waypoints[self._wp_index]

        self.current_path = astar(grid, self.pos, target_pos)
        # current_path[0] est la position actuelle ; current_path[1] est le prochain pas
        if len(self.current_path) > 1:
            self.pos = self.current_path[1]
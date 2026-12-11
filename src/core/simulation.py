from enum import Enum, auto

from src.core.entities import BotState, PatrolBot, Player
from src.core.grid import Grid, Position
from src.core.pathfinding import manhattan_distance


class GameStatus(Enum):
    """État global de la partie."""

    RUNNING = auto()
    VICTORY = auto()
    DEFEAT = auto()


class Simulation:
    """Moteur logique du jeu, volontairement indépendant de pygame."""

    def __init__(
        self,
        grid: Grid,
        player: Player,
        bots: list[PatrolBot],
        beacons: set[Position] | None = None,
        status: GameStatus = GameStatus.RUNNING,
        tick_count: int = 0,
    ) -> None:
        self.grid = grid
        self.player = player
        self.bots = bots
        self.beacons: set[Position] = set() if beacons is None else set(beacons)
        self.status = status
        self.tick_count = tick_count

    def move_player(self, dx: int, dy: int) -> None:
        """Applique un déplacement du joueur puis vérifie balises, collisions et victoire."""
        if self.status != GameStatus.RUNNING:
            return

        if self.player.move(dx, dy, self.grid):
            if self.player.pos in self.beacons:
                self.beacons.remove(self.player.pos)
                self.player.beacons_collected += 1
            self._check_collisions()
            self._check_victory()

    def step_bots(self) -> None:
        """Fait avancer tous les bots d'un cran de simulation."""
        if self.status != GameStatus.RUNNING:
            return

        self.tick_count += 1
        for bot in self.bots:
            bot.update(self.player.pos, self.grid)
        self._check_collisions()

    def _check_collisions(self) -> None:
        """Déclenche la défaite si un bot partage la case du joueur."""
        for bot in self.bots:
            if bot.pos == self.player.pos or manhattan_distance(bot.pos, self.player.pos) == 0:
                self.status = GameStatus.DEFEAT
                return

    def _check_victory(self) -> None:
        """Déclenche la victoire si toutes les balises ont été récupérées."""
        if not self.beacons and self.status == GameStatus.RUNNING:
            self.status = GameStatus.VICTORY

    def get_bot_states_summary(self) -> dict[BotState, int]:
        """Retourne le nombre de bots présents dans chaque état de la FSM."""
        return {
            state: sum(1 for bot in self.bots if bot.state == state)
            for state in BotState
        }
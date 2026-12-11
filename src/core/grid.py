from collections.abc import Iterator

# Coordonnée entière (colonne x, ligne y) sur la carte
Position = tuple[int, int]


class Grid:
    """Représente la carte 2D et gère les règles de franchissement."""

    def __init__(
        self,
        width: int,
        height: int,
        obstacles: set[Position] | None = None,
    ) -> None:
        self.width = width
        self.height = height
        # Copie / nouvel ensemble pour éviter de partager un set mutable par défaut
        self.obstacles: set[Position] = set() if obstacles is None else set(obstacles)

    def in_bounds(self, pos: Position) -> bool:
        """Vérifie si une coordonnée se trouve bien à l'intérieur de la grille."""
        col, row = pos
        return 0 <= col < self.width and 0 <= row < self.height

    def is_walkable(self, pos: Position) -> bool:
        """Indique si une case est dans la grille et libre d'obstacle."""
        return self.in_bounds(pos) and pos not in self.obstacles

    def get_neighbors(self, pos: Position) -> Iterator[Position]:
        """Génère les voisins cardinaux praticables autour de `pos`."""
        col, row = pos
        # Ordre cardinal : droite, gauche, bas, haut
        adjacent_cells = [
            (col + 1, row),
            (col - 1, row),
            (col, row + 1),
            (col, row - 1),
        ]
        for cell in adjacent_cells:
            if self.is_walkable(cell):
                yield cell
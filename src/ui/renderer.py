import pygame

from src.core.entities import BotState
from src.core.simulation import GameStatus, Simulation

# Palette sobre et contrastée
BG_COLOR = (20, 24, 31)
GRID_LINE_COLOR = (34, 41, 52)
OBSTACLE_COLOR = (71, 85, 105)
PLAYER_COLOR = (56, 189, 248)
BEACON_COLOR = (250, 204, 21)
PATROL_COLOR = (168, 85, 247)
CHASE_COLOR = (239, 68, 68)
PATH_DEBUG_COLOR = (34, 197, 94)
TEXT_COLOR = (241, 245, 249)


class Renderer:
    def __init__(self, cell_size: int = 32, hud_height: int = 56) -> None:
        self.cell_size = cell_size
        self.hud_height = hud_height
        pygame.init()
        pygame.font.init()
        self.font = pygame.font.SysFont("monospace", 15)
        self.big_font = pygame.font.SysFont("monospace", 28, bold=True)

    def create_screen(self, sim: Simulation) -> pygame.Surface:
        width = sim.grid.width * self.cell_size
        height = sim.grid.height * self.cell_size + self.hud_height
        return pygame.display.set_mode((width, height))

    def draw(self, screen: pygame.Surface, sim: Simulation, debug: bool = False) -> None:
        screen.fill(BG_COLOR)
        cs = self.cell_size

        # 1. Obstacles
        for ox, oy in sim.grid.obstacles:
            rect = pygame.Rect(ox * cs, oy * cs, cs, cs)
            pygame.draw.rect(screen, OBSTACLE_COLOR, rect)

        # 2. Grille
        max_x = sim.grid.width * cs
        max_y = sim.grid.height * cs
        for x in range(0, max_x + 1, cs):
            pygame.draw.line(screen, GRID_LINE_COLOR, (x, 0), (x, max_y))
        for y in range(0, max_y + 1, cs):
            pygame.draw.line(screen, GRID_LINE_COLOR, (0, y), (max_x, y))

        # 3. Balises à collecter
        for bx, by in sim.beacons:
            center = (bx * cs + cs // 2, by * cs + cs // 2)
            pygame.draw.circle(screen, BEACON_COLOR, center, cs // 4)

        # 4. Mode debug : chemins A* et périmètres de détection
        if debug:
            for bot in sim.bots:
                if len(bot.current_path) > 1:
                    points = [
                        (px * cs + cs // 2, py * cs + cs // 2)
                        for px, py in bot.current_path
                    ]
                    pygame.draw.lines(screen, PATH_DEBUG_COLOR, False, points, 2)
                bx, by = bot.pos
                radius_px = bot.detection_radius * cs
                pygame.draw.circle(
                    screen,
                    CHASE_COLOR if bot.state == BotState.CHASE else PATROL_COLOR,
                    (bx * cs + cs // 2, by * cs + cs // 2),
                    radius_px,
                    width=1,
                )

        # 5. Joueur
        px, py = sim.player.pos
        pygame.draw.rect(
            screen,
            PLAYER_COLOR,
            pygame.Rect(px * cs + 5, py * cs + 5, cs - 10, cs - 10),
            border_radius=5,
        )

        # 6. Bots
        for bot in sim.bots:
            bx, by = bot.pos
            color = CHASE_COLOR if bot.state == BotState.CHASE else PATROL_COLOR
            pygame.draw.circle(
                screen,
                color,
                (bx * cs + cs // 2, by * cs + cs // 2),
                cs // 2 - 4,
            )

        # 7. Bandeau HUD
        hud_top = max_y
        pygame.draw.line(screen, GRID_LINE_COLOR, (0, hud_top), (max_x, hud_top), 2)
        remaining = len(sim.beacons)
        status_label = f"Beacons left: {remaining} | Tick: {sim.tick_count} | Debug[D]: {'ON' if debug else 'OFF'}"
        hud_surface = self.font.render(status_label, True, TEXT_COLOR)
        screen.blit(hud_surface, (12, hud_top + 18))

        # 8. Overlay fin de partie
        if sim.status != GameStatus.RUNNING:
            msg = "VICTORY — Press R to restart" if sim.status == GameStatus.VICTORY else "CAPTURED — Press R to restart"
            banner = self.big_font.render(msg, True, TEXT_COLOR)
            rect = banner.get_rect(center=(max_x // 2, max_y // 2))
            pygame.draw.rect(screen, BG_COLOR, rect.inflate(24, 16))
            pygame.draw.rect(screen, TEXT_COLOR, rect.inflate(24, 16), width=2)
            screen.blit(banner, rect)

        pygame.display.flip()

    def close(self) -> None:
        pygame.quit()
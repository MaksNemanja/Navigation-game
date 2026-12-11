import pygame

from src.core.entities import PatrolBot, Player
from src.core.grid import Grid, Position
from src.core.simulation import Simulation
from src.ui.renderer import Renderer


def build_default_simulation() -> Simulation:
    width, height = 22, 16
    obstacles: set[Position] = set()

    # Quelques murs intérieurs pour forcer le contournement A*
    for x in range(4, 10):
        obstacles.add((x, 4))
    for y in range(7, 13):
        obstacles.add((13, y))
    for x in range(6, 12):
        obstacles.add((x, 11))

    grid = Grid(width=width, height=height, obstacles=obstacles)
    player = Player(pos=(1, 1))

    bots = [
        PatrolBot(
            pos=(18, 2),
            waypoints=[(18, 2), (18, 13), (10, 13), (10, 2)],
            detection_radius=4,
        ),
        PatrolBot(
            pos=(3, 14),
            waypoints=[(3, 14), (19, 14), (19, 6), (3, 6)],
            detection_radius=3,
        ),
    ]

    beacons: set[Position] = {(16, 2), (8, 8), (17, 13), (2, 13)}
    return Simulation(grid=grid, player=player, bots=bots, beacons=beacons)


def run() -> None:
    sim = build_default_simulation()
    renderer = Renderer(cell_size=32)
    screen = renderer.create_screen(sim)
    pygame.display.set_caption("Tactical Nav — Grid Pathfinding & FSM Demo")

    clock = pygame.time.Clock()
    bot_step_interval = 0.28  # 1 pas de bot toutes les 280 ms (indépendant des FPS)
    bot_accumulator = 0.0
    debug_mode = True
    running = True

    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_d:
                    debug_mode = not debug_mode
                elif event.key == pygame.K_r:
                    sim = build_default_simulation()
                    bot_accumulator = 0.0
                elif event.key in (pygame.K_UP, pygame.K_z, pygame.K_w):
                    sim.move_player(0, -1)
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    sim.move_player(0, 1)
                elif event.key in (pygame.K_LEFT, pygame.K_q, pygame.K_a):
                    sim.move_player(-1, 0)
                elif event.key == pygame.K_RIGHT:
                    sim.move_player(1, 0)

        bot_accumulator += dt
        while bot_accumulator >= bot_step_interval:
            bot_accumulator -= bot_step_interval
            sim.step_bots()

        renderer.draw(screen, sim, debug=debug_mode)

    renderer.close()


if __name__ == "__main__":
    run()
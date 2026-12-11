from src.core.entities import BotState, PatrolBot, Player
from src.core.grid import Grid
from src.core.simulation import GameStatus, Simulation


def test_collect_all_beacons_triggers_victory():
    grid = Grid(width=5, height=5)
    player = Player(pos=(0, 0))
    bot = PatrolBot(pos=(4, 4), waypoints=[(4, 4)], detection_radius=1)
    sim = Simulation(
        grid=grid,
        player=player,
        bots=[bot],
        beacons={(1, 0), (1, 1)},
    )

    sim.move_player(1, 0)
    assert sim.status == GameStatus.RUNNING
    assert sim.player.beacons_collected == 1

    sim.move_player(0, 1)
    assert sim.status == GameStatus.VICTORY
    assert sim.player.beacons_collected == 2


def test_bot_capturing_player_triggers_defeat():
    grid = Grid(width=5, height=5)
    player = Player(pos=(2, 0))
    bot = PatrolBot(pos=(0, 0), waypoints=[], detection_radius=5)
    sim = Simulation(grid=grid, player=player, bots=[bot], beacons={(4, 4)})

    sim.step_bots()
    assert bot.state == BotState.CHASE
    assert bot.pos == (1, 0)
    assert sim.status == GameStatus.RUNNING

    sim.step_bots()
    assert bot.pos == (2, 0)
    assert sim.status == GameStatus.DEFEAT


def test_finished_game_ignores_further_moves():
    grid = Grid(width=4, height=4)
    player = Player(pos=(0, 0))
    sim = Simulation(grid=grid, player=player, bots=[], beacons={(1, 0)})

    sim.move_player(1, 0)
    assert sim.status == GameStatus.VICTORY

    pos_after_win = sim.player.pos
    sim.move_player(1, 0)
    assert sim.player.pos == pos_after_win
# Tactical Nav — Grid Pathfinding & FSM Demo

A lightweight 2D tactical grid game built in Python (`pygame`) to showcase **decoupled simulation architecture**, **A\* pathfinding**, **Finite State Machines (FSM)**, and **automated testing**.

## Key Architecture Highlights
- **Decoupled Core & Rendering:** Game rules, grid collision, A* search, and bot state machines live in `src/core/` with zero dependency on `pygame`, making them fast to unit-test with `pytest`.
- **Pathfinding & FSM:** Autonomous patrol bots use Manhattan-heuristic **A\*** to navigate around obstacles and switch dynamically between `PATROL` and `CHASE` states based on detection radius.
- **Timestep Independence:** Rendering runs at up to 60 FPS while bot simulation steps advance on a fixed time accumulator (`bot_step_interval`).
- **Debug Overlay:** Toggle paths and detection radii live in-game with `D`.
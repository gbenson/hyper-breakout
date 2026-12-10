try:
    from typing import TYPE_CHECKING
    if TYPE_CHECKING:
        from badgeware_simulator.builtins import run
except ImportError:
    pass

from .game import init, update, draw

def main() -> None:
    init()
    run(tick)

def tick() -> None:
    update()
    draw()

try:
    from typing import TYPE_CHECKING
    if TYPE_CHECKING:
        from badgeware_simulator.builtins import (
            HIRES,
            VSYNC,
            badge,
            color,
            screen,
            vec2,
        )
except ImportError:
    pass

from .tilemap import load_tiles

tiles = load_tiles("assets/tiles.png")


def init() -> None:
    badge.mode(HIRES | VSYNC)


def update() -> None:
    pass


def draw() -> None:
    boxsize = 16 * 9 + 1
    xoffset = (screen.width - boxsize) >> 1
    yoffset = (screen.height - boxsize) >> 1
    screen.pen = color.taupe
    screen.clear()
    for i, tile in enumerate(tiles):
        row, col = divmod(i, 16)
        screen.blit(tile, vec2(col * 9 + xoffset, row * 9 + yoffset))

try:
    from typing import TYPE_CHECKING
    if TYPE_CHECKING:
        from badgeware_simulator.builtins import image
except ImportError:
    pass


def load_tiles(
        path: str,
        *,
        cols: int | None = None,
        rows: int | None = None,
        tilewidth: int | None = None,
        tileheight: int | None = None,
) -> list[image]:
    img = image.load(path)
    ss = img.spritesheet(
        cols or (img.width // (tilewidth or 8)),
        rows or (img.height // (tileheight or 8)),
    )
    return [ss.sprite(i) for i in range(ss.sprites)]

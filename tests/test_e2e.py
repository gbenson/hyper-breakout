from pathlib import Path

import pytest

from badgeware_simulator import launch


def test_e2e() -> None:
    testdir = Path(__file__).parent
    topdir = testdir.parent
    appdir = topdir / "src/hyper_breakout"
    with pytest.raises(SystemExit):
        launch(appdir)

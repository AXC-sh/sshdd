"""
TODO #65: in a short terminal, Down from Exit wraps to the first item but the viewport kept the
'> Remote' heading (and the blank row above it) scrolled off. Found recording the README clip (#64).
Scrolling up to a section's first item now shows that section's heading too.
"""
import shutil

import pytest

from .screen import Term

ROWS = 30
CONFIG = "Host web-01\n    HostName 10.0.0.11\n    User demo\n"


def _home(tmp_path):
    (tmp_path / ".ssh").mkdir()
    (tmp_path / ".ssh" / "config").write_text(CONFIG)
    return tmp_path


def _first_item_line(text):
    return next(i for i, l in enumerate(text.splitlines()) if "Generate & Install SSH Key" in l)


def test_bash_wrap_to_top_shows_heading(tmp_path):
    with Term(home=_home(tmp_path), rows=ROWS, cols=100) as t:
        t.wait_for("Quit")
        t.press(*["DOWN"] * 21)                     # Exit: the view scrolls down
        t.pump(0.5)
        assert "> Remote" not in t.text(), t.text()  # the setup really scrolled
        t.press("DOWN")                             # wraps to the first item
        t.pump(0.5)
        txt = t.text()
        lines = txt.splitlines()
        i = _first_item_line(txt)
        assert "> Remote" in lines[i - 1], txt


def test_bash_up_to_section_start_shows_its_heading(tmp_path):
    with Term(home=_home(tmp_path), rows=ROWS, cols=100) as t:
        t.wait_for("Quit")
        t.press(*["DOWN"] * 21)
        t.press(*["UP"] * 12)                       # Generate Local SSH Key, Local's first item
        t.pump(0.5)
        lines = t.text().splitlines()
        i = next(n for n, l in enumerate(lines) if "Generate Local SSH Key" in l)
        assert "> Local" in lines[i - 1], t.text()


@pytest.mark.skipif(not shutil.which("pwsh"), reason="pwsh not installed")
def test_powershell_wrap_to_top_shows_heading(tmp_path):
    from .test_mouse_powershell import PsTerm
    home = _home(tmp_path)
    t = PsTerm(home, args=["-NoMouse"])
    try:
        t.child.setwinsize(ROWS, 100)
        t.screen.resize(ROWS, 100)
        t.wait_for("Quit", timeout=30)
        t.pump(1)
        for _ in range(21):
            t.child.send("\x1b[B"); t.pump(0.15)
        t.pump(0.8)
        assert "> Remote" not in t.text(), t.text()
        t.child.send("\x1b[B")
        t.pump(0.8)
        txt = t.text()
        lines = txt.splitlines()
        i = _first_item_line(txt)
        assert "> Remote" in lines[i - 1], txt
    finally:
        t.child.terminate(force=True)

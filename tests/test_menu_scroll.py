"""
TODO #65: in a short terminal, Down from Exit wraps to the first item but the viewport kept the
'> Remote' heading (and the blank row above it) scrolled off. Found recording the README clip (#64).
Scrolling up to a section's first item now shows that section's heading too, also when that item was
still on screen (only the highlight moved, so the view never scrolled back), and the menu redraws at once
instead of on the next key. Heights: the first item off screen at Exit (30), still on screen (35 bash, 32 PS).
"""
import shutil

import pytest

from .screen import Term

CONFIG = "Host web-01\n    HostName 10.0.0.11\n    User demo\n"


def _home(tmp_path):
    (tmp_path / ".ssh").mkdir()
    (tmp_path / ".ssh" / "config").write_text(CONFIG)
    return tmp_path


def _until(t, check, timeout=8):
    """Pump until check(text) holds (keys are handled late under the parallel suite); return the text."""
    import time
    end = time.time() + timeout
    while time.time() < end:
        t.pump(0.2)
        if check(t.text()):
            break
    return t.text()


def _heading_above_first_item(text):
    lines = text.splitlines()
    i = next((n for n, l in enumerate(lines) if "Generate & Install SSH Key" in l), None)
    return i is not None and i > 0 and "> Remote" in lines[i - 1]


def _first_item_line(text):
    return next(i for i, l in enumerate(text.splitlines()) if "Generate & Install SSH Key" in l)


@pytest.mark.parametrize("rows", [30, 35])
def test_bash_wrap_to_top_shows_heading(tmp_path, rows):
    with Term(home=_home(tmp_path), rows=rows, cols=100) as t:
        t.wait_for("Quit")
        t.press(*["DOWN"] * 21)                     # Exit: the view scrolls down
        txt = _until(t, lambda x: "> Remote" not in x)
        assert "> Remote" not in txt, txt           # the setup really scrolled
        t.press("DOWN")                             # wraps to the first item
        txt = _until(t, _heading_above_first_item)
        lines = txt.splitlines()
        i = _first_item_line(txt)
        assert "> Remote" in lines[i - 1], txt


@pytest.mark.skipif(not shutil.which("pwsh"), reason="pwsh not installed")
@pytest.mark.parametrize("rows", [30, 32])
def test_powershell_wrap_to_top_shows_heading(tmp_path, rows):
    from .test_mouse_powershell import PsTerm
    home = _home(tmp_path)
    t = PsTerm(home, args=["-NoMouse"])
    try:
        t.child.setwinsize(rows, 100)
        t.screen.resize(rows, 100)
        t.wait_for("Quit", timeout=30)
        t.pump(1)
        for _ in range(21):
            t.child.send("\x1b[B"); t.pump(0.15)
        txt = _until(t, lambda x: "> Remote" not in x)
        assert "> Remote" not in txt, txt
        t.child.send("\x1b[B")
        txt = _until(t, _heading_above_first_item)
        lines = txt.splitlines()
        i = _first_item_line(txt)
        assert "> Remote" in lines[i - 1], txt
    finally:
        t.child.terminate(force=True)

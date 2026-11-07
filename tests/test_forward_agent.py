"""
TODO #63: Install (and G, Promote) asks about ForwardAgent every time, default Yes, in bash and PowerShell.
Seen on Windows: Install never asked (PowerShell had no question; bash asked only for a new Host block).
Other screens keep bash's old rule: ask only for a new block, default No.
The prompt reader is stubbed: it records the question and returns the scripted answer.
"""
import shutil
import subprocess

import pytest

from .screen import BASH32, ROOT

LIBS = ["tui", "ssh-config", "ssh-helpers", "prompts", "ssh-ops"]
PS_LIBS = ["tui", "ssh-helpers", "ssh-config", "prompts", "ssh-ops"]
Q = "Add 'ForwardAgent yes' to Host dev-poc?"


def _home(tmp_path, block_lines=(), with_block=True):
    ssh = tmp_path / ".ssh"
    ssh.mkdir()
    for k in ("dev", "old"):
        (ssh / k).write_text("x")
        (ssh / f"{k}.pub").write_text(f"ssh-ed25519 AAAA {k}\n")
    block = ("Host dev-poc\n    HostName 192.168.0.204\n    User kraid\n"
             + "".join(f"    {l}\n" for l in block_lines) + "\n") if with_block else ""
    (ssh / "config").write_text(block + "Host other\n    HostName 10.0.0.9\n    ForwardAgent no\n")
    return tmp_path


def _bash(home, snippet, answer):
    src = " ".join(f"source {ROOT}/lib/bash/{m}.sh;" for m in LIBS)
    stub = f"read_colored_input() {{ printf 'ASKED: %s\\n' \"$1\" >&2; printf '%s' '{answer}'; }}"
    r = subprocess.run([BASH32, "-c", f'SSH_DIR="$HOME/.ssh"; SSH_CONFIG="$HOME/.ssh/config"; {src}\n{stub}\n{snippet}'],
                       env={"HOME": str(home), "PATH": "/usr/bin:/bin"}, capture_output=True, text=True, timeout=30)
    return r.stdout + r.stderr


def _config(home):
    return (home / ".ssh" / "config").read_text()


def _block(home):
    """dev-poc's block, wherever it is (a new block goes after Host other)."""
    c = _config(home)
    return c[c.index("Host dev-poc"):].split("Host other")[0].rstrip("\n") + "\n"


def _other_untouched(home):
    assert "Host other\n    HostName 10.0.0.9\n    ForwardAgent no\n" in _config(home), _config(home)


def test_install_existing_block_asks_default_yes(tmp_path):
    home = _home(tmp_path, ["IdentityFile ~/.ssh/old"])
    out = _bash(home, "add_ssh_key_to_host_config dev dev-poc 192.168.0.204 kraid always", "")
    assert f"ASKED:   {Q} [Y/n]" in out, out
    assert _block(home) == ("Host dev-poc\n    HostName 192.168.0.204\n    User kraid\n    IdentityFile ~/.ssh/old\n"
                            f"    IdentityFile {tmp_path}/.ssh/dev\n    ForwardAgent yes\n"), _block(home)
    _other_untouched(home)


@pytest.mark.parametrize("line", ["ForwardAgent no", "forwardagent=no", "ForwardAgent yes"])
def test_install_replaces_any_forwardagent_line(tmp_path, line):
    home = _home(tmp_path, [line, "IdentityFile ~/.ssh/old"])
    out = _bash(home, "add_ssh_key_to_host_config dev dev-poc 192.168.0.204 kraid always", "y")
    assert Q in out, out
    block = _block(home)
    assert block.lower().count("forwardagent") == 1 and "    ForwardAgent yes\n" in block, block
    _other_untouched(home)


def test_install_no_leaves_block_as_is(tmp_path):
    home = _home(tmp_path, ["ForwardAgent no", "IdentityFile ~/.ssh/old"])
    out = _bash(home, "add_ssh_key_to_host_config dev dev-poc 192.168.0.204 kraid always", "n")
    assert Q in out, out
    assert "ForwardAgent no" in _block(home) and "yes" not in _block(home), _block(home)


def test_install_asks_even_when_identityfile_is_there(tmp_path):
    home = _home(tmp_path, ["IdentityFile ~/.ssh/dev"])
    out = _bash(home, "add_ssh_key_to_host_config dev dev-poc 192.168.0.204 kraid always", "")
    assert "already exists" in out and Q in out, out
    assert "    ForwardAgent yes\n" in _block(home), _block(home)


def test_install_new_block_asks_default_yes(tmp_path):
    home = _home(tmp_path, with_block=False)
    out = _bash(home, "add_ssh_key_to_host_config dev dev-poc 192.168.0.204 kraid always", "")
    assert f"{Q} [Y/n]" in out, out
    assert _block(home) == (f"Host dev-poc\n    HostName 192.168.0.204\n    User kraid\n    IdentityFile {tmp_path}/.ssh/dev\n"
                            "    ForwardAgent yes\n"), _config(home)


def test_other_screens_existing_block_not_asked(tmp_path):
    home = _home(tmp_path, ["IdentityFile ~/.ssh/old"])
    out = _bash(home, "add_ssh_key_to_host_config dev dev-poc 192.168.0.204 kraid", "y")
    assert "ASKED" not in out, out
    assert "ForwardAgent" not in _block(home)


def test_other_screens_new_block_default_no(tmp_path):
    home = _home(tmp_path, with_block=False)
    out = _bash(home, "add_ssh_key_to_host_config dev dev-poc 192.168.0.204 kraid; echo rc=$?", "")
    assert f"{Q} [y/N]" in out and "rc=0" in out, out
    assert "ForwardAgent" not in _block(home)


def test_install_passes_always():
    src = open(f"{ROOT}/lib/bash/ssh-ops.sh").read()
    assert 'add_ssh_key_to_host_config "$keyname" "$host_alias" "$host_addr" "$remote_user" always' in src


@pytest.mark.skipif(not shutil.which("pwsh"), reason="pwsh not installed")
@pytest.mark.parametrize("mode,with_block,answer,asked,has_yes", [
    ("always", True, "", "[Y/n]", True),
    ("always", True, "n", "[Y/n]", False),
    ("always", False, "", "[Y/n]", True),
    ("new", True, "y", None, False),
    ("new", False, "", "[y/N]", False),
    ("", False, "y", None, False),
])
def test_powershell(tmp_path, mode, with_block, answer, asked, has_yes):
    home = _home(tmp_path, ["ForwardAgent no", "IdentityFile ~/.ssh/old"], with_block=with_block)
    libs = "; ".join(f". '{ROOT}/lib/ps/{m}.ps1'" for m in PS_LIBS)
    stub = f"function Read-ColoredInput {{ param($Prompt, $ForegroundColor) [Console]::WriteLine(\"ASKED: $Prompt\"); '{answer}' }}"
    arg = f" -AskForwardAgent '{mode}'" if mode else ""
    out = subprocess.run(["pwsh", "-NoProfile", "-Command", f"$env:USERPROFILE = '{home}'; {libs}\n{stub}\n"
                          f"Add-SSHKeyToHostConfig -KeyName dev -RemoteHostName dev-poc -RemoteHostAddress 192.168.0.204 "
                          f"-RemoteUser kraid{arg}"], capture_output=True, text=True, timeout=60)
    text = out.stdout + out.stderr
    if asked:
        assert f"ASKED:   {Q} {asked}" in text, text
    else:
        assert "ASKED" not in text, text
    block = _block(home)
    assert ("    ForwardAgent yes\n" in block) == has_yes, block
    assert block.lower().count("forwardagent") <= 1, block
    _other_untouched(home)


# --- Security review fixes (#63): CRLF configs, Match sections, block not found, PowerShell replace, Esc, wording ---

ESC = "<esc>"


def _bash2(home, snippet, answer):
    """Like _bash; answer ESC makes the prompt return 1 (what Esc does)."""
    if answer == ESC:
        stub = "read_colored_input() { printf 'ASKED: %s\\n' \"$1\" >&2; return 1; }"
    else:
        stub = f"read_colored_input() {{ printf 'ASKED: %s\\n' \"$1\" >&2; printf '%s' '{answer}'; }}"
    src = " ".join(f"source {ROOT}/lib/bash/{m}.sh;" for m in LIBS)
    r = subprocess.run([BASH32, "-c", f'SSH_DIR="$HOME/.ssh"; SSH_CONFIG="$HOME/.ssh/config"; {src}\n{stub}\n{snippet}'],
                       env={"HOME": str(home), "PATH": "/usr/bin:/bin"}, capture_output=True, text=True, timeout=30)
    return r.stdout + r.stderr


def _ps(home, cmd, answer):
    """Answer ESC makes the prompt throw OperationCanceledException (what Esc does in PowerShell)."""
    libs = "; ".join(f". '{ROOT}/lib/ps/{m}.ps1'" for m in PS_LIBS)
    body = "throw [System.OperationCanceledException]::new()" if answer == ESC else f"'{answer}'"
    stub = (f"function Read-ColoredInput {{ param($Prompt, $ForegroundColor) "
            f"[Console]::WriteLine(\"ASKED: $Prompt\"); {body} }}")
    r = subprocess.run(["pwsh", "-NoProfile", "-Command", f"$env:USERPROFILE = '{home}'; {libs}\n{stub}\n{cmd}"],
                       capture_output=True, text=True, timeout=60)
    return r.stdout + r.stderr


PS_ADD = ("Add-SSHKeyToHostConfig -KeyName dev -RemoteHostName dev-poc -RemoteHostAddress 192.168.0.204 "
          "-RemoteUser kraid -AskForwardAgent 'always'")
BASH_ADD = "add_ssh_key_to_host_config dev dev-poc 192.168.0.204 kraid always"
needs_pwsh = pytest.mark.skipif(not shutil.which("pwsh"), reason="pwsh not installed")
LANGS = ["bash", pytest.param("ps", marks=needs_pwsh)]


def _run(lang, home, answer, bash_cmd=BASH_ADD, ps_cmd=PS_ADD):
    return _bash2(home, bash_cmd, answer) if lang == "bash" else _ps(home, ps_cmd, answer)


def _crlf_home(tmp_path, with_block):
    home = _home(tmp_path, ["IdentityFile ~/.ssh/old"], with_block=with_block)
    cfg = home / ".ssh" / "config"
    cfg.write_bytes(cfg.read_bytes().replace(b"\n", b"\r\n"))
    return home


@pytest.mark.parametrize("lang", LANGS)
@pytest.mark.parametrize("with_block", [True, False])
def test_crlf_config_edited_in_place_and_kept_crlf(tmp_path, lang, with_block):
    """A Notepad-saved config: no second Host block, the edit lands in the real one, endings stay CRLF."""
    home = _crlf_home(tmp_path, with_block)
    out = _run(lang, home, "y")
    raw = (home / ".ssh" / "config").read_bytes()
    assert raw.count(b"Host dev-poc") == 1, raw
    assert b"\n" not in raw.replace(b"\r\n", b""), raw          # every line ends CRLF
    block = raw.decode().replace("\\", "/").split("Host dev-poc")[1].split("Host other")[0]
    assert "/.ssh/dev\r\n" in block and "    ForwardAgent yes\r\n" in block, (block, out)


@pytest.mark.parametrize("lang", LANGS)
def test_match_section_inside_block_left_alone(tmp_path, lang):
    """ssh ends a Host section at Match: nothing after the Match line is edited, nothing new lands there."""
    home = _home(tmp_path, ["IdentityFile ~/.ssh/old", "Match host x", "    ForwardAgent no", "    IdentityFile ~/.ssh/m"])
    _run(lang, home, "y")
    cfg = _config(home).replace("\\", "/")
    host_part, match_part = cfg.split("Match host x")
    assert match_part.startswith("\n        ForwardAgent no\n        IdentityFile ~/.ssh/m\n"), cfg
    assert "/.ssh/dev\n" in host_part and "    ForwardAgent yes\n" in host_part, cfg


def test_block_not_found_says_so_bash(tmp_path):
    home = _home(tmp_path)
    out = _bash2(home, "_ask_forward_agent ghost y; echo rc=$?", "y")
    assert "not found" in out and "rc=1" in out, out


@needs_pwsh
def test_block_not_found_says_so_ps(tmp_path):
    home = _home(tmp_path)
    out = _ps(home, "Request-ForwardAgent -HostName ghost -DefaultAnswer 'y'", "y")
    assert "not found" in out, out


@needs_pwsh
def test_ps_replaces_only_the_matched_block(tmp_path):
    """Two identical dev-poc blocks: only the first (the one ssh reads) is edited, as in bash."""
    home = _home(tmp_path, ["IdentityFile ~/.ssh/old"])
    cfg = home / ".ssh" / "config"
    first = cfg.read_text().split("Host other")[0]
    cfg.write_text(cfg.read_text() + "\n" + first)
    _ps(home, PS_ADD, "y")
    second = _config(home).split("Host other")[1]
    assert "ForwardAgent yes" not in second and "/.ssh/dev" not in second.replace("\\", "/"), _config(home)


@pytest.mark.parametrize("lang", LANGS)
def test_esc_skips_only_this_question(tmp_path, lang):
    home = _home(tmp_path, ["IdentityFile ~/.ssh/old"])
    out = _run(lang, home, ESC, bash_cmd=BASH_ADD + "; echo AFTER", ps_cmd=PS_ADD + "; 'AFTER'")
    assert "Action cancelled" in out and "AFTER" in out, out
    assert "ForwardAgent" not in _block(home) and "/.ssh/dev" in _block(home).replace("\\", "/"), _block(home)


@pytest.mark.parametrize("lang", LANGS)
def test_wording_names_the_risk(tmp_path, lang):
    home = _home(tmp_path, ["IdentityFile ~/.ssh/old"])
    out = _run(lang, home, "n")
    assert "ForwardAgent yes lets dev-poc use your local SSH keys (e.g. git clone via SSH)." in out, out
    assert "While you're connected, anyone with root on it can use all keys in your agent." in out, out

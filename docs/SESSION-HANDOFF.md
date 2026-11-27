# Session handoff

## How to resume

Read the newest entry below, then `docs/PROGRESS.md`, then continue its open task.

## 2026-10-17 — claude-init adoption

Status: done
- Adopted claude-init via `setup/RETROFIT.md`. Rollback point: `backup/2026-10-17-1959-boilerplate-adoption`.
- TODO list set up (`todo.py init`, categories bash, powershell, tui, ssh-ops, tests, docs).

## 2026-10-17 — TODO #1–#7, #12, #13

Status: done (all in Review, waiting for Ahmad)
- Fixed #1 Esc, #2 hint bars, #3 config parsing, #4 new-key name, #5 F5 title box, #7 host filter, #12 cloud CRITICAL, #13 title. #6: test CT 213 on ho4.
- New test tooling: pyte screen harness `tests/screen.py`; pwsh unit tests in `tests/test_ssh_config_parse.py`; shellcheck installed. tmux not installed (dpkg says not installed).
- Not pushed: `git rev-list --count origin/main..main` commits waiting; cloud users get the fixes only after a push.
- Open: #8 test plan, #9 herdr, #10 cleanup on termination, #11 artificial delays.

## 2026-10-18 — TODO #8–#11

Status: done (in Review, waiting for Ahmad); pushed 2026-10-18 (`c197806`).
- #8 `docs/TEST-PLAN.md` (53 built, 16 partly open, 30 bugs fixed); #9 herdr not reproduced, explicit cursor restore added (unconfirmed); #10 cleanup on every exit; #11 arrow lag 126 → ~20 ms.

## 2026-10-18 — TODO #15 known_hosts

Status: done (in Review, waiting for Ahmad); not pushed
- Answers in the #15 note: pre-connect host key check with `[y/N]` forget-and-retry; Local K/F and Remote O/B items; Remove Host offers to forget the key.
- Security review (security-review-agent) found M1–M3, L1, L2 and a false "done"; all fixed with a regression test each in `tests/test_known_hosts.py`. Open: the hint wording and L3 (see the #15 note).

## 2026-10-19 — TODO #17, #18 (and #19 filed)

Status: done (in Review, waiting for Ahmad); all pushed (`6c5ff3b`).
- #15 hint wording changed to "If you didn't recreate this host, answer N." (Ahmad's choice).
- #17: IdentityFile compared whole (no substring); awk replaces GNU-only `sed \s` (broke key paths on macOS).
- #18: 1Password's `Host * IdentityAgent` block: no conflict, tests only.
- Open: #19 keys that live only in 1Password (Ahmad's MBP); needs a design agreed first. #14 in Inbox.
- Don't run tests while the pre-commit hook runs (TEST.md).

## 2026-10-19 — TODO #14 List Authorized Keys: all users

Status: done (in Review, waiting for Ahmad); not pushed
- Ahmad's answers in the #14 note: ask each time (This user / All users), `authorized_keys` only, grouped by user.
- CT 213: "needs root" path tested live (testuser); root and sudo paths tested locally with fake `id`/`getent`/`sudo`.

## 2026-10-22 — TODO #20 new host name asks for the address

Status: done (in Review, waiting for Ahmad); not pushed
- Doska board `sshdd` holds a one-time copy of the TODO list (19 cards, scripted diff clean). Notes stay the source.
- #20: a name typed in the host picker that isn't in ~/.ssh/config asks for the address (pre-filled with the name);
  Install SSH Key / Add config block default the alias to that name. Answers in the #20 note.
- #24: README alias installers (bash/zsh, PowerShell); answers in the #24 note. zsh not installed here: untested in zsh itself.
- #26: U+009D at a text prompt blanked the screen (read -n1 read bytes); fixed via _wait_key.
- #25: tests run in parallel (pytest-xdist): hook ~20 min → ~2.5 min. Hook is .git/hooks/pre-commit (untracked).
  Lesson #27 → claude-init skill parallel-test-suite.

## 2026-10-23 — TODO #29 alias setup scripts

Status: done (in Review, waiting for Ahmad)
- README "Alias" is now one cloud line per OS running `setup/alias.sh` / `setup/alias.ps1`; flags optional, missing
  values asked (Enter = default), password hidden. Answers in the #29 note. Replaces #24's paste-in blocks.
- #28 Ctrl+\ ignored; #20 address prompt empty (Ahmad's change). All pushed except #29.

## 2026-10-24 — TODO #35 every test, fastest; #36 host-block edit

Status: done (in Review, waiting for Ahmad)
- `make test-all`: all 438 tests pass (402 local, 34 LXC on CT 213, 2 timing) in ~3 min; hook uses --dist worksteal.
- #36: bash _replace_host_block matched block text anywhere ("host a" inside "host a0"); now whole lines only.
- #32 still open (cause unknown; the test now reports the process list).

## 2026-10-26 — TODO #37 Edit Known Hosts, #41 mouse (bash)

Status: done (in Review, waiting for Ahmad)
- #37 S / 📒 Edit Known Hosts (pushed 7778d44).
- #41: click/wheel in every bash screen, like herdr; capture only while an sshdd screen waits for a key; --no-mouse
  and F5 Mouse on/off; setup/alias.sh --no-mouse. PowerShell follow-up: #42. herdr ideas filed: #38-#40.

## 2026-10-30 — Plane (#46), Windows mouse (#42, #48), @mention runs (#47)

Status: done (in Review, waiting for Ahmad)
- TODO list mirrored to Plane project SSHDD (cron sync every 5 min; plane MCP loads in new sessions).
- PowerShell mouse works on Windows (Ahmad, after updating his old local clone); paste guard in both main menus.
- #47: a Plane comment that @mentions the Claude user starts `claude -p` in the repo (claude-init
  `plane_webhook.py`, port 8790, @reboot cron); Plane needed WEBHOOK_ALLOWED_IPS=192.168.0.190/32 on CT 107.
- Open: #49 (PS crash on empty config), #43, #45, #19, #38-#40.

## 2026-10-30 — Mention runs: live session FYI (#50), reply references (#51)

Status: done (in Review, waiting for Ahmad)
- #50: each mention run sends "FYI, no action needed:" to the project's open sessions (SendMessage).
- #51 (claude-init 8f413a4): replies end with `Ref SSHDD-<n>.<k>`; a comment with that ref points the run at that
  reply; every run reads the item's earlier comments. Offline test only; not yet tried live. Receiver PID 334152.

## 2026-11-07 — TODO #63 Install asks about ForwardAgent (bash + PowerShell)

Status: done (in Review, waiting for Ahmad)
- Ahmad (Windows): Install didn't ask. PowerShell never asked; bash only for a new Host block.
- Agreed: Install, G and Promote always ask, default Yes; other screens keep bash's rule (new block, default No).
- tests/test_forward_agent.py (16; 13 fail on the old code); test_remote_ops D1 answers n (Ahmad's pick).
- Review fixes 39f92be: CRLF configs, Match ends a block, PS splice, Esc skips only the question, risk wording. Not run on Windows.

## 2026-11-27 — TODO #64 README clip, #65 menu heading after scrolling up

Status: done (in Review, waiting for Ahmad)
- #64: docs/sshdd.gif (main-menu tour, made-up hosts web-01/nas/10.0.0.x) under the README tagline;
  re-record with `bash scripts/demo/record.sh`. Tools in ~/.local/opt/vhs (VHS 0.12.1, ttyd 1.7.7, static ffmpeg, Playwright chromium link).
- #65 (found by the clip): scrolling back up hid the section heading; bash and PS also waited for the next key before a
  pending full redraw. faa79b1 + b5e21c4. test_esc_cancels 'generated' check no longer breaks on line wrap.

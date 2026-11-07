---
number: 63
title: Install asks about ForwardAgent, in PowerShell too
status: Review
category: ssh-ops
creator: Ahmad
created: 2026-11-07 17:28
kind: todo
latest: '11-07: 0bf097e + 39f92be (review fixes). Install/G/Promote ask every time, default Yes; risk wording; CRLF configs fixed; Match ends a block; PS splices. make…'
description: 'Ahmad (Windows): Install SSH Key on a Remote Machine didn''t ask about ForwardAgent. Found: PowerShell never asks; bash asks only when it creates a new Host block. Answers: always ask, even when the block exists or already has ForwardAgent (yes sets it to yes, no leaves the block as is); default Yes [Y/n]; bash and PowerShell.'
---
## Updates
- **Started 2026-11-07.** Answers: scope Install, G, Promote (Append, Add Config Block, Import keep: new block only, default No; PowerShell gains that too). D1 test answers n. Built in bash + PS; tests/test_forward_agent.py 16 pass (13 fail on old code); make test-all: only D1 failed, fixed, CT 213 remote ops 12/12. Security review running.
- **Started 2026-11-07.** Security review: no critical/high. Ahmad picked all 4 fixes (CRLF configs, error when block not found, Match sections, PS exact replace); Esc = skip this question in both; wording 'Plain + risk': 'ForwardAgent yes lets <host> use your local SSH keys (e.g. git clone via SSH).' / 'While you're connected, anyone with root on it can use all keys in your agent.'
- **Ready for review 2026-11-07.** 0bf097e + 39f92be (review fixes). Install/G/Promote ask every time, default Yes; risk wording; CRLF configs fixed; Match ends a block; PS splices. make test-all 503 pass. Not run on Windows: please try Install there after a push.

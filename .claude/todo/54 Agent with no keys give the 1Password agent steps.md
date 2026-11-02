---
number: 54
title: 'Agent with no keys: give the 1Password agent steps'
status: Review
category: docs
creator: Claude
created: 2026-11-02 14:47
kind: lesson
latest: '11-02: claude-init dcf8263: rule in global/CLAUDE.md.'
description: 'Push failed; Claude said run ssh-add, but his keys are in 1Password''s agent (tests/test_1password_config.py). Rule: exit code 1 means point SSH_AUTH_SOCK at 1Password''s agent.sock, then ssh-add -l, then ssh -A. Place: claude-init global/CLAUDE.md, Forwarded SSH agent.'
---
## Updates
- **Ready for review 2026-11-02.** claude-init dcf8263: rule in global/CLAUDE.md.

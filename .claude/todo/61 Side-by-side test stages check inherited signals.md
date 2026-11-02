---
number: 61
title: 'Side-by-side test stages: check inherited signals'
status: Review
category: tests
creator: Claude
created: 2026-11-02 14:48
kind: lesson
latest: '11-02: claude-init dcf8263: parallel-test-suite skill.'
description: '#35: the LXC stage ran as a background job, ignored SIGINT, 2 Ctrl+C tests failed. Rule: check what signals children inherit; trap INT/TERM so EXIT cleanup runs. Place: parallel-test-suite skill.'
---
## Updates
- **Ready for review 2026-11-02.** claude-init dcf8263: parallel-test-suite skill.

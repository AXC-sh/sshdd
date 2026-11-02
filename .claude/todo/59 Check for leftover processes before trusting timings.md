---
number: 59
title: Check for leftover processes before trusting timings
status: Review
category: tests
creator: Claude
created: 2026-11-02 14:47
kind: lesson
latest: '11-02: claude-init dcf8263: parallel-test-suite skill.'
description: 'Timed-out 10-22 runs left 5 looping subshells (~14 h CPU each) that skewed 10-26 latency tests. Rule: after a killed or timed-out run, pgrep -a for leftovers before measuring. Place: parallel-test-suite skill.'
---
## Updates
- **Ready for review 2026-11-02.** claude-init dcf8263: parallel-test-suite skill.

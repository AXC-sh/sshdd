---
number: 57
title: Mark every timing test serial before the first parallel commit
status: Review
category: tests
creator: Claude
created: 2026-11-02 14:47
kind: lesson
latest: '11-02: claude-init dcf8263: parallel-test-suite skill.'
description: '#25: ''fails only under double load'' was wrong; four hook rounds failed one test at a time. Rule: before switching a suite to parallel, list every time limit or sleep and mark them serial together; no ''load-only'' claim without a real hook run. Place: parallel-test-suite skill.'
---
## Updates
- **Ready for review 2026-11-02.** claude-init dcf8263: parallel-test-suite skill.

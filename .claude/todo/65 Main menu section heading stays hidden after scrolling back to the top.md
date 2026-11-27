---
number: 65
title: 'Main menu: section heading stays hidden after scrolling back to the top'
status: Review
category: tui
creator: Claude
created: 2026-11-27 09:42
kind: todo
latest: '11-27: Follow-up: the first fix missed a taller terminal where the first item stays on screen (only the highlight moved); now each item knows its view top and…'
description: 'Found recording #64 (2026-11-27): Down from Exit wraps to the first item, but the viewport keeps ''> Remote'' (and the blank row above it) scrolled off. Ahmad: fix it first (bash + PowerShell, with a test), then re-record #64 with the wrap kept.'
---
## Updates
- **Started 2026-11-27.**
- **Ready for review 2026-11-27.** Scrolling up shows the section heading (bash + PS); PS also redrew only on the next key when the selection left the screen (fixed). tests/test_menu_scroll.py (2 of 3 fail on the old code). test_esc_cancels: 'generated' check ignores line wrap (a long gw11 temp path split it). make test-all 506 pass.
- **Ready for review 2026-11-27.** Follow-up: the first fix missed a taller terminal where the first item stays on screen (only the highlight moved); now each item knows its view top and a full redraw runs when the view must move; bash also waited for the next key before a pending full redraw (fixed, like PS). Tests at 30 and 35/32 rows (all 4 fail before #65). make test-all 507 pass.

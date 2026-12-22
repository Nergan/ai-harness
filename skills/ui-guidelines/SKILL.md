---
name: ui-guidelines
description: "Prevent layout shifts and common UI/UX regressions when building, editing, or reviewing any user interface (Web, Flutter, mobile, desktop). Use when creating or auditing screens, forms, validation errors, loading states, lists, or responsive layouts."
---

# UI Guidelines & Layout Stability

Build predictable interfaces that never jump unexpectedly, break on real content, or leave users guessing about state.

## 1. Zero Unexpected Layout Shift (Top Priority)

- **Reserve space in flow:** Error text, validation hints, status labels, or badges adjacent to inputs and buttons must occupy pre-allocated space (`min-height` or a fixed error slot in CSS; `SizedBox` / fixed height or `InputDecoration(helperText: ' ')` in Flutter) so showing or clearing them never pushes neighboring controls.
- **Render transient feedback out of flow:** Send failures, network errors, and temporary status alerts belong in an overlay layer (`position: absolute`, popover, or toast in Web; `Stack`, `Overlay`, or `SnackBar` in Flutter), never inserted directly into a `Column` or `flex` flow.
- **Lock dynamic dimensions:**
  - Set explicit sizes or aspect ratios on images, icons, and loading skeletons before content loads.
  - Use tabular numerals (`font-variant-numeric: tabular-nums` in CSS; `FontFeature.tabularFigures()` in Flutter) for live counters, timers, and changing numbers so widths do not jitter.
  - On Web, prevent scrollbar jumps (`scrollbar-gutter: stable`) and match fallback font metrics where custom fonts load.

## 2. State Completeness & Content Resilience

- **Handle all four states:** Explicitly design **empty**, **loading**, **error** (explain what failed and give a clear recovery action, never fail silently), and **success** states.
- **Prevent text overflow & clipping:** Long user strings, filenames, URLs, and localized copy (e.g., Russian labels longer than English) must wrap or ellipsize cleanly (`min-width: 0` in CSS flex/grid children; `Expanded`/`Flexible` with `TextOverflow.ellipsis` in Flutter) without breaking cards or buttons.
- **Guard submits & destructive actions:** Show pending state and prevent double-submission during async operations; require explicit confirmation before irreversible actions.

## 3. Input, Focus & Viewport Ergonomics

- **Respect narrow screens & virtual keyboards:** Keep primary actions usable on narrow viewports without accidental horizontal scroll; on mobile/Flutter, account for safe areas and on-screen keyboards (`viewInsets`) so inputs and errors stay visible.
- **Controls & accessibility:** Keep tap/click targets comfortably sized, provide distinct hover/pressed/disabled/focus states, and preserve logical keyboard/focus navigation.

## 4. Verification

Do not sign off on UI changes from static code reading alone. Inspect the rendered UI across states (empty, loading, error, long text, narrow and wide viewports) and check browser console or Flutter layout/overflow logs before declaring the task done.
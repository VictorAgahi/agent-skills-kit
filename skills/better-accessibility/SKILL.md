---
name: better-accessibility
description: Reviews and fixes keyboard and focus behavior, ARIA, accessible names, forms, screen-reader announcements, motion and zoom against WCAG 2.2. Use when building or reviewing web UI that must meet WCAG 2.2 A/AA: forms, dialogs, custom widgets, focus handling or a full accessibility audit with criterion-cited findings.
tags: frontend
---

# Accessibility

Review and fix semantics, keyboard and focus, accessible names, forms, announcements, motion and zoom; report each failure against the WCAG criterion it breaks, fix it in the project's styling system. A review is two walks: keyboard only (every flow completes without a mouse), then screen reader (every control announces name, role and state). When unsure, take the platform default over a rebuild, and remove ARIA rather than add it. Contrast measurement and color fixes: `better-colors`; label, error and alt-text wording: `better-writing`.

**Criteria, not conventions.** A finding cites a WCAG 2.2 A or AA criterion by number, a task an assistive-technology user cannot complete, or an escalation trigger of [reporting.md](reporting.md). Everything else is a recommendation, never `HIGH`: AAA, APG conventions, the one-`<h1>` outline, validate-on-submit, the 44px and 40px targets. Thresholds below are exact; larger targets are heuristics, so keep an established, usable density.

## Semantics and focus

- Native elements first: `<button>` for actions, `<a href>` for navigation (Cmd/Ctrl/middle-click must work), never `<div onClick>`. Landmarks and button vs link: [semantics-and-aria.md](semantics-and-aria.md).
- Native `disabled` for a truly unavailable control; `aria-disabled="true"` only when it must stay focusable, with pointer, keyboard and form behavior blocked in code and the state styled.
- Style `:focus-visible`, not `:focus`; prefer the browser's ring. A custom ring uses a focus token and reaches 3:1 against every adjacent color (1.4.11), `currentColor` included; 2px solid with 3:1 change is the 2.4.13 AAA target. No `outline: none` without a verified replacement; keep system colors in forced-colors mode.
- A focused element is never fully hidden behind sticky chrome (2.4.11): pad the scroller by its height.
- Every pointer interaction has a keyboard path, per the APG: Escape closes overlays, arrows move inside composite widgets, Tab between widgets, Enter and Space activate. Only `tabindex="0"` and `"-1"`; roving tabindex in composite widgets; `aria-activedescendant` where focus must stay in an input (combobox). Key maps: [focus-and-keyboard.md](focus-and-keyboard.md).
- Dialogs: prefer `<dialog>` with `showModal()` (inert background, Escape). A custom overlay sets `inert` on the background and `role="dialog"` `aria-modal="true"` on itself. Move focus in on open, back to the trigger on close.
- Client-side route changes: update `document.title` and move focus to the new view's `<h1>` or `<main>`.

## Targets

2.5.8 AA: 24x24 CSS px, or one of its exceptions; aim for 44x44 on touch and 40x40 on desktop where density allows, extending with a pseudo-element. Extended areas never overlap; decorative layers get `pointer-events: none`. Every drag has a single-pointer alternative (2.5.7). Details: [hit-areas.md](hit-areas.md).

## Forms

- Every input has a `<label for>` or wrapping `<label>`; a placeholder is never a label; label and control share one hit target.
- Fields about the user get a valid `autocomplete` token, a descriptive `name`, and the `type`/`inputmode` for the right keyboard. Never block paste.
- Validate on submit, never by disabling submit until valid (exception: a destructive confirmation whose label states its one requirement, such as typing the name). Failing fields get `aria-invalid="true"` and `aria-describedby` to the inline error; focus the first invalid field. Submit during a request: [forms.md](forms.md).

## Names, color, structure

- Icon-only buttons get a descriptive `aria-label`; visible label text appears in the accessible name; `aria-hidden="true"` only on decorative, never focusable, elements.
- Color is never the only cue (1.4.1). Contrast: text 4.5:1 (1.4.3); large text (24px, or 18.67px bold) 3:1; component boundaries, states and meaningful graphics 3:1 (1.4.11); inactive controls and logos exempt. Measure with `better-colors`; report the failing pair and criterion, change colors only if asked.
- Headings describe their sections and form a coherent outline; one visible primary `<main>`; a "Skip to content" link first when repeated navigation precedes it.
- Alt text by purpose: decorative `alt=""`, informative describes the meaning, functional describes the action. Table: [screen-readers.md](screen-readers.md).

## Announcements

`aria-describedby` for field validation; a polite `role="status"` region for untied updates (toasts, result counts); `role="alert"` only for urgent untied errors. A repeated polite announcement needs a stable empty region rendered before its text changes. Inserted alerts vary by screen reader: test the ones you target. See [screen-readers.md](screen-readers.md).

## Motion, time, zoom

- Movement, scale and blur only inside `@media (prefers-reduced-motion: no-preference)`; fades, spinners, instant state changes and a brief press scale may stay outside. Under reduced motion, cross-fade instead of slide or scale; no parallax or autoplay.
- Moving, blinking or scrolling content over 5 seconds, and any auto-updating content, needs a visible pause (a frequency control counts, 2.2.2). Toasts with an action or an error stay until dismissed.
- Text survives 200% resize (1.4.4); reflow at 320px without horizontal scroll (1.4.10); text containers use `min-height`, not `height`. Never `maximum-scale=1` or `user-scalable=no` (fix iOS input zoom with 16px inputs). See [motion-and-zoom.md](motion-and-zoom.md).

## Before you finish

| Pattern | Fix |
| --- | --- |
| `outline: none` / `outline-none` / `outline-hidden` with no `focus-visible` replacement | Restore the ring or add a verified one |
| `<div onClick` / `<span onClick` | `<button>`, or `<a href>` when it navigates |
| `role="button"` or `role="tab"` without `onKeyDown` | Native element, or the APG key map |
| Positive `tabindex` | Fix DOM order, use `0` |
| `overflow: auto` on a container with no focusable child | `tabindex="0"`, `role="region"` and a name, or the keyboard cannot scroll it (2.1.1) |
| `disabled={!isValid}` on submit | Keep enabled, validate on submit |
| `{msg && <div role="status">`, region mounted with its text | Render the empty region first |
| `aria-live="assertive"` on a success toast | `role="status"` |
| `<img` without `alt` | `alt=""` if decorative, else describe the purpose |
| `aria-label` omitting the visible label | Start the name with the visible text |
| `aria-hidden` on an ancestor of a button, link or input | Remove it, or make the subtree inert |
| `maximum-scale=1` / `user-scalable=no` | Remove it |
| Tooltip on a natively `disabled` control | Text beside it, or `aria-disabled` |
| Drag with no button alternative | Single-pointer path to the same result |

**Verification.** Without a browser: names on every interactive element, keyboard handlers on non-native controls, focus styles, reduced-motion guards, labels bound to inputs. With one: tab each flow, read computed names and roles in the accessibility tree, see a focus indicator at every stop, run an automated audit. Report anything not run as `Not verified`. A standalone review takes its severity ladder and format from [reporting.md](reporting.md).

---
name: better-writing
description: Writes and reviews interface copy, from labels and errors to empty states and confirmations, so it matches the product's voice and tells people what to do next. Use when writing or reviewing UI strings: button and link labels, error messages, empty states, confirmation dialogs, status toasts, plurals or locale files.
tags: frontend, general
---

# Interface copy

Write and review labels, errors, empty states and confirmations in the product's existing voice, and flag copy that misleads or leaves people without a way forward. A deliberate brand voice is not a defect: raise a departure from plain language only when it creates inconsistency, ambiguity, translation risk or a tone the stakes do not support. Taste is not a finding. Rendering (text-transform, truncation), room for translations and error markup belong to other skills (`better-accessibility` for accessible names and announcements).

## Inventory first

1. Find where copy lives: the translation call (`t(`, `i18n.`, `<FormattedMessage`, `$t(`) and its locale files (`locales/**/*.json`, `messages/*.json`, `*.po`, `*.strings`); copy may also come from a CMS or the API.
2. List the noun for each object and the verb for each action ("project" or "workspace", "Delete" or "Remove").
3. Note the case per element type and any voice or content style guide.

New copy uses those terms. A synonym is a finding only where the same thing gets two names: "Archive" in the menu is not "Move to storage" in the toast. A flow keeps one vocabulary ("Get started", then "Continue" or "Next", then "Done").

## Voice

- Tone follows the stakes: warm for success, onboarding and empty states; neutral for routine actions and settings; calm and plain for errors and destructive confirmations; serious and explicit for data loss and security.
- "You", not "the user". In errors, "we" reads as deflection: "Unable to load content. Check your connection and try again." Possessives sparingly ("Favorites"); never "My account" beside "Your settings".
- Words a tired reader gets on the first pass; no idioms or humor that will not translate; no needless gender; "tap" on touch, "click" with a pointer, "select" for both.
- One capitalization policy per element type, sentence case by default.

## Strings

- Build strings whole: one message with placeholders, never fragments around a variable; locale plural rules, not `n === 1 ? "" : "s"` (many languages have more than two forms); numbers, dates and lists through `Intl`. Recipes: [plurals](patterns.md#plurals-and-placeholders), [locale formatting](patterns.md#locale-formatting).
- Buttons start with a verb naming the action ("Save draft", "Delete project"), icon-only buttons included: the accessible name is the action, never the glyph.
- Link text makes sense out of context: "Read the billing docs", never "Click here"; suffix every "Learn more" ("Learn more about exports").
- Toggles describe the ON state ("Send read receipts"). Link straight to a referenced setting instead of describing the path.
- Placeholders show a realistic example in the accepted format (`name@example.com`, `DD/MM/YYYY`), never an instruction.

## Errors

An error is an instruction next to the field that failed: "Choose a password with at least 8 characters", not "That password is too short"; "Enter a date as DD/MM/YYYY", not "Invalid date". No blame, no "oops", no exclamation marks; phrase hints positively; show a known requirement as helper text before input. An error that keeps firing calls for a redesign so it cannot happen.

## Destructive actions

Prefer undo for reversible, frequent actions (archive, move, delete to trash): act at once, offer "Project archived. Undo". Confirm first when the action is irreversible, affects other people or destroys many items:
- Title names action and object: "Delete 'Q3 report'?", never "Are you sure?".
- Body says what is lost and cannot be recovered, with counts.
- Buttons are verb plus object (`Delete project`, `Cancel`), never `Yes` / `No`.
- For an account, workspace or repository, the person types the object's name.

Templates: [destructive flows](patterns.md#destructive-flows).

## Empty and status states

An empty state says what the place is, how to fill it, and offers one next action ("No projects yet. Projects keep your tasks and files together. [Create a project]"), not "No results." A filtered one names the query and offers an exit ("No results for 'quarterly'. Clear filters"). Never park persistent information there: it vanishes once content exists. Loading, saving and success copy: [status copy](patterns.md#status-copy).

## Before you finish

| Detection pattern | Fix |
| --- | --- |
| `Click here`, a link reading `here`, two identical `Learn more` | Name the destination |
| `Oops`, `Something went wrong` or `!` in an error | What failed and the next step |
| `" + n + "`, a template literal holding a fragment, `=== 1 ? "" : "s"` | One message with a plural argument |
| `>OK<`, `>Yes<`, `>No<` on a dialog button | Verb plus object |
| `Are you sure` | Name the action and the object |
| `successfully` | Cut it: "Changes saved" |
| `Please` in a routine instruction | Cut it |
| Toggle label starting `Don't`, `Disable`, `Hide` | Describe the ON state |
| `aria-label="Trash"`, `"Close icon"`, `"X"` | Name the action: "Delete project", "Close dialog" |
| `toLocaleDateString()` without locale, a date from `getMonth()` | `Intl.DateTimeFormat` with the user's locale |
| `Save Changes` beside `Discard changes` | One case per element type |

Verify every label against the action it invokes, every error for a stated fix, every term against the inventory; read locale files as well as components. Strings from a server or CMS you could not see are reported as `Not verified`. A standalone review takes its severity ladder and format from [reporting.md](reporting.md).

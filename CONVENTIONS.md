# Conventions of the apps

Ben's decisions that hold in **every** app on the kit (GetDone, Project, Focus,
Calendar, Mail, Meals, Inventory, CV; Dictée excluded). Read this before
touching an app's interface. Each app keeps its own look: these rules are
about behaviour and quality, not about looking the same.

A decision has a number, a date, the kit piece that carries it (if any) and an
adoption line: ✓ done, ✗ to do, – does not apply, ? not checked yet. An empty
or ✗ box is a debt: the next pass on that app pays it.

## How changes are made

**One fix, every app.** A problem fixed in one app is a question for all the
others: if it can happen there, it becomes a decision below (and, when it is
code, a kit piece), and every app gets a box.

**A batch of changes** (Ben sends a list for several apps):

1. *Sort* — the supervisor splits the list into shared items (kit + a new
   decision here) and items of one app; questions to Ben go in one message.
2. *Kit* — the supervisor alone changes the kit, tests it, tags one release.
   Never several agents in the kit at once.
3. *Apps* — by default the supervisor does them itself, one after the other,
   in this conversation (cheaper than agents re-reading everything). Agents
   only for a big batch (real code in 3+ apps): one **Sonnet** agent
   (`model: sonnet`) per app *that has items*, never one per app by default;
   the supervisor (Opus) keeps the kit, the brief and the harmonisation.
   Per app: bump the kit, do its items, check **the decisions of the batch**
   (the full audit against every decision is done only when Ben asks).
   Before/after screenshots of the views touched only (desktop 1600×900 and
   phone 390×844, light; dark too when colours changed;
   `~/Dev/Harmonisation/tools/`), Go + JS + e2e tests, signed commit, push.
   An agent's report lists: done, deviations, boxes changed, and *problems
   found that another app may have*.
4. *Harmonise* — the supervisor merges the reports: a problem seen in one
   app is looked for in the others (new decision, kit fix, second round of
   another pass if needed), screenshots of the same component across apps are
   compared, this file's boxes are updated, then one `nix flake update` of
   the apps in Nixos-Server. Ben rebuilds.

**Small change to one app** (outside a batch): same rules, no agents. Before
committing, grep the other apps for the same problem; if found, add a
decision with ✗ boxes rather than leaving it unknown.

## Ways of working (unchanged since the harmonisation)

- Kit releases: tagged, signed, `go get github.com/bhr-tools/kit@vX && go mod vendor` in each app.
- Something two apps need goes into the kit; nothing is copied from one app to another, nothing of an app goes into the kit (no screens, no business components).
- SQL migrations: never edit a published one, add one.
- Visible UX change that is not in Ben's list (new keys, new navigation): describe it to Ben first. Plumbing is done without asking.
- Fix *as Ben would*: for every screen touched, ask whether it is the simplest and most usable, don't just reproduce what was there.
- Commits signed; on bhr-tools repos the Claude trailer is fine.

## Decisions

Boxes as of 2026-12-01, after the first batch (kit v0.1.22 everywhere).

| # | Date | Decision | Kit | GetDone | Project | Focus | Calendar | Mail | Meals | Inventory | CV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 | 11-25 | `u` = undo (stack of 50, pushed before the server answers); deleting something undoable asks no confirmation | undo.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D2 | 11-25 | Keys in kit tables, `?` help generated, `/` search, Esc clears | keys.js, help.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D3 | 11-25 | No shortcut that exists in a single app (open questions for Ben below) | – | ✓ | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ | ✗ |
| D4 | 11-25 | Dark = Rosé Pine main, light = Dawn; accent pine (light) / foam (dark) | base.css | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D5 | 11-23 | Interface and code in English; editing in modal dialogs (Esc closes), never panels unfolding in a list | overlay.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D6 | 11-26 | Reorder = drag with one insertion line (no arrows, no row outline); as in Todoist the dragged row leaves the list while dragged (12-03), so the line never crosses it | sortable, dropgaps.js v0.1.25 | ✓ | ✓ | – | – | ✓ | ✓ | – | ✓ |
| D7 | 11-26 | One exit, at the bottom: a dialog with a footer (Cancel / Done) has no × nor Back at the top (kit, desktop and phone); a form's buttons go in the kit `footer`, not in its body; phone: no gesture duplicating a tap | overlay.js v0.1.22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ top actions | ✓ | ✓ |
| D8 | 11-25 | Phone: tab bar + pushed pages + swipe-back, full-screen editing | tabbar.js, overlay.js | ✓ | ✗ project page | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| D9 | 11-12 | Group edits: Ctrl / Shift+click select, bottom bar of actions (phone: ⋯ → Select) wherever a list of items can be edited | select.js, selbar.js | ✓ | ✗ steps | ✓ | – | ✓ | ✗ | ✓ | ✓ |
| D10 | 12-01 | Digit keys are the AZERTY keys without Shift; declare `keys: ['1']` or `digit: true`, the kit matches `&` and shows `&` (ranges written out). Titles and hints use `displayKey`, never a digit typed by hand | keymap.js v0.1.21 | ✓ | ✓ | ✓ | – | ✓ | ✓ | ✓ | ✓ |
| D11 | 12-01 | Dates and times: kit `dateField` / `monthCalendar` + `timeField`, never a native input. Minimal: no Today / Next week shortcuts. Time: GetDone optional, Focus and Calendar required. A field about the past (search, log) takes `past: true` | datefield.js v0.1.21 | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | ✓ |
| D12 | 12-01 | A scrollbar appearing never moves a header or its buttons: `scrollbar-gutter: stable` on the element that scrolls (`html` when the page scrolls) | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D13 | 12-01 | Bars and gauges have rounded ends (same radius both sides), never a square start (Inventory: square on purpose) | – | – | ✓ | ✓ | ✓ | – | – | – | ✓ |
| D14 | 12-01 | Expanding one card of a row expands the whole row (no half-empty row), with one button under the row, never one per card (a phone, one card per row, keeps it in the card) | – | – | ✓ | – | – | – | – | – | – |
| D15 | 12-01 | No leftover of the old Assistant (connect flow, "Connected apps", read tokens, texts, icons) | – | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D16 | 12-01 | Nothing overflows: a label never leaves its column or overlaps a grid, a title in a fixed box is clamped to whole lines, a table never makes a phone page wider than the screen (ellipsis, `min-width: 0`) | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D17 | 12-01 | A named thing (project) gets the next colour of the kit palette at creation, stored, and keeps it wherever it is drawn (mixed with `--text` on Dawn when it carries meaning) | palette (Go) | – | ✓ | ✓ | – | – | – | – | – |
| D18 | 12-01 | Phone: the main "add" of a view is the kit's round `.fab` (bottom right, above the tab bar); toasts leave it free | nav.css v0.1.22 | ✗ own copy | ? | ✗ own copy | ✗ own copy | ? | ✗ own copy | ✗ tab (Ben) | – |
| D19 | 12-01 | An app whose phone tab bar is not the kit's height sets `--tabbar-h` (toasts, selection bar, `+` sit above it) | base.css | ? | ? | ✓ | ? | ? | ? | ✓ | – |
| D20 | 12-01 | Keyboard hints ("Press a to add…") are not shown on phones | – | ? | ? | ? | ? | ? | ✗ | ? | – |
| D21 | 12-01 | Tests never depend on today's date or weekday (fixed clock or relative dates); AZERTY keys in Playwright are sent as `KeyboardEvent` through `page.evaluate` | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D22 | 12-01 | Everything in a dialog footer is centred vertically: a status or a count beside the buttons sits on their middle line, not at the top | overlay.css v0.1.24 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D23 | 12-03 | Search filters: on a computer, right under the search field (results update as they change); on a phone, a full-page Filters dialog from a Filters button, the filters in use as removable chips under the field | – | – | – | – | ✗ phone page | ✓ | – | – | – |
| D24 | 12-03 | Search filters on a computer: fixed lines whatever the width (toggles in a first column, fields in a second, both aligned), every control of a line the same height, nothing moves when a filter is switched on (no bold on the active toggle, a field shown in its own place). Checked by an e2e layout test over widths 769–1920 and phones (Mail: `tests/e2e/layout.py`) | – | – | – | – | ✗ | ✓ | – | – | – |
| D25 | 12-04 | Every change can be undone, not only deletions: a date, a move (to another day, list, project, folder), a field edited, a check, a reorder, a group edit each push a kit `undo` entry (toast with Undo + `u`). Only what truly leaves the app (a mail sent) asks to confirm instead | undo.js | ? | ? | ? | ? | ? | ? | ? | ? |
| D26 | 12-04 | Done items serve "what is left", not a log: checking one removes it from "now" views at once (the Undo toast brings it back); where a list keeps them, they sit after the open items, one dim line no taller than an open one, not draggable, and can be unchecked | – | ? | ? | ? | ? | ? | ? | ? | ? |
| D27 | 12-04 | Details of an item read in a list (note, links): a click on the item unfolds them, no separate button; one item unfolded at a time (another click moves it), all folded when leaving the page. Editing stays in a dialog (D5) | – | ? | ? | ? | ? | ? | ? | ? | ? |
| D28 | 12-04 | Dropping onto a container (a day, a project): its header takes the accent tint and the insertion line shows where the item lands; no dashed outline, no tint over the container's own controls (Add task) | – | ? | ? | ? | ? | ? | ? | ? | ? |

## Open questions for Ben (2026-12-01)

- "New": `a` (GetDone, Meals, Calendar, Inventory) or `n` (CV, Project, Focus)?
- Move a selected thing: `J` / `K` everywhere (CV uses Alt+j / Alt+k)?
- Calendar's own keys: `g` (go to a date; `gg` is "top" elsewhere), `y` / `p`, `d` / `w` / `m` views. Project's: `z`, `,`, `E`. GetDone: add `x` as Space for select, as elsewhere?
- Project on phones: open a project as a pushed page with swipe-back (D8)? Group selection of steps (D9; Space is "Done" there)?
- Meals: group selection on Recipes / Shopping (D9; Space ticks an item)? Validate / Done at the top of the phone header (D7)?
- Inventory: "+ Add" is a tab of the phone bar, not a round + (D18).
- Phone: a sheet (date calendar, menus) closes with an × at its top and a tap outside; a page without a footer (help, settings) has Back at the top plus swipe-back. Keep, or a bottom bar everywhere (D7)?

## Pending after the 2026-12-01 batch

Round 2 is committed in every app on kit v0.1.23 (Go, JS and e2e tests green)
and deployed through the flake, but it was not reviewed on screen and its
reports were never merged. The next pass on an app: before/after screenshots
of the views it changed (`~/Dev/Harmonisation/tools/`), then fill the D18–D20
boxes above (? → ✓/✗). Focus's e2e month-move step is flaky (the project menu
sometimes still covers "Move").

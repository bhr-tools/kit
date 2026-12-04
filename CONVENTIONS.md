# Conventions of the apps

Ben's decisions that hold in **every** app on the kit (GetDone, Project, Focus,
Calendar, Mail, Meals, Inventory, CV; Dictée excluded). Read this before
touching an app's interface. Each app keeps its own look: these rules are
about behaviour and quality, not about looking the same.

A decision has a number, a date, the kit piece that carries it (if any) and an
adoption line: ✓ done, ✗ to do, – does not apply, ? not checked yet. An empty
or ✗ box is a debt: the next pass on that app pays it.

## The goal of each app comes first

Ben builds one simple, efficient app per precise need, rather than one app
that does everything. Every change starts from the app's goals below: the UX
is thought for the short term (pleasant to use today, the same gestures in
every app) but always serves these goals. A feature, a view or a detail that
serves none of them is left out. Each view serves its app's goal: "show what
is left, not what was done" holds strictly for Project, not for every app
(Focus shows what was done on purpose, Mail archives, …).

Each app has 1 to 5 goals here; changing them is Ben's call.

| App | Goals |
|---|---|
| GetDone | 1. Capture a task in seconds, offline, in plain words (Quick Add). 2. See what to do today and in the next days, nothing else. 3. Organise without limits (nested projects and tasks) but without bloat: no gamification, no scores, no stressful notifications. 4. Everything by keyboard (Vim) on a computer, by thumb on a phone. |
| Project | 1. Know what keeping every date asks, in hours a day, so the work is spread rather than left to the last moment. 2. Each morning, see the few projects that ask the most and the next step of each. 3. Split a project into next steps and link steps across projects; replanning is done by /project (Claude Code), not in the app. |
| Focus | 1. Start a Pomodoro or a stopwatch on a project in one gesture. 2. Measure the time really spent per project (read by Project). 3. Statistics that tell the reality: how much, when, and how it evolves; oriented towards progress, nothing in red, nothing that judges. |
| Calendar | 1. Time blocking: draw, move, resize a block directly on the grid. 2. One set of calendars, live on every device (CalDAV), with read-only subscriptions. 3. No Google account: the data lives on Ben's server. |
| Mail | 1. Get through the inbox fast: done means archived. 2. All accounts in one place, one at a time. 3. Read safely: no tracking, remote images only on demand. |
| Meals | 1. Plan the next seven days' lunches and dinners in a few taps. 2. Get the shopping list of what was just planned, by aisle. 3. Recipes are a title and ingredients, nothing more. |
| Inventory | 1. Type a slot (`A-12`) to see what it holds; type what you look for, even half-remembered, to find its slot. 2. Keep a record of the gear. 3. Read like a datasheet: dense, contrasted, square. |
| CV | 1. One bank of facts (FR/EN) from which every CV and letter is built. 2. Send an application quickly: a CV of one page, a letter, the ATS check. 3. Follow the applications. 4. Publish the general CV to the personal site. |

*Draft written from the READMEs on 2026-12-04, to be corrected by Ben.*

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

Boxes as of 2026-12-04. Numbers are never reused. Merged on 12-04: D14 and
D27 into D5, D25 into D1; D15 (no leftover of the old Assistant) dropped,
done everywhere; D12, D13, D16 and D22 moved to the checklist below.

| # | Date | Decision | Kit | GetDone | Project | Focus | Calendar | Mail | Meals | Inventory | CV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 | 12-04 | Everything can be undone: `u` and an Undo toast (kit `undo`, stack of 50, pushed before the server answers) for every change, not only deletions — a date, a move (another day, list, project, folder), a field edited, a check, a reorder, a group edit. A dialog saved = one undo, whatever the number of fields. Deleting asks no confirmation; only what truly leaves the app (a mail sent, an access token revoked) asks to confirm | undo.js | ? | ✓ | ? | ? | ? | ? | ? | ? |
| D2 | 11-25 | Keys in kit tables, `?` help generated, `/` search, Esc clears | keys.js, help.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D3 | 12-04 | One action, one key: the same action has the same key in every app, and a key shared by the apps never means something else in one of them. An action that exists in one app only may have its own key, if it collides with no shared one | – | ✓ | ? | ✓ | ✗ `g` vs `gg` | ✓ | ✓ | ✓ | ✗ Alt+j/k |
| D4 | 11-25 | Dark = Rosé Pine main, light = Dawn; accent pine (light) / foam (dark) | base.css | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D5 | 12-04 | A click (Enter) opens an item. If what it holds is short to read (a note, links), it unfolds in place: no separate button, one item unfolded at a time (opening another folds the first), all folded when leaving the page. Otherwise, and always to edit, it opens in a modal dialog (Esc closes), never a panel unfolding in a list. A row of cards unfolds as a whole, with one button under the row (a phone, one card per row, keeps it in the card). Interface and code in English | overlay.js | ? | ✓ | ? | ? | ? | ? | ? | ? |
| D6 | 11-26 | Reorder = drag with one insertion line (no arrows, no row outline); as in Todoist the dragged row leaves the list while dragged (12-03), so the line never crosses it | sortable, dropgaps.js v0.1.25 | ✓ | ✓ | – | – | ✓ | ✓ | – | ✓ |
| D7 | 12-04 | One exit, at the bottom, everywhere: dialogs, sheets (date calendar, menus) and pages without a footer close from the bottom (Cancel / Done, or a bottom bar) or by a tap outside; never a × or a Back at the top. A form's buttons go in the kit `footer`, not in its body. Phone: no gesture duplicating a tap (swipe-back stays, it duplicates no button) | overlay.js | ✗ sheets × | ? | ? | ? | ? | ✗ top actions | ? | ? |
| D8 | 11-25 | Phone: tab bar + pushed pages + swipe-back, full-screen editing | tabbar.js, overlay.js | ✓ | ✗ project page | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| D9 | 11-12 | Group edits: Ctrl / Shift+click select, bottom bar of actions (phone: ⋯ → Select) wherever a list of items can be edited | select.js, selbar.js | ✓ | ✗ steps | ✓ | – | ✓ | ✗ | ✓ | ✓ |
| D10 | 12-01 | Digit keys are the AZERTY keys without Shift; declare `keys: ['1']` or `digit: true`, the kit matches `&` and shows `&` (ranges written out). Titles and hints use `displayKey`, never a digit typed by hand | keymap.js v0.1.21 | ✓ | ✓ | ✓ | – | ✓ | ✓ | ✓ | ✓ |
| D11 | 12-01 | Dates and times: kit `dateField` / `monthCalendar` + `timeField`, never a native input. Minimal: no Today / Next week shortcuts. Time: GetDone optional, Focus and Calendar required. A field about the past (search, log) takes `past: true` | datefield.js v0.1.21 | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | ✓ |
| D17 | 12-01 | A named thing (project) gets the next colour of the kit palette at creation, stored, and keeps it wherever it is drawn (mixed with `--text` on Dawn when it carries meaning) | palette (Go) | – | ✓ | ✓ | – | – | – | – | – |
| D18 | 12-01 | Phone: the main "add" of a view is the kit's round `.fab` (bottom right, above the tab bar); toasts leave it free | nav.css v0.1.22 | ✗ own copy | ✓ | ✗ own copy | ✗ own copy | ? | ✗ own copy | ✗ tab (Ben) | – |
| D19 | 12-01 | An app whose phone tab bar is not the kit's height sets `--tabbar-h` (toasts, selection bar, `+` sit above it) | base.css | ? | ✓ | ✓ | ? | ? | ? | ✓ | – |
| D20 | 12-01 | Keyboard hints ("Press a to add…") are not shown on phones | – | ? | ✓ | ? | ? | ? | ✗ | ? | – |
| D21 | 12-01 | Tests never depend on today's date or weekday (fixed clock or relative dates); AZERTY keys in Playwright are sent as `KeyboardEvent` through `page.evaluate` | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D23 | 12-03 | Search filters: on a computer, right under the search field (results update as they change); on a phone, a full-page Filters dialog from a Filters button, the filters in use as removable chips under the field | – | – | – | – | ✗ phone page | ✓ | – | – | – |
| D24 | 12-03 | Search filters on a computer: fixed lines whatever the width (toggles in a first column, fields in a second, both aligned), every control of a line the same height, nothing moves when a filter is switched on (no bold on the active toggle, a field shown in its own place). Checked by an e2e layout test over widths 769–1920 and phones (Mail: `tests/e2e/layout.py`) | – | – | – | – | ✗ | ✓ | – | – | – |
| D26 | 12-04 | In a to-do list (tasks, steps, shopping), done items serve "what is left", not a log (an app whose goal is what was done, like Focus, is not concerned): checking one removes it from "now" views at once (the Undo toast brings it back); where a list keeps them, they sit after the open items, one dim line no taller than an open one, not draggable, and can be unchecked. No counter of what was done | – | ? | ✓ | ? | ? | ? | ? | ? | ? |
| D28 | 12-04 | Dropping onto a container (a day, a project): its header takes the accent tint and the insertion line shows where the item lands; no dashed outline, no tint over the container's own controls (Add task) | – | ? | – | ? | ? | ? | ? | ? | ? |
| D29 | 12-04 | Empty and error states: an empty view says in one line what will appear there and offers its main action (never a blank page); a failed action says what failed in an error toast, keeps what was typed, and its change is not shown as done; loading never shows a blank page (last known data first) | errors.js | ? | ? | ? | ? | ? | ? | ? | ? |
| D30 | 12-04 | Offline: the app opens and reads from the last copy on the device; changes made offline are kept on the device and sent when the connection returns (kit `offline` + `sync`), in order, without losing any; one discreet indicator says it is offline or has changes waiting, nothing blocks. Where it cannot apply (sending a mail, a live CalDAV write), the action says it needs the connection | offline, sync | ✓ | ? | ✗ next pass | ? | – | ✓ | ? | ? |

## Checklist before delivering (every app, every change)

Quality checks, not choices: they are verified on the screenshots of the
views touched, not tracked per app.

- A scrollbar appearing never moves a header or its buttons: `scrollbar-gutter: stable` on the element that scrolls (`html` when the page scrolls). *(was D12)*
- Bars and gauges have rounded ends, the same radius both sides (Inventory: square on purpose). *(was D13)*
- Nothing overflows: a label never leaves its column or overlaps a grid, a title in a fixed box is clamped to whole lines, a table never makes a phone page wider than the screen (ellipsis, `min-width: 0`). *(was D16)*
- Everything in a dialog footer is centred vertically: a status or a count beside the buttons sits on their middle line. *(was D22)*
- The view still serves the app's goals (top of this file), on a computer and on a phone.

## Open questions for Ben (2026-12-01)

- "New": `a` (GetDone, Meals, Calendar, Inventory) or `n` (CV, Project, Focus)?
- Move a selected thing: `J` / `K` everywhere (CV uses Alt+j / Alt+k)?
- Calendar: `g` (go to a date) collides with `gg` (top) under D3: which key for "go to a date"? GetDone: add `x` as Space for select, as elsewhere?
- Project on phones: open a project as a pushed page with swipe-back (D8)? Group selection of steps (D9; Space is "Done" there)?
- Meals: group selection on Recipes / Shopping (D9; Space ticks an item)? Validate / Done at the top of the phone header (D7)?
- Inventory: "+ Add" is a tab of the phone bar, not a round + (D18).

## Pending after the 2026-12-01 batch

Round 2 is committed in every app on kit v0.1.23 (Go, JS and e2e tests green)
and deployed through the flake, but it was not reviewed on screen and its
reports were never merged. The next pass on an app: before/after screenshots
of the views it changed (`~/Dev/Harmonisation/tools/`), then fill the D18–D20
boxes above (? → ✓/✗). Focus's e2e month-move step is flaky (the project menu
sometimes still covers "Move").

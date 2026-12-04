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

| App | How it solves the problem | Goals |
|---|---|---|
| GetDone | A task list you fill in plain words, made for doing, not for organising (unlike other to-do lists, even though it organises well). | 1. Write a task in 3 seconds, also offline. 2. See first what is to do today and in the next days. 3. No distraction: no score, no notification. 4. Everything by keyboard, or everything by thumb. |
| Project | It turns each date into hours per day (and per week) and shows the next step each morning. | 1. Know each morning how many hours per day it takes to keep all dates. 2. See each deadline come: one view of all dates and of the links between projects, to manage them calmly. 3. See the next step of the most urgent projects. 4. Plan mainly with /project, but tasks can be added, moved, deleted and their hours changed by hand. |
| Focus | It measures the time spent working and lets you analyse it. | 1. Start a session in one gesture. 2. Measure the real time per project (Project reads it). 3. See your work change over time, with statistics that tell the truth and do not judge. |
| Calendar | A minimal calendar, driven by the keyboard, independent of the big tech companies. | 1. Do everything by keyboard, with nothing extra. 2. Organise a busy period by blocking time on the grid. 3. The same calendar on every device, live, without Google. |
| Mail | All accounts, synchronised everywhere, emptied in a few gestures. | 1. Empty the inbox fast: delete or archive with one key. 2. All accounts in one place, with the same folders and the same order on the web, the computer and the phone. 3. Read without being tracked. 4. Work with addy.io, and with alias managers in general. |
| Meals | It plans the meals of the week and makes the shopping list from them. | 1. Plan the week in a few taps. 2. The shopping list makes itself, by aisle. 3. Recipes, plan and shopping in one place, simple and efficient. |
| Inventory | Each part of the workshop has its slot; you find it by typing what you look for. | 1. Organise the workshop and find a part in seconds. 2. Keep a record of valuable gear and its proofs (invoices, warranties, photos). 3. Keep the count and buy again what is missing. |
| CV | A bank of facts from which a matching CV and letter come out in minutes. | 1. Follow your applications. 2. Make a matching CV and cover letter fast. 3. Write everything once, in French and in English. |

*Written from Ben's comments on 2026-12-04 (doc "Objectifs des apps"); changing them is his call.*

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
   `~/Dev/bhr-tools/Kit/tools/`), Go + JS + e2e tests, signed commit, push.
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
| D1 | 12-04 | Everything can be undone: `u` and an Undo toast (kit `undo`, stack of 50, pushed before the server answers) for every change, not only deletions — a date, a move (another day, list, project, folder), a field edited, a check, a reorder, a group edit. A dialog saved = one undo, whatever the number of fields. Deleting asks no confirmation; only what truly leaves the app (a mail sent, an access token revoked) asks to confirm | undo.js | ✓ | ✓ | ? | ? | ? | ? | ? | ? |
| D2 | 11-25 | Keys in kit tables, `?` help generated, `/` search, Esc clears | keys.js, help.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D3 | 12-04 | One action, one key: the same action has the same key in every app, and a key shared by the apps never means something else in one of them. An action that exists in one app only may have its own key, if it collides with no shared one | – | ✓ | ? | ✓ | ✗ `g` vs `gg` | ✓ | ✓ | ✓ | ✗ Alt+j/k |
| D4 | 11-25 | Dark = Rosé Pine main, light = Dawn; accent pine (light) / foam (dark) | base.css | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D5 | 12-04 | A click (Enter) opens an item. If what it holds is short to read (a note, links), it unfolds in place: no separate button, one item unfolded at a time (opening another folds the first), all folded when leaving the page. Otherwise, and always to edit, it opens in a modal dialog (Esc closes), never a panel unfolding in a list. A row of cards unfolds as a whole, with one button under the row (a phone, one card per row, keeps it in the card). Interface and code in English | overlay.js | ✓ | ✓ | ? | ? | ? | ? | ? | ? |
| D6 | 11-26 | Reorder = drag with one insertion line (no arrows, no row outline); as in Todoist the dragged row leaves the list while dragged (12-03), so the line never crosses it | sortable, dropgaps.js v0.1.25 | ✓ | ✓ | – | – | ✓ | ✓ | – | ✓ |
| D7 | 12-04 | One exit, at the bottom, everywhere: dialogs, sheets (date calendar, menus) and pages without a footer close from the bottom (Cancel / Done, or a bottom bar) or by a tap outside; never a × or a Back at the top. A form's buttons go in the kit `footer`, not in its body. Phone: no gesture duplicating a tap (swipe-back stays, it duplicates no button) | overlay.js | ✗ sheets × | ? | ? | ? | ? | ✗ top actions | ? | ? |
| D8 | 11-25 | Phone: tab bar + pushed pages + swipe-back, full-screen editing | tabbar.js, overlay.js | ✓ | ✗ project page | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| D9 | 11-12 | Group edits: Ctrl / Shift+click select, bottom bar of actions (phone: ⋯ → Select) wherever a list of items can be edited | select.js, selbar.js | ✓ | ✗ steps | ✓ | – | ✓ | ✗ | ✓ | ✓ |
| D10 | 12-01 | Digit keys are the AZERTY keys without Shift; declare `keys: ['1']` or `digit: true`, the kit matches `&` and shows `&` (ranges written out). Titles and hints use `displayKey`, never a digit typed by hand | keymap.js v0.1.21 | ✓ | ✓ | ✓ | – | ✓ | ✓ | ✓ | ✓ |
| D11 | 12-01 | Dates and times: kit `dateField` / `monthCalendar` + `timeField`, never a native input. Minimal: no Today / Next week shortcuts. Time: GetDone optional, Focus and Calendar required. A field about the past (search, log) takes `past: true` | datefield.js v0.1.21 | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | ✓ |
| D17 | 12-01 | A named thing (project) gets the next colour of the kit palette at creation, stored, and keeps it wherever it is drawn (mixed with `--text` on Dawn when it carries meaning) | palette (Go) | – | ✓ | ✓ | – | – | – | – | – |
| D18 | 12-01 | Phone: the main "add" of a view is the kit's round `.fab` (bottom right, above the tab bar); toasts leave it free | nav.css v0.1.22 | ✓ | ✓ | ✗ own copy | ✗ own copy | ? | ✗ own copy | ✗ tab (Ben) | – |
| D19 | 12-01 | An app whose phone tab bar is not the kit's height sets `--tabbar-h` (toasts, selection bar, `+` sit above it) | base.css | ✓ | ✓ | ✓ | ? | ? | ? | ✓ | – |
| D20 | 12-01 | Keyboard hints ("Press a to add…") are not shown on phones | – | ✓ | ✓ | ? | ? | ? | ✗ | ? | – |
| D21 | 12-01 | Tests never depend on today's date or weekday (fixed clock or relative dates); AZERTY keys in Playwright are sent as `KeyboardEvent` through `page.evaluate` | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D23 | 12-03 | Search filters: on a computer, right under the search field (results update as they change); on a phone, a full-page Filters dialog from a Filters button, the filters in use as removable chips under the field | – | – | – | – | ✗ phone page | ✓ | – | – | – |
| D24 | 12-03 | Search filters on a computer: fixed lines whatever the width (toggles in a first column, fields in a second, both aligned), every control of a line the same height, nothing moves when a filter is switched on (no bold on the active toggle, a field shown in its own place). Checked by an e2e layout test over widths 769–1920 and phones (Mail: `tests/e2e/layout.py`) | – | – | – | – | ✗ | ✓ | – | – | – |
| D26 | 12-04 | In a to-do list (tasks, steps, shopping), done items serve "what is left", not a log (an app whose goal is what was done, like Focus, is not concerned): checking one removes it from "now" views at once (the Undo toast brings it back); where a list keeps them, they sit after the open items, one dim line no taller than an open one, not draggable, and can be unchecked. No counter of what was done | – | ✓ | ✓ | ? | ? | ? | ? | ? | ? |
| D28 | 12-04 | Dropping onto a container (a day, a project): its header takes the accent tint and the insertion line shows where the item lands; no dashed outline, no tint over the container's own controls (Add task) | – | ✓ | – | ? | ? | ? | ? | ? | ? |
| D29 | 12-04 | Empty and error states: an empty view says in one line what will appear there and offers its main action (never a blank page); a failed action says what failed in an error toast, keeps what was typed, and its change is not shown as done; loading never shows a blank page (last known data first) | errors.js | ? | ? | ? | ? | ? | ? | ? | ? |
| D30 | 12-04 | Offline: the app opens and reads from the last copy on the device; changes made offline are kept on the device and sent when the connection returns (kit `offline` + `sync`), in order, without losing any; one discreet indicator says it is offline or has changes waiting, nothing blocks. Where it cannot apply (sending a mail, a live CalDAV write), the action says it needs the connection | offline, sync | ✓ | ? | ✗ next pass | ? | – | ✓ | ? | ? |
| D31 | 12-04 | Phone: a list that can be refreshed is pulled down to refresh (kit `pullToRefresh`, follows the finger on every phone), never a refresh button | swipe.js v0.1.26 | – | – | – | ? | ✓ | – | – | – |

## Checklist before delivering (every app, every change)

Quality checks, not choices: they are verified on the screenshots of the
views touched, not tracked per app.

- A scrollbar appearing never moves a header or its buttons: `scrollbar-gutter: stable` on the element that scrolls (`html` when the page scrolls). *(was D12)*
- Bars and gauges have rounded ends, the same radius both sides (Inventory: square on purpose). *(was D13)*
- Nothing overflows: a label never leaves its column or overlaps a grid, a title in a fixed box is clamped to whole lines, a table never makes a phone page wider than the screen (ellipsis, `min-width: 0`). *(was D16)*
- No CSS multi-column (`columns:`) in an area that scrolls: iOS WebKit paints it wrong while scrolling; a grid instead (Meals recipe sheet, 12-04; no other app uses it).
- Everything in a dialog footer is centred vertically: a status or a count beside the buttons sits on their middle line. *(was D22)*
- The view still serves the app's goals (top of this file), on a computer and on a phone.

## Open questions for Ben (2026-12-01)

- "New": `a` (GetDone, Meals, Calendar, Inventory) or `n` (CV, Project, Focus)?
- Move a selected thing: `J` / `K` everywhere (CV uses Alt+j / Alt+k)?
- Calendar: `g` (go to a date) collides with `gg` (top) under D3: which key for "go to a date"? GetDone: add `x` as Space for select, as elsewhere?
- Project on phones: open a project as a pushed page with swipe-back (D8)? Group selection of steps (D9; Space is "Done" there)?
- Meals: group selection on Recipes / Shopping (D9; Space ticks an item)? Validate / Done at the top of the phone header (D7)?
- Inventory: "+ Add" is a tab of the phone bar, not a round + (D18).

## Next pass, per app

- Focus: D30 offline; statistics chosen by Ben (12-04): show the average per calendar day next to the average per active day; remove the "Top project" tile (it repeats the first row of the project table).
- Kit: D7 sheets close from the bottom (no × at the top); menus hide key hints on phones (D20); a toast must not cover an open bottom sheet.
- Meals: direct HTTP calls must send the offline queue first (GetDone `sendQueued`).
- GetDone: Quick Add does not read short weekday names ("mon").

## Pending after the 2026-12-01 batch

Round 2 is committed in every app on kit v0.1.23 (Go, JS and e2e tests green)
and deployed through the flake, but it was not reviewed on screen and its
reports were never merged. The next pass on an app: before/after screenshots
of the views it changed (`~/Dev/bhr-tools/Kit/tools/`), then fill the D18–D20
boxes above (? → ✓/✗). Focus's e2e month-move step is flaky (the project menu
sometimes still covers "Move").

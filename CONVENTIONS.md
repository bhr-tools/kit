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
| Project | It turns each date into hours per day (and per week) and shows the next step each morning. | 1. Know each morning how many hours per day it takes to keep all dates. 2. See each deadline come: one view of all dates and of the links between projects, to manage them calmly. 3. See the next step of the most urgent projects. 4. Plan mainly with /project (alone, a project, or a request in plain words); steps can be added, moved and deleted by hand, hours only by /project (a trend, Ben 12-11). The tool confirms Ben's priorities; his way of working does not depend on it. |
| Focus | It measures the time spent working and lets you analyse it. | 1. Start a session in one gesture. 2. Measure the real time per project (Project reads it). 3. See your work change over time, with statistics that tell the truth and do not judge. |
| Calendar | A minimal calendar, driven by the keyboard, independent of the big tech companies. | 1. Do everything by keyboard, with nothing extra. 2. Organise a busy period by blocking time on the grid. 3. The same calendar on every device, live, without Google. |
| Mail | All accounts, synchronised everywhere, emptied in a few gestures. | 1. Empty the inbox fast: delete or archive with one key. 2. All accounts in one place, with the same folders and the same order on the web, the computer and the phone. 3. Read without being tracked. 4. Work with addy.io, and with alias managers in general. |
| Meals | It plans the meals of the week and makes the shopping list from them. | 1. Plan the week in a few taps. 2. The shopping list makes itself, by aisle. 3. Recipes, plan and shopping in one place, simple and efficient. |
| Inventory | Each part of the workshop has its slot; you find it by typing what you look for. | 1. Organise the workshop and find a part in seconds. 2. Keep a record of valuable gear and its proofs (invoices, warranties, photos). 3. Keep the count and buy again what is missing. |
| CV | A bank of facts from which a matching CV and letter come out in minutes. | 1. Follow your applications. 2. Make a matching CV and cover letter fast. 3. Write everything once, in French and in English. |

*Written from Ben's comments on 2026-12-04 (doc "Objectifs des apps"); changing them is his call.*

## Atomic apps (Ben, 2026-12-06)

Each app does one job, and only that one. A need that another app already
covers is not done again: the app reads the other one, or leaves the need to
it. Time spent belongs to Focus: Project reads Focus's measured time but
counts no "hours done" of its own (its steps are reset at every /project, so
such a count would be an illusion). Before adding a counter, a view or a
field, ask which app owns that job; if it is another one, leave it there.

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

Boxes as of 2026-12-06 (full audit of every app, Sonnet agents). Numbers are never reused. Merged on 12-04: D14 and
D27 into D5, D25 into D1; D15 (no leftover of the old Assistant) dropped,
done everywhere; D12, D13, D16 and D22 moved to the checklist below.

| # | Date | Decision | Kit | GetDone | Project | Focus | Calendar | Mail | Meals | Inventory | CV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 | 12-04 | Everything can be undone: `u` and an Undo toast (kit `undo`, stack of 50, pushed before the server answers) for every change, not only deletions — a date, a move (another day, list, project, folder), a field edited, a check, a reorder, a group edit. A dialog saved = one undo, whatever the number of fields. Deleting asks no confirmation **when it can be undone**. Everything that cannot be undone asks to confirm (Ben, 12-06): what leaves the app (a mail sent, a token revoked), a running Focus session cancelled, a change the app cannot undo yet. A confirmation is removed only once the action is undoable | undo.js | ✓ | ✓ | ✓ | ✗ series edits (confirmed) | ✓ | ✓ | ✓ (CSV import confirmed) | ✗ own undo, deletions confirmed |
| D2 | 11-25 | Keys in kit tables, `?` help generated, `/` search, Esc clears | keys.js, help.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D3 | 12-06 | One action, one key: the same action has the same key in every app, and a key shared by the apps never means something else in one of them. An action that exists in one app only may have its own key, if it collides with no shared one. Shared keys (Ben, 12-06): `a` new · `x` select · `d` delete · `J`/`K` move the selected thing · `u` undo · Space check/done. Calendar: go to a date `:`; delete here stays `x` (`d` is the Days view; Calendar has no selection). Project, Mail and Inventory: `J`/`K` also go to the next/previous project, folder or box (Ben, 12-08). Focus: next phase and cancel leave `n` and `x` | – | ✓ | ✓ | ✓ | ✓ (`x` deletes here: `d` is the Days view, exception kept by Ben 12-06) | ✓ | ✓ | ✓ | ✓ |
| D4 | 11-25 | Dark = Rosé Pine main, light = Dawn; accent pine (light) / foam (dark) | base.css | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D5 | 12-04 | A click (Enter) opens an item. If what it holds is short to read (a note, links), it unfolds in place: no separate button, one item unfolded at a time (opening another folds the first), all folded when leaving the page. Otherwise, and always to edit, it opens in a modal dialog (Esc closes), never a panel unfolding in a list. A row of cards unfolds as a whole, with one button under the row (a phone, one card per row, keeps it in the card). Interface and code in English | overlay.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D6 | 11-26 | Reorder = drag with one insertion line (no arrows, no row outline); as in Todoist the dragged row leaves the list while dragged (12-03), so the line never crosses it | sortable, dropgaps.js v0.1.25; dragTo v0.1.33 (GetDone) | ✓ | ✓ | – | – | ✓ | ✓ | – | ✓ |
| D7 | 12-04 | One exit, at the bottom, everywhere: dialogs, sheets (date calendar, menus) and pages without a footer close from the bottom (Cancel / Done, or a bottom bar) or by a tap outside; never a × or a Back at the top. A form's buttons go in the kit `footer`, not in its body. Phone: no gesture duplicating a tap (swipe-back stays, it duplicates no button). Kit v0.1.28: `openModal` puts nothing in the header but the title and generates a footer (Close, or Cancel + the action); sheets end with Cancel | overlay.js v0.1.28 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D8 | 11-25 | Phone: tab bar + pushed pages + swipe-back, full-screen editing | tabbar.js, overlay.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| D9 | 11-12 | Group edits: Ctrl / Shift+click select, bottom bar of actions (phone: ⋯ → Select) wherever a list of items can be edited. Not for short lists ticked one by one (Ben, 12-06: Project steps, Meals) | select.js, selbar.js | ✓ | – | ✓ | – | ✓ | – | ✓ | ✓ |
| D10 | 12-01 | Digit keys are the AZERTY keys without Shift; declare `keys: ['1']` or `digit: true`, the kit matches `&` and shows `&` (ranges written out). Titles and hints use `displayKey`, never a digit typed by hand | keymap.js v0.1.21 | ✓ | ✓ | ✓ | – | ✓ | ✓ | ✓ | ✓ |
| D11 | 12-01 | Dates and times: kit `dateField` / `monthCalendar` + `timeField`, never a native input. Minimal: no Today / Next week shortcuts. Time: GetDone optional, Focus and Calendar required. A field about the past (search, log) takes `past: true` | datefield.js v0.1.21 | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | ✓ |
| D17 | 12-01 | A named thing (project) gets the next colour of the kit palette at creation, stored, and keeps it wherever it is drawn (mixed with `--text` on Dawn when it carries meaning) | palette (Go) | – | ✓ | ✓ | – | – | – | – | – |
| D18 | 12-01 | Phone: the main "add" of a view is the kit's round `.fab` (bottom right, above the tab bar); toasts leave it free | nav.css v0.1.22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – tab (Ben) | – |
| D19 | 12-01 | An app whose phone tab bar is not the kit's height sets `--tabbar-h` (toasts, selection bar, `+` sit above it) | base.css | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| D20 | 12-01 | Keyboard hints ("Press a to add…") are not shown on phones; kit v0.1.28 hides `.menu-hint` and `.key-hint` there | overlay.css v0.1.28 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| D21 | 12-01 | Tests never depend on today's date or weekday (fixed clock or relative dates); AZERTY keys in Playwright are sent as `KeyboardEvent` through `page.evaluate` | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D23 | 12-03 | Search filters: on a computer, right under the search field (results update as they change); on a phone, a full-page Filters dialog from a Filters button, the filters in use as removable chips under the field | – | – | – | – | ✓ | ✓ | – | – | – |
| D24 | 12-03 | Search filters on a computer: fixed lines whatever the width (toggles in a first column, fields in a second, both aligned), every control of a line the same height, nothing moves when a filter is switched on (no bold on the active toggle, a field shown in its own place). Checked by an e2e layout test over widths 769–1920 and phones (Mail: `tests/e2e/layout.py`) | – | – | – | – | ✓ (layout.py) | ✓ | – | – | – |
| D26 | 12-04 | In a to-do list (tasks, steps, shopping), done items serve "what is left", not a log (an app whose goal is what was done, like Focus, is not concerned): checking one removes it from "now" views at once (the Undo toast brings it back); where a list keeps them, they sit after the open items, one dim line no taller than an open one, not draggable, and can be unchecked. No counter of what was done (Project: no "h done", no "steps done since", see Atomic apps). Project (Ben, 12-11): a checked step leaves every view, no dim line; it stays in the database for /project | – | ✓ | ✓ | – | – | – | ✓ | ✓ | – |
| D28 | 12-04 | Dropping onto a container (a day, a project): its header takes the accent tint and the insertion line shows where the item lands; no dashed outline, no tint over the container's own controls (Add task) | – | ✓ | – | – | ✓ | ✓ | – | – | – |
| D29 | 12-04 | Empty and error states: an empty view says in one line what will appear there and offers its main action (never a blank page); a failed action says what failed in an error toast, keeps what was typed, and its change is not shown as done; loading never shows a blank page (last known data first) nor "Loading…" forever (retry). A field is cleared only once the server accepted it; a periodic refresh never wipes typed text or an unfolded item; a background poll that fails says it once, not at every tick | errors.js, lock.js v0.1.30 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D30 | 12-04 | Offline: the app opens and reads from the last copy on the device; changes made offline are kept on the device and sent when the connection returns (kit `offline` + `sync`), in order, without losing any; one discreet indicator says it is offline or has changes waiting, nothing blocks. Where it cannot apply (sending a mail, a live CalDAV write), the action says it needs the connection. Minimum for an app without sync (12-06): it opens on its last copy, read only (server `ReadOffline` + kit `connection.js`, pill "Offline · read only"; the app's API client calls `isOfflineCopy(res)` on every answer; e2e that use `page.route` block the service worker) | offline, sync, connection.js v0.1.31 | ✓ | ✓ read only | ✓ read only (full: later) | ✓ read only | – | ✓ | ✓ read only | – |
| D31 | 12-04 | Phone: a list that can be refreshed is pulled down to refresh (kit `pullToRefresh`, follows the finger on every phone), never a refresh button | swipe.js v0.1.26 | – | – | – | ✓ | ✓ | – | – | – |
| D32 | 12-06 | Data is fresh when the page comes back: kit `onResume` reloads after the phone slept or the tab was hidden, when the network returns and when the day changes; "today" is never a date frozen at load | connection.js v0.1.28 | ✓ sync | ✓ | ✓ | ✓ | ✓ | ✓ sync | ✓ | – |
| D33 | 12-06 | A state the user relies on survives a restart of the server (a deploy): a running Focus session is stored, not only in memory | – | – | – | ✓ | – | – | – | – | – |

## Checklist before delivering (every app, every change)

Quality checks, not choices: they are verified on the screenshots of the
views touched, not tracked per app.

- A scrollbar appearing never moves a header or its buttons: `scrollbar-gutter: stable` on the element that scrolls (`html` when the page scrolls). *(was D12)*
- Bars and gauges have rounded ends, the same radius both sides (Inventory: square on purpose). *(was D13)*
- Nothing overflows: a label never leaves its column or overlaps a grid, a title in a fixed box is clamped to whole lines, a table never makes a phone page wider than the screen (ellipsis, `min-width: 0`). *(was D16)*
- No CSS multi-column (`columns:`) in an area that scrolls: iOS WebKit paints it wrong while scrolling; a grid instead (Meals recipe sheet, 12-04; no other app uses it).
- Everything in a dialog footer is centred vertically: a status or a count beside the buttons sits on their middle line. *(was D22)*
- The view still serves the app's goals (top of this file), on a computer and on a phone.

## Open questions for Ben

None (answered on 12-06: keys in D3, group selection in D9, counters in D26,
confirmations in D1).

## Next pass, per app

After the 12-06 batch (kit v0.1.31 everywhere; Focus on v0.1.32, whose suggest.js only adds options; GetDone on v0.1.33, whose drag.js adds dragTo and whose pointer.js swallows the click and the context menu that end a drag and cancels it when the window loses focus — the other apps get that when they next update the kit; sortable and draggable keep their options):

- Calendar: Series edits ("this and following") are not undoable: the server splits the series; they are confirmed meanwhile.
- Focus: D30 full offline (start a session without the server: the timer would move to the device — Ben's call first).
- CV: its own undo → kit undo.js (then deletions can drop their confirmation).
- Kit: `apply` and the `sync_ops` record are not one transaction (a crash between them replays a change once); fixing it needs every store method to take a transaction. `u` does nothing while a dialog is open (the toast's Undo still works). A `footer: false` option would be cleaner than `footer: []` for dialogs with their own buttons.

## Pending after the 2026-12-01 batch

Done on 12-06: the audit filled every D18–D20 box. Flaky e2e steps seen on
12-06: Focus's month move (the agent now clicks the dialog title first) and
Inventory's `f` file picker after saving a new item (once in three runs).

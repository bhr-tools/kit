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
3. *Apps, in parallel* — one agent per app, in its own repo: bump the kit,
   do its items, **then audit the app against every decision of this file**
   (not only the new ones), fix what is cheap and in line, report the rest.
   Before/after screenshots of every view touched (desktop 1600×900 and phone
   390×844, light and dark; `~/Dev/Harmonisation/tools/`), Go + JS + e2e tests,
   signed commit, push. The report lists: done, deviations, boxes changed,
   and *problems found that another app may have*.
4. *Harmonise* — the supervisor merges the reports: a problem seen in one
   app is looked for in the others (new decision, kit fix, second round of
   agents if needed), screenshots of the same component across apps are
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
| D6 | 11-26 | Reorder = drag with one insertion line (no arrows, no row outline) | sortable, dropgaps.js | ✓ | ✓ | – | – | ✓ | ✓ | – | ✓ |
| D7 | 11-26 | One exit, at the bottom: a dialog with a footer (Cancel / Done) has no × nor Back at the top (kit, desktop and phone); a form's buttons go in the kit `footer`, not in its body; phone: no gesture duplicating a tap | overlay.js v0.1.22 | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ top actions | ✓ | ✓ |
| D8 | 11-25 | Phone: tab bar + pushed pages + swipe-back, full-screen editing | tabbar.js, overlay.js | ✓ | ✗ project page | ✓ | ✓ | ✓ | ✓ | ✓ | – |
| D9 | 11-12 | Group edits: Ctrl / Shift+click select, bottom bar of actions (phone: ⋯ → Select) wherever a list of items can be edited | select.js, selbar.js | ✓ | ✗ steps | ✓ | – | ✓ | ✗ | ✓ | ✓ |
| D10 | 12-01 | Digit keys are the AZERTY keys without Shift; declare `keys: ['1']` or `digit: true`, the kit matches `&` and shows `&` (ranges written out). Titles and hints use `displayKey`, never a digit typed by hand | keymap.js v0.1.21 | ✓ | ✓ | ✓ | – | ✓ | ✓ | ✓ | ✓ |
| D11 | 12-01 | Dates and times: kit `dateField` / `monthCalendar` + `timeField`, never a native input. Minimal: no Today / Next week shortcuts. Time: GetDone optional, Focus and Calendar required. A field about the past (search, log) takes `past: true` | datefield.js v0.1.21 | ✓ | ✓ | ✓ | ✓ | ✓ | – | ✓ | ✓ |
| D12 | 12-01 | A scrollbar appearing never moves a header or its buttons: `scrollbar-gutter: stable` on the element that scrolls (`html` when the page scrolls) | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D13 | 12-01 | Bars and gauges have rounded ends (same radius both sides), never a square start (Inventory: square on purpose) | – | – | ✓ | ✓ | ✓ | – | – | – | ✓ |
| D14 | 12-01 | Expanding one card of a row expands the whole row (no half-empty row) | – | – | ✓ | – | – | – | – | – | – |
| D15 | 12-01 | No leftover of the old Assistant (connect flow, "Connected apps", read tokens, texts, icons) | – | ✓ | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D16 | 12-01 | Nothing overflows: a label never leaves its column or overlaps a grid, a title in a fixed box is clamped to whole lines, a table never makes a phone page wider than the screen (ellipsis, `min-width: 0`) | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D17 | 12-01 | A named thing (project) gets the next colour of the kit palette at creation, stored, and keeps it wherever it is drawn (mixed with `--text` on Dawn when it carries meaning) | palette (Go) | – | ✓ | ✓ | – | – | – | – | – |
| D18 | 12-01 | Phone: the main "add" of a view is the kit's round `.fab` (bottom right, above the tab bar); toasts leave it free | nav.css v0.1.22 | ✗ own copy | ? | ✗ own copy | ✗ own copy | ? | ✗ own copy | ✗ tab (Ben) | – |
| D19 | 12-01 | An app whose phone tab bar is not the kit's height sets `--tabbar-h` (toasts, selection bar, `+` sit above it) | base.css | ? | ? | ✓ | ? | ? | ? | ✓ | – |
| D20 | 12-01 | Keyboard hints ("Press a to add…") are not shown on phones | – | ? | ? | ? | ? | ? | ✗ | ? | – |
| D21 | 12-01 | Tests never depend on today's date or weekday (fixed clock or relative dates); AZERTY keys in Playwright are sent as `KeyboardEvent` through `page.evaluate` | – | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## Open questions for Ben (2026-12-01)

- "New": `a` (GetDone, Meals, Calendar, Inventory) or `n` (CV, Project, Focus)?
- Move a selected thing: `J` / `K` everywhere (CV uses Alt+j / Alt+k)?
- Calendar's own keys: `g` (go to a date; `gg` is "top" elsewhere), `y` / `p`, `d` / `w` / `m` views. Project's: `z`, `,`, `E`. GetDone: add `x` as Space for select, as elsewhere?
- Project on phones: open a project as a pushed page with swipe-back (D8)? Group selection of steps (D9; Space is "Done" there)?
- Meals: group selection on Recipes / Shopping (D9; Space ticks an item)? Validate / Done at the top of the phone header (D7)?
- Inventory: "+ Add" is a tab of the phone bar, not a round + (D18).
- Phone: a sheet (date calendar, menus) closes with an × at its top and a tap outside; a page without a footer (help, settings) has Back at the top plus swipe-back. Keep, or a bottom bar everywhere (D7)?

## Pending: round 2 of the 2026-12-01 batch (stopped by quota)

Round 1 is committed and pushed in every app. Round 2 (bump to kit v0.1.22,
drop workarounds, cross-app checklist) was cut off midway: each app has
**uncommitted, untested** changes (`git status` / `git diff -- . ':!vendor'`).
To finish, one session per app (or one agent each), in the app's repo:

1. Read the diff and keep what is right. The kit bump (go.mod, vendor) is done.
2. Section 1 of the brief: delete the app's own `.fab` CSS and toast offsets
   (keep `<button class="fab">`); delete time-list overrides (the list is
   `position: fixed` now); check every dialog with a footer still has a
   Cancel/Done (no × any more); `.suggest*` → `.kit-suggest*`; kit
   `trash`/`select` icons instead of copies; square apps set `--r-sheet: 0`.
3. Checklist, grep and fix: `dateField(` about the past → `past: true` (Mail:
   remove the blur workaround and the "back a year" code); digits typed by
   hand → `displayKey`; form buttons in `footer:`; `scrollbar-gutter: stable`
   on scrolling containers; ellipsis / line-clamp; `--tabbar-h` if the tab bar
   is not 54px; keyboard hints hidden on phones; click-outside closing a
   picker on its opening click; Enter-closes-dialog ignoring
   `.date-input`/`.time-input`; tests independent of the date; `api/connect`,
   `Connected apps`, `redirect_uri`.
4. Go/JS/e2e tests, before/after screenshots (`~/Dev/Harmonisation/tools/`),
   signed commit, push. Then fill the D18–D20 boxes above (? → ✓/✗).

Where each app had stopped: Calendar about to hide the Tab hint on phones;
Focus adding the kit `.fab` in the month pane; GetDone merging icons; Meals
about to run tests; Project, Inventory, CV, Mail barely started.

After all apps: `nix flake update` of the app inputs in Nixos-Server (commit
Ben's pending changes there first or ask him), and Ben rebuilds. Round 1 is
**not deployed yet** either.

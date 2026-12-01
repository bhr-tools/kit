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

| # | Date | Decision | Kit | GetDone | Project | Focus | Calendar | Mail | Meals | Inventory | CV |
|---|---|---|---|---|---|---|---|---|---|---|---|
| D1 | 11-25 | `u` = undo (stack of 50, pushed before the server answers) | undo.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D2 | 11-25 | Keys in kit tables, `?` help generated, `/` search, Esc clears | keys.js, help.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D3 | 11-25 | No shortcut that exists in a single app (h/l in Meals was removed) | – | ? | ? | ? | ? | ? | ? | ? | ? |
| D4 | 11-25 | Dark = Rosé Pine main, light = Dawn; accent pine (light) / foam (dark) | base.css | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D5 | 11-23 | Interface and code in English; editing in modal dialogs (Esc closes), never panels unfolding in a list | overlay.js | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| D6 | 11-26 | Reorder = drag with one insertion line (no arrows, no row outline) | sortable, dropgaps.js | ✓ | ? | – | – | ✓ | ✓ | ? | ✓ |
| D7 | 11-26 | One exit, at the bottom; phone: Cancel / main action in a bar at the bottom, `+` round bottom right, no gesture duplicating a tap | overlay.js, tabbar.js | ✓ | ? | ? | ✓ | ✓ | ✓ | ✓ | – |
| D8 | 11-25 | Phone: tab bar + pushed pages + swipe-back, full-screen editing | tabbar.js, overlay.js | ✓ | ? | ? | ✓ | ✓ | ✓ | ✓ | – |
| D9 | 11-12 | Group edits: Space / Ctrl / Shift+click select, bottom bar of actions (phone: ⋯ → Select) wherever a list of items can be edited | select.js, selbar.js | ✓ | ? | ✗ month | ? | ✓ | ? | ? | – |
| D10 | 12-01 | Digit keys are the AZERTY keys without Shift (`&` `é` `"` `'`), and the help shows them so. Declare `keys: ['1']` or `digit: true`, the kit matches `&` and displays `&` | keymap.js v0.1.20 | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ✗ | ✗ |
| D11 | 12-01 | Dates and times: kit `dateField` / `monthCalendar` + `timeField`, never a native date/time input. Minimal: no Today / Tomorrow / Next week shortcuts (typing covers them). Time where it matters: GetDone optional, Focus and Calendar required | datefield.js v0.1.20 | ✗ | ✓ | ✗ | ✗ | – | ? | ? | ? |
| D12 | 12-01 | A scrollbar appearing never moves a fixed header or its buttons: `scrollbar-gutter: stable` on the element that scrolls | – | ? | ✗ | ? | ? | ? | ? | ? | ? |
| D13 | 12-01 | Bars and gauges have rounded ends (same radius both sides), never a square start | – | ? | ✗ | ? | ? | ? | ? | – | ? |
| D14 | 12-01 | Expanding one card of a row expands the whole row (no half-empty row) | – | ? | ✗ | ? | ? | ? | ? | ? | ? |
| D15 | 12-01 | No leftover of the old Assistant (connect flow, "Connected apps", tokens, texts) | – | ✗ | – | ✗ | ? | ? | ? | ? | ? |
| D16 | 12-01 | A label never overflows its column or overlaps the grid (truncate with ellipsis or move it inside) | – | ? | ✗ | ? | ? | ? | ? | ? | ? |
| D17 | 12-01 | A named thing (project) gets the next colour of the kit palette at creation, stored, and keeps it wherever it is drawn | palette (Go) v0.1.20 | – | ✗ | ✓ | – | – | – | – | – |

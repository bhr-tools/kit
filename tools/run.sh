#!/bin/sh
# usage: [APP=Meals] [CMD=server] [TAGS=e2e] [SCRIPT=shots.py] [SEED=<args>] [WRAP=<cmd>] run.sh <rev|WORK> <port> <outdir>
# SEED: arguments of a first run on the data directory (CV: -import tests/e2e/seed.json,
# relative to the source); WRAP: a prefix for the server (CV: nix shell … --command).
# Builds the app at <rev> (or the working copy), runs it without password on
# <port>, then runs SCRIPT against it (screenshots in <outdir>).
set -eu
here=$(dirname "$(readlink -f "$0")")
repo=$(readlink -f "$here/../..")/${APP:-Meals}  # the apps sit next to the kit (~/Dev/bhr-tools)
work=$(mktemp -d)
trap 'kill $pid 2>/dev/null || true; cd "$repo"; [ "$1" = WORK ] || git worktree remove --force "$work/src"; rm -rf "$work"' EXIT
if [ "$1" = WORK ]; then src=$repo; else cd "$repo"; git worktree add -q "$work/src" "$1"; src="$work/src"; fi
(cd "$src" && nix shell nixpkgs#go --command go build -tags "${TAGS:-}" -o "$work/app" ./cmd/${CMD:-server})
[ -z "${SEED:-}" ] || (cd "$src" && "$work/app" -data-dir "$work/data" $SEED >/dev/null)
TZ=Europe/Paris ${WRAP:-} "$work/app" -no-auth -port "$2" -data-dir "$work/data" >"$work/log" 2>&1 &
pid=$!; sleep 2
nix-shell -p 'python3.withPackages (ps: [ ps.playwright ])' --run "
  export PLAYWRIGHT_BROWSERS_PATH=\$(nix build --no-link --print-out-paths nixpkgs#playwright-driver.browsers)
  export PLAYWRIGHT_SKIP_VALIDATE_HOST_REQUIREMENTS=true TZ=Europe/Paris
  python3 $here/${SCRIPT:-shots.py} http://127.0.0.1:$2 $3" || { cat "$work/log"; exit 1; }

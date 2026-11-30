---
name: fleet-quad-viewer
description: Open every live fleet worker (a herdr agent on any host) in one Ghostty window, four to a grid, each pane attached to that worker's own pane on its own host, so the owner can watch the fleet; use when the owner asks to see, watch or open the workers or the subagents, or to do it again; not for steering one worker, reading its log or starting workers.
---

# Watch the fleet in one Ghostty window

## What the owner gets

One new Ghostty window, split into a 2×2 grid: top left, top right, bottom left, bottom right.
Each pane is `herdr agent attach w<lane> --takeover` on the worker's own host, so it shows that worker's omp live.
Each pane is titled `<lane> @ <host>`, for example `nsnotes @ big`.
More than four workers fill further tabs of the same window, four to a tab.

## The command

`/fleet-view` in the director's session runs the script of this skill from the org `.github` repo's `origin/main`:

```sh
git -C ~/dark-incorporated/.github fetch -q origin
git -C ~/dark-incorporated/.github show origin/main:.omp/skills/fleet-quad-viewer/open-quad.py | python3 - [lane ...] [--all] [--dry-run] [--keep-old]
```

- With no lane named, the panes are every roster lane whose herdr agent is alive and whose result file has no `FLEET-RESULT` line.
- `lane` is a roster name (`nsnotes`) or the agent name (`wnsnotes`); naming lanes shows exactly those, finished or not.
- `--all` adds the finished lanes, `--dry-run` prints the AppleScript and the attach commands and opens nothing.
- Running it again is the refresh: it closes the window it opened last time (its id is in `/tmp/fleet-mgr/quad-window.id`) and opens a new one. `--keep-old` skips the close.

## How it works

1. It reads the fleet manager's roster, `/tmp/fleet-mgr/roster.txt`, one `<host|local> <lane>` per line.
2. For each lane it asks herdr whether `w<lane>` exists: `herdr agent get` here for `local`, `herdr --machine <host> agent get` for a remote host.
3. It builds the attach command. A remote host's ssh target and session come from `herdr machine list`, and the absolute path of its `herdr` from one `ssh` with the PATH that `tools/loop/fleet/launch.sh` uses.
4. It writes one AppleScript for Ghostty 1.4 or newer: `new window with configuration {command:…, wait after command:true}`, then `split … direction right` and `split … direction down`, then a `name override` per pane.
5. It closes the previous window, runs the script with `osascript`, and records the new window's id.

## Why Ghostty and not the Herdr app

The Herdr app lists `hc` terminals.
`launch.sh` tries to start one per worker, `hc run --bg --name w<lane> -- herdr agent attach …`, and prints `no hc viewer for w<lane>` when it cannot.
Measured 2026-11-30 on mac_air: the core's registry writer had stopped, so `hc run` and `hc ls` both fail with `cannot save terminals: registry writer stopped`.
Restarting that core ends its live terminals, so it is the owner's call and never part of this skill.
A Ghostty window is a plain local terminal and needs none of it.

## What bit, measured 2026-11-30

- **Sessions.** A saved herdr machine has an explicit session, `loops` on every host, and its workers live there, so a remote attach is `herdr --session loops agent attach …`. A worker that `launch.sh local` starts lives in the default session of the local herdr server, which is not running after a boot: start it with `herdr server`, as a service, before launching.
- **The herdr path.** An ssh command gets a bare PATH. herdr is in `/opt/homebrew/bin` on the Macs and `~/.local/bin` on big, whose login shell is fish. The script resolves the absolute path and puts it in the command.
- **One viewer per worker.** `--takeover` takes the attach from whoever holds it, so a second window on the same worker kills the first one's pane. The script closes the old window before it opens the new one, which is also why the panes keep their size: a quad opened beside another came up 45×15, one opened alone 73×20.
- **Typing and size.** A pane is a live terminal: keys go to that worker's omp, and the worker's pane takes the viewer's size. Enlarge the window to give the workers room. Closing it detaches; the workers keep running.
- **Permissions.** The first run may ask to let the terminal control Ghostty (AppleScript error -1743, System Settings, Privacy & Security, Automation). System Events has no assistive access here, so the script cannot read or set the window's size.
- **`wait after command`.** It keeps a pane open when its attach ends, so a refusal such as an unknown agent stays on screen.

## Check it

- `python3 open-quad.py --dry-run` lists the workers it found and why it skipped any.
- A pane is attached when the host's herdr server log has `terminal attach client connected`: `~/.config/herdr/herdr-server.log` here, `~/.config/herdr/sessions/loops/herdr-server.log` on a remote host.
- `osascript -e 'tell application "Ghostty" to get id of every window'` lists the open windows.

## Adding a host

Save it as a herdr machine with `herdr machine add <ssh target> --label <label> --remote-session loops`, and put `<label> <lane>` in the roster.
The label must match the roster's host name, because the script looks the host up by it.

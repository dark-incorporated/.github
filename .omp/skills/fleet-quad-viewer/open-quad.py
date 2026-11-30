#!/usr/bin/env python3
"""Open the fleet's workers in one Ghostty window: a 2x2 grid per four workers, each pane attached to its worker's herdr pane on its own host.

    open-quad.py [lane ...] [--all] [--dry-run] [--keep-old] [--roster FILE] [--state FILE]

A lane is a roster name (`nsnotes`) or the herdr agent name (`wnsnotes`). With none given, the lanes are every roster lane whose herdr
agent is alive and whose result file has no `FLEET-RESULT` line yet. `--all` keeps the finished lanes, `--dry-run` prints the AppleScript
and runs nothing, and `--keep-old` leaves the previous quad window open (a second viewer on a worker takes its attach with `--takeover`,
so the old pane would die).

The roster is the fleet manager's `/tmp/fleet-mgr/roster.txt`, one `<host|local> <lane>` per line. A host other than `local` must be a saved
herdr machine (`herdr machine list`), whose ssh target and session this reads. Needs macOS and Ghostty 1.4 or newer (its AppleScript
`new window with configuration`, `new tab` and `split`).
"""
import argparse
import re
import shutil
import socket
import subprocess
import sys
from pathlib import Path

ROSTER = Path("/tmp/fleet-mgr/roster.txt")
STATE = Path("/tmp/fleet-mgr/quad-window.id")
PANES_PER_GRID = 4  # top left, top right, bottom left, bottom right
SSH_CONNECT_TIMEOUT_S = 15
# A non-interactive ssh shell has a bare PATH; this is the one the fleet's launch.sh uses to find herdr, git and cargo on a host.
REMOTE_PATH = "/opt/homebrew/bin:/usr/local/bin:$HOME/.local/bin:$HOME/.cargo/bin:$PATH"


def run(cmd: list, stdin: str | None = None, timeout: int = 90) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, input=stdin, capture_output=True, text=True, timeout=timeout)


def ssh(target: str, remote: str, timeout: int = 90) -> subprocess.CompletedProcess:
    return run(["ssh", "-n", "-o", f"ConnectTimeout={SSH_CONNECT_TIMEOUT_S}", target, remote], timeout=timeout)


def fail(message: str) -> "NoReturn":
    print(f"open-quad: {message}", file=sys.stderr)
    sys.exit(1)


def saved_machines(herdr: str) -> dict:
    """label -> (ssh target, session) from `herdr machine list`, whose columns are id, label, target, session, state."""
    out = run([herdr, "machine", "list"])
    if out.returncode != 0:
        fail(f"`herdr machine list` failed: {out.stderr.strip()}")
    machines = {}
    for line in out.stdout.splitlines():
        parts = re.split(r"\s+", line.strip())
        if len(parts) >= 5:
            machines[parts[1]] = (parts[2], parts[3])
    return machines


def read_roster(path: Path) -> list:
    if not path.exists():
        fail(f"no roster at {path}: nothing has been launched from this manager")
    rows = []
    for line in path.read_text().splitlines():
        parts = line.split()
        if len(parts) == 2:
            rows.append((parts[0], parts[1]))
    return rows


def agent_alive(herdr: str, host: str, session: str | None, name: str) -> bool:
    cmd = [herdr] + (["--session", session] if session else []) + (["--machine", host] if host != "local" else []) + ["agent", "get", name]
    out = run(cmd)
    return out.returncode == 0 and '"agent"' in out.stdout and '"error"' not in out.stdout[:80]


def lane_finished(host: str, target: str, lane: str) -> bool:
    path = f"/tmp/fleet/result-{lane}.md"
    if host == "local":
        p = Path(path)
        return p.exists() and any(line.startswith("FLEET-RESULT") for line in p.read_text().splitlines())
    return ssh(target, f"grep -q '^FLEET-RESULT' {path}").returncode == 0


def remote_herdr(target: str) -> str:
    out = ssh(target, f"export PATH={REMOTE_PATH}; command -v herdr")
    lines = [l for l in out.stdout.splitlines() if l.strip()]
    if out.returncode != 0 or not lines:
        fail(f"herdr is not on the PATH of {target}: {out.stderr.strip()[:200]}")
    return lines[-1].strip()


def attach_command(herdr: str, host: str, target: str, session: str | None, lane: str, remote_bins: dict) -> str:
    name = f"w{lane}"
    if host == "local":
        parts = [herdr] + (["--session", session] if session else []) + ["agent", "attach", name, "--takeover"]
        return " ".join(parts)
    if target not in remote_bins:
        remote_bins[target] = remote_herdr(target)
    return f"ssh -t {target} {remote_bins[target]} --session {session} agent attach {name} --takeover"


def aq(text: str) -> str:
    """A string for an AppleScript literal."""
    return text.replace("\\", "\\\\").replace('"', '\\"')


def configuration(command: str) -> str:
    return '{command:"%s", wait after command:true}' % aq(command)


def applescript(workers: list) -> str:
    """One window; the first four workers in its first grid, each further four in a new tab. The script returns the window id."""
    groups = [workers[i:i + PANES_PER_GRID] for i in range(0, len(workers), PANES_PER_GRID)]
    lines = ['tell application "Ghostty"', "\tactivate"]
    titled = []
    for g, group in enumerate(groups):
        first = group[0]
        if g == 0:
            lines.append(f"\tset w to new window with configuration {configuration(first['command'])}")
            lines.append(f"\tset t1_{g} to focused terminal of (selected tab of w)")
        else:
            lines.append(f"\tset tab_{g} to new tab in w with configuration {configuration(first['command'])}")
            lines.append(f"\tset t1_{g} to focused terminal of tab_{g}")
        # t2 splits t1 to the right, t3 splits t1 downward, t4 splits t2 downward: a 2x2 grid of equal panes
        if len(group) > 1:
            lines.append(f"\tset t2_{g} to split t1_{g} direction right with configuration {configuration(group[1]['command'])}")
        if len(group) > 2:
            lines.append(f"\tset t3_{g} to split t1_{g} direction down with configuration {configuration(group[2]['command'])}")
        if len(group) > 3:
            lines.append(f"\tset t4_{g} to split t2_{g} direction down with configuration {configuration(group[3]['command'])}")
        for i, worker in enumerate(group, start=1):
            titled.append(f"\tset name override of t{i}_{g} to \"{aq(worker['title'])}\"")
    lines += titled
    lines += ["\treturn id of w", "end tell"]
    return "\n".join(lines) + "\n"


def close_old(state: Path) -> None:
    if not state.exists():
        return
    old = state.read_text().strip()
    if not old:
        return
    script = f'tell application "Ghostty"\n\ttry\n\t\tclose window (first window whose id is "{aq(old)}")\n\tend try\nend tell\n'
    run(["osascript", "-"], stdin=script)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("lanes", nargs="*")
    ap.add_argument("--all", action="store_true", help="include lanes whose worker has written FLEET-RESULT")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--keep-old", action="store_true")
    ap.add_argument("--roster", type=Path, default=ROSTER)
    ap.add_argument("--state", type=Path, default=STATE)
    args = ap.parse_args()

    herdr = shutil.which("herdr") or ("/opt/homebrew/bin/herdr" if Path("/opt/homebrew/bin/herdr").exists() else None)
    if not herdr:
        fail("herdr is not installed here")
    roster = read_roster(args.roster)
    wanted = {lane[1:] if lane not in {l for _, l in roster} and lane.startswith("w") else lane for lane in args.lanes}
    unknown = wanted - {l for _, l in roster}
    if unknown:
        fail(f"not on the roster: {', '.join(sorted(unknown))}")
    machines = saved_machines(herdr)

    workers, remote_bins, skipped = [], {}, []
    for host, lane in roster:
        if wanted and lane not in wanted:
            continue
        name = f"w{lane}"
        if host == "local":
            target, session = "local", None
            if not agent_alive(herdr, host, None, name):
                session = "loops" if agent_alive(herdr, host, "loops", name) else None
                if session is None:
                    skipped.append(f"{name} on {host}: no such herdr agent")
                    continue
        else:
            if host not in machines:
                fail(f"{host} is not a saved herdr machine (`herdr machine list`)")
            target, session = machines[host]
            if not agent_alive(herdr, host, None, name):
                skipped.append(f"{name} on {host}: no such herdr agent")
                continue
        if not args.all and not wanted and lane_finished(host, target, lane):
            skipped.append(f"{name} on {host}: finished (--all shows it)")
            continue
        workers.append({
            "lane": lane, "host": host, "title": f"{lane} @ {socket.gethostname().split('.')[0] if host == 'local' else host}",
            "command": attach_command(herdr, host, target, session, lane, remote_bins),
        })

    for note in skipped:
        print(f"skipped {note}")
    if not workers:
        fail("no live worker to show")
    script = applescript(workers)
    if args.dry_run:
        print(script)
        for w in workers:
            print(f"# {w['title']}: {w['command']}")
        return
    if not args.keep_old:
        close_old(args.state)
    out = run(["osascript", "-"], stdin=script)
    if out.returncode != 0:
        hint = " Allow it in System Settings > Privacy & Security > Automation." if "-1743" in out.stderr else ""
        fail(f"Ghostty refused the script: {out.stderr.strip()}{hint}")
    window = out.stdout.strip().splitlines()[-1]
    args.state.parent.mkdir(parents=True, exist_ok=True)
    args.state.write_text(window + "\n")
    print(f"opened Ghostty window {window}: {len(workers)} worker(s) in {-(-len(workers) // PANES_PER_GRID)} grid(s)")
    for w in workers:
        print(f"  {w['title']}")
    print("typing in a pane goes to that worker; close the window to detach (the worker keeps running)")


if __name__ == "__main__":
    main()

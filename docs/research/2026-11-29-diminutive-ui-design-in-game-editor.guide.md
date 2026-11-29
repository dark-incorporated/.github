# How small and how hidden the Dark Factory's chrome can be — a guide

Explains [Diminutive chrome in the Dark Factory: how small and how hidden the editor's interface can be](2026-11-29-diminutive-ui-design-in-game-editor.md). Status: proposals, not yet decided.

## What you are deciding

The question: how small and how hidden can the editor's chrome be while you stay fast, still find what exists, and keep track of the Night Shift?
The options are:

- Leave it as it is: Work and Look, a 24 px rule that nothing measures, and a hand-back that opens the moment the Night Shift asks.
- Take the seven changes recommended below.
- Also take three ideas ranked lower: a card at the piece under the cursor, a time budget for things that appear on demand, and a view the Night Shift may borrow.

The recommendation is the seven, because Look already hides nearly everything; what is missing is when the Night Shift may interrupt, one place for its cue, and tests that keep small chrome honest.
How sure: six of the seven rest on measured studies, none in an editor, so carrying them over is reasoned; the Art share's second number is reasoned.
Recorded sessions showing that a hand-back almost never arrives mid-gesture would demote the first change.

## The problem, in one scene

You are furnishing the bedroom map in Look, with every panel folded and the room filling the window.
You are dragging the sofa into place.
The Night Shift, the agent that works your notes, turns the armchair and the pouffe and hands its work back.
A question box opens over the room at once.
Its highlighted answer is Undo 2 operations, and its hint says Y proceeds.
On the map, Y also tips a piece, so a key meant for the sofa can undo the Night Shift's whole task.
Later the Night Shift asks about another note, and the question waits in a panel that Look has folded.
After your drag, nothing lists what it changed while your hands were busy.

## Today's editor

In Work, the room gets 41% of the window; two docks, a toolbar and a status band take the rest.
A small chip over the room names the oldest Night Shift change you have not seen, and how many more wait, with a Look button.
The status band's agent light says whether the editor's self-test reached an agent, not what the Night Shift is doing.

<img src="media/2026-11-29-diminutive-ui-design-in-game-editor/today-work.png" alt="The bedroom in Work: the Inspector and Place docks on either side, the look chip naming the armchair's turn above the room, the agent light and the Art 41% control in the status band.">

*Work: two docks, the look chip, the agent light and the Art control; still, map bedroom.*

Look is one press away, on the Art control or with Shift+Cmd+M.
It folds everything except the Art control, so the room gets the whole window.

<img src="media/2026-11-29-diminutive-ui-design-in-game-editor/today-look-wide.png" alt="The same bedroom in Look: no menus, docks or status band, only the axis gizmo and a small Art 100% label in the corner.">

*Look at rest: the Art control is the only chrome left; still, map bedroom.*

The look chip survives Look, and so does the hand-back question; nothing else from the Night Shift does.
Opening the terminal for a task takes the room from 41% to 29%.
Each workspace keeps one layout, and Reset layout returns its default, not the docks you had.

<sub>Sources: research document, [The Dark Factory today](2026-11-29-diminutive-ui-design-in-game-editor.md#the-dark-factory-today); the stills were seen running; the rest is read in the code at the stills' commit: `shell_view.rs:1-11`, `shell_view.rs:552-590`, `follow.rs:555-627`, `terminal_agent.rs:576-584`, `settings.rs:483`, `docs/ui/vision.md:145-146`.</sub>

## Words you need

- **Chrome**: everything the editor draws that is not your map: menus, panels, toolbars, the status band, and chips over the room.
- **Work and Look**: the two states of the Art control. Work is today's layout; Look folds all chrome but that control.
- **Art share**: how much of the window the room gets, shown on the Art control as a percentage.
- **Look chip**: the small label over the room that names a Night Shift change you have not seen yet; its Look button, or Shift+Cmd+L, shows it to you.
- **Hand-back**: the Night Shift's question at the end of a task: keep its work, or undo all of it.

## Asks wait for a break

**What you would see.**
You finish your drag, and two seconds later the Night Shift's question opens.
While you drag, a Y you press tips the piece and undoes nothing.
If the panel you chose for answering is folded, the question opens over the room instead of waiting where you cannot see it.

<img src="media/2026-11-29-diminutive-ui-design-in-game-editor/today-handback.png" alt="In Look, the hand-back question covers the middle of the room, with Undo 2 operations highlighted above Keep and the hint Y proceeds, N stops.">

*Today the question opens in Look the moment the Night Shift asks, with Undo highlighted; still, map bedroom.*

```mermaid
flowchart TD
    A["The Night Shift hands back its work"] --> B{"Are your hands on the view: a drag, a key, a scroll?"}
    B -- "no" --> D["The question opens"]
    B -- "yes" --> C["The question waits; a Y you press tips the piece"]
    C --> E["Two seconds after your hands stop"]
    E --> D
    D --> F{"Is the panel you chose for answering on screen?"}
    F -- "yes" --> G["It asks in that panel"]
    F -- "no" --> H["It asks in the box over the room"]
```

*The hold, proposed; schematic.*

**What it costs.**
The editor already knows when your hands are on the view, because the camera waits the same two seconds before following the Night Shift.
The question reads that signal and waits in the existing hand-back slot; the Night Shift learns nothing about your gestures.
If you keep working without a pause, the question waits until you stop.

**How sure.**
Evidence: measured in studies of interruptions at work, none of them in an editor.
Balance: net gain.

<sub>Sources: research document, [I1. Asks wait for a break](2026-11-29-diminutive-ui-design-in-game-editor.md#i1-asks-wait-for-a-break-the-hand-back-is-held-until-the-persons-gesture-ends); code `follow.rs:57-63`, `follow.rs:188-195`, `night_shift.rs:62-66`, `ops_brp.rs:4254-4258`, `ops_brp.rs:4305-4311`, `present.rs:6-12`, `docs/guide/keys.md:98`; Iqbal and Bailey 2006, 10.1145/1124772.1124882; Iqbal and Bailey 2008, 10.1145/1357054.1357070; Horvitz 1999, 10.1145/302979.303030.</sub>

## A target audit, with your list of exceptions

**What you would see.**
Nothing changes on screen until a control shrinks too far.
A test lays the editor out at each interface size and measures every control it draws.
A control under 24 px fails only when a 24 px circle centred on it touches another control, which is the accessibility standard's own rule.
The 12 px divider between docks is under 24 px, so it goes first on a list you keep, with your reason.

<img src="media/2026-11-29-diminutive-ui-design-in-game-editor/target-audit.svg" alt="Four cases at four times size: a 24 px control passes, a 16 px control with a clear circle passes, a 16 px control whose circle touches its neighbour fails, and the 12 px divider passes because the list names it.">

*The spacing rule the audit applies, and the one named exception; schematic.*

**What it costs.**
One headless test and one list in the repository; the Night Shift is not involved.
It rules out a floor in millimetres and a density setting; the interface size already serves a dense screen.

**How sure.**
Evidence: measured in pointing studies, with the spacing rule taken from the standard.
Balance: trade-off: a list you must keep, in exchange for a floor that cannot drift.

<sub>Sources: research document, [I2. A target audit of the rendered layout](2026-11-29-diminutive-ui-design-in-game-editor.md#i2-a-target-audit-of-the-rendered-layout-with-an-allow-list-the-owner-writes); code `docs/ui/vision.md:31`, `style/editor.yaml:105`, `settings.rs:57`; MacKenzie and Buxton 1992, 10.1145/142750.142794; Song et al. 2012, 10.1080/10447318.2011.618096; Michalski 2012, 10.1016/j.chb.2011.07.010; WCAG 2.2, Understanding SC 2.5.8.</sub>

## One Night Shift cue in Look

**What you would see.**
The look chip becomes the one Night Shift mark in Look; a held question still opens its box when you pause.
It has three states, each with its own word and shape: a change you have not seen, a question waiting for you, and a write refused while you paused the Night Shift.
When nothing waits, there is no chip at all.

<img src="media/2026-11-29-diminutive-ui-design-in-game-editor/concept-cue-asking.png" alt="A concept of the bedroom in Look with one small chip at the top left, a question mark, the words Night Shift asks: square to the sofa, or angled?, and a Look button, and a thin outline round the armchair.">

*The chip asking about the armchair, in Look; concept, google/gemini-3-pro-image, not the editor.*

It never pulses, and colour is never its only signal.
The Art control and the agent light keep their meaning.

**What it costs.**
Two states are added to a chip that exists; nothing is stored.
Any later idea that wants a mark in Look uses this chip instead of adding its own.
It bends your rule that Look keeps only the Art control, though the chip already survives Look today.

**How sure.**
Evidence: measured in lab studies of peripheral cues, none with an agent in the same scene.
Balance: trade-off: one cue in Look, against the empty screen you chose.

<sub>Sources: research document, [I3. One Night Shift cue in Look](2026-11-29-diminutive-ui-design-in-game-editor.md#i3-one-night-shift-cue-in-look-the-look-chip-blank-at-rest-with-asking-and-refused); code `follow.rs:555-627`, `follow.rs:1196-1201`, `editor.rs:4046-4055`, `editor.rs:7288-7308`, `shell_view.rs:479-486`, `shell_view.rs:558-561`; Baudisch et al. 2002, 10.1145/503376.503423; Maglio and Campbell 2000, 10.1145/332040.332438; Pu et al. 2025, 10.1145/3706598.3713357.</sub>

## The Art share, net of what floats on it

**What you would see.**
The Art control keeps saying 100% in Look, even while the chip covers part of the room.
The editor's state report gains a second number beside it: the room's area less the chips floating over it.

<img src="media/2026-11-29-diminutive-ui-design-in-game-editor/share-net.png" alt="The bedroom in Look after a Night Shift change: the look chip covers the top left of the room while the Art control in the corner still reads 100%.">

*The chip covers part of the room, and the control still counts it as art; still, map bedroom.*

A test also walks window and interface sizes.
It checks that the room never shrinks past its floor, and that the Art control, the menu and the Night Shift's cue stay on screen.

**What it costs.**
One number in the state report and one sweep test.
The label you see stays as it is, and the rules that fold panels stay too.

**How sure.**
Evidence: reasoned; the one overlay study found size made no difference, so the number reports the art left, not a cost.
Balance: net gain.

<sub>Sources: research document, [I4. Art share net of overlays, and one sweep](2026-11-29-diminutive-ui-design-in-game-editor.md#i4-art-share-net-of-overlays-and-one-sweep-over-window-sizes); code `ops_brp.rs:783-796`, `style/editor.yaml:97-108`, `workspace.rs:317`, `workspace.rs:333`, `shell_view.rs:292-365`, `surface.rs:467-479`; Caroux et al. 2023, 10.1080/0144929x.2022.2081609; Jiang et al. 2019, 10.1145/3290605.3300643.</sub>

## Arrangements, with one swap back

**What you would see.**
You open the terminal for a task, and the room drops from 41% to 29%.
Today Reset layout gives you the default, not your docks.
With this change, you save your usual layout under a name, switch to another for the task, and one command swaps back.

<img src="media/2026-11-29-diminutive-ui-design-in-game-editor/today-terminal.png" alt="The bedroom in Work with the terminal open across the bottom quarter of the window and the Art control reading 29%.">

*The terminal takes the room from 41% to 29%; still, map bedroom.*

**What it costs.**
Each arrangement is a full copy of the dock layout, kept in your settings.
Every action is an ordinary command, so keys, the palette and the Night Shift reach it alike; the Night Shift does not suggest arrangements.
You decide whether a project's layout sits under yours or over it; today a project's replaces yours, and this research favours yours first.

**How sure.**
Evidence: measured in field and lab studies of personal and adaptable menus.
Balance: trade-off: a change to which layout wins, against docks you no longer rebuild by hand.

<sub>Sources: research document, [I5. Arrangements with a swap-back slot](2026-11-29-diminutive-ui-design-in-game-editor.md#i5-arrangements-named-layouts-with-one-swap-back-slot-and-the-persons-layout-first); code `settings.rs:483`, `settings.rs:914-919`, `ui.rs:372-400`; McGrenere et al. 2002, 10.1145/503376.503406; Park et al. 2007, 10.1016/j.ergon.2007.04.006; Bunt et al. 2004, 10.1145/964442.964465.</sub>

## Legibility over the art

**What you would see.**
Nothing new on screen.
A test opens a bright map and a dark one, in Work and in Look, at the smallest, default and largest text sizes.
It measures each floating chip's text against its backing, and the backing against the art behind it.

<img src="media/2026-11-29-diminutive-ui-design-in-game-editor/chip-over-art.png" alt="A close view of the look chip in Look: light text on a dark backing and an amber Look button, over the orange sofa and the room behind it.">

*The chip's backing over bright, changing art; still, map bedroom.*

**What it costs.**
One capture test, using the picture the editor already takes; no clutter score and no new capture mode.
It fails when a chip's contrast drops below the standard's ratios for text and for marks.

**How sure.**
Evidence: measured in a lab study of transparent palettes, with contrast ratios from the standard.
Balance: net gain.

<sub>Sources: research document, [I6. Legibility over the art for every floating chip](2026-11-29-diminutive-ui-design-in-game-editor.md#i6-legibility-over-the-art-for-every-floating-chip); code `shell_view.rs:565-568`, `shell_view.rs:586-590`, `follow.rs:1256`, `follow.rs:1261`; Harrison et al. 1995, 10.1145/215585.215669; Cauz et al. 2024, 10.1007/s10055-024-00949-6.</sub>

## Since you looked

**What you would see.**
You come back from Look, or from a long drag, and the chip says how many Night Shift changes you have not seen.
Shift+Cmd+L walks them, oldest first, and frames each placement; a change with nothing to frame, such as a terrain edit, is named in the chip.
Looking at the last one clears the count, and your drag no longer throws the list away.

<img src="media/2026-11-29-diminutive-ui-design-in-game-editor/concept-since-you-looked.png" alt="A concept of the bedroom in Look with a chip reading 3 Night Shift changes since you looked and a blank amber button, and the armchair, pouffe and potted tree outlined and numbered 1 to 3.">

*Three unseen changes, counted and numbered; concept, google/gemini-3-pro-image, not the editor.*

**What it costs.**
The editor remembers, for you alone, the last line of the change log you looked at, and keeps it across restarts.
Keep all and Undo all stay on the hand-back, never on the chip.
When the log is very long, the count reads at least the number found in its tail.

**How sure.**
Evidence: measured for task-relevant awareness; the design itself is reasoned.
Balance: uncertain trade-off: a remembered place in the log, against a list that today vanishes.

<sub>Sources: research document, [I7. Since you looked](2026-11-29-diminutive-ui-design-in-game-editor.md#i7-since-you-looked-a-watermark-replaces-the-look-chips-volatile-queue); code `follow.rs:487-499`, `agent_view.rs:41-42`, `ops.rs:126-128`, `session.rs:22-27`; Matthews 2006, 10.1145/1142405.1142457; Gutwin and Greenberg 2002, 10.1023/a:1021271517844; van de Merwe et al. 2024, 10.1177/00187208221077804.</sub>

## How it fits

| Idea | Serves (`VISION.md` goal) | Strains | Lands in (`docs/ARCHITECTURE.md` layer) |
|---|---|---|---|
| Asks wait for a break | 2, one vocabulary: the same question for every door | none | authoring: the editor |
| Target audit | 6, the record is in the repository: the exceptions and their reasons | the editor's 24 px rule as written | authoring: the editor; Interface: the toolkit's skins |
| One cue in Look | 7, one loop per repository, whose automation is bounded and observable | your rule that Look keeps only the Art control | authoring: the editor |
| Art share, net | 5, every visible change ships a picture, so a claim is checked at a glance | none | authoring: the editor and its agent door |
| Arrangements | 2, one vocabulary: commands for keys, palette and agent alike | a project's layout no longer wins by default | authoring: the editor's settings |
| Legibility | 5, every visible change ships a picture | none | authoring: the editor's capture test |
| Since you looked | 6, the record is in the repository, and 7, nobody trusts an agent's memory: it reads the log | none | authoring: the editor |

The target audit, arrangements and the legibility test depend on nothing and can start the same day.
The cue comes before the ideas that read it.

```mermaid
flowchart LR
    W["Asks wait for a break"] -. "gives it a question to show" .-> C["One cue in Look"]
    C --> S["Since you looked"]
    C --> N["Art share, net, and the sweep"]
    T["Target audit"]
    A["Arrangements"]
    L["Legibility over the art"]
```

*The order to build them in; schematic.*

## Alternatives and what would decide them

- **Hold the question, or move its Yes off Y.** Moving the key removes the mis-press but not the cost of the interruption; counting how often a hand-back arrives mid-gesture in recorded sessions decides it.
- **A spacing audit, or a flat 24 px floor with named exceptions.** If the first run fails only the divider, the flat floor is simpler.
- **The look chip as the cue, or a mark on the Art control.** The Art control is yours to change; the chip already survives Look.
- **A second number, or a new meaning for the Art label.** A second number lets the sweep compare both before the label changes.
- **Your layout over the project's, or the reverse.** Whether any game repository commits a team layout decides it.
- **A legibility test, or a rule that every floating chip has an opaque backing.** The rule is enough until someone proposes a translucent overlay.
- **A count kept for each person, or one for the repository.** One for the repository would let the Night Shift read what you have seen.
- **Leaving it as it is.** It costs nothing now, and the hand-back keeps arriving mid-gesture.

The three ranked lower are in [the ranked ideas](2026-11-29-diminutive-ui-design-in-game-editor.md#i8-a-dwell-card-at-the-piece-which-one-the-verbs-will-move-and-their-keys).

## Open questions and what is not yet true

- None of the seven is in the editor; the idea sections describe proposals.
- No issue is filed for any of the seven yet; each gets one once you decide it.
- The two concept images are made by an image model from a real still; the editor does not look like that.
  The asking concept was redrawn, since its first button read L, not Look; a redraw of the other dropped a chair, so its first, with a blank button, stays.
- Not yet true today: nothing measures the 24 px rule, the look chip has no asking or refused state, and its list of unseen changes is cleared by your first gesture.
- No source measured an agent working in the same 3D scene as a person, and only one study measured a game editor's usability, with seven developers.
- Five questions are open for you:
  - does the Art share's second number stay among the seven, now that its reasoned evidence would rank it below them;
  - may the look chip be the one Night Shift mark in Look;
  - should a project's layout sit under yours or over it;
  - should the editor's rule on shortcut badges say a held key, since the editor binds them to K rather than a modifier;
  - should the rule that regions never overlap allow a short-lived mark at an object?

<sub>Sources: research document, [Guidance this contradicts](2026-11-29-diminutive-ui-design-in-game-editor.md#guidance-this-contradicts), [Alternatives and what would decide them](2026-11-29-diminutive-ui-design-in-game-editor.md#alternatives-and-what-would-decide-them) and [Method and limits](2026-11-29-diminutive-ui-design-in-game-editor.md#method-and-limits); code `docs/ui/vision.md:22`, `docs/ui/vision.md:24`, `keys.rs:1697-1698`, `settings.rs:914-919`.</sub>

## Sources

Labels are the research document's: *measured* is a number from a study, *reasoned* is argued without one, *reported* is a vendor's or a standard's own statement.
A line number (l.N) is the line of the source's text in home-still, where `cite` checked it.

| Finding | Number | Source | Label |
|---|---|---|---|
| Interrupting at random costs time and errors, by the earlier studies this paper cites: "interrupting tasks at random moments can cause users to take up to 30% longer to resume the tasks, commit up to twice the errors" (l.89) | up to 30% longer to resume, up to twice the errors | Iqbal and Bailey 2006, [10.1145/1124772.1124882](https://doi.org/10.1145/1124772.1124882) | measured |
| Holding a notification for a break cuts frustration and reaction time (l.1) | mean deferral 88.6 s (l.268) | Iqbal and Bailey 2008, [10.1145/1357054.1357070](https://doi.org/10.1145/1357054.1357070) | measured |
| A cue in the field of view is seen while working: "The two-monitor setup provided much less support for peripheral vision and which led to a 254% higher collision rate." (l.325) | 254% more rock hits, over twice the nail hits (l.305) | Baudisch et al. 2002, [10.1145/503376.503423](https://doi.org/10.1145/503376.503423) | measured |
| Motion is the expensive part of a peripheral display (l.243) | none | Maglio and Campbell 2000, [10.1145/332040.332438](https://doi.org/10.1145/332040.332438) | measured |
| For a wide, short control the smaller side sets the difficulty (l.356) | highest correlation, lowest error of the models tested (l.356) | MacKenzie and Buxton 1992, [10.1145/142750.142794](https://doi.org/10.1145/142750.142794) | measured |
| The limit on shrinking is an angle at the eye, not a pixel count | 17.1 minutes of arc (l.488) | Song et al. 2012, [10.1080/10447318.2011.618096](https://doi.org/10.1080/10447318.2011.618096) | measured |
| Bigger toolbar buttons were faster (l.1212) | 22, 30 and 38 px buttons (l.81) | Michalski 2012, [10.1016/j.chb.2011.07.010](https://doi.org/10.1016/j.chb.2011.07.010) | measured |
| A target under 24 px passes when no other target is too close (l.64) | 24 px (l.72) | W3C, [Understanding SC 2.5.8](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) | reported |
| Picking from a half-transparent palette is in most cases about as fast as from an opaque one: "In most cases transparency levels of 50% and 0% (opaque) seem to work about equally well, independent of icon type or background." (l.443) | 90% transparency unusable (l.443) | Harrison et al. 1995, [10.1145/215585.215669](https://doi.org/10.1145/215585.215669) | measured |
| An overlay's size made no measured difference; removing the readouts the main task needs did | no effect of overlay size on performance (l.198) | Caroux et al. 2023, [10.1080/0144929x.2022.2081609](https://doi.org/10.1080/0144929x.2022.2081609) | measured |
| A layout can say which widgets go first as the window shrinks (l.342) | none | Jiang et al. 2019, [10.1145/3290605.3300643](https://doi.org/10.1145/3290605.3300643) | reasoned and reported |
| Most people live in a small personal layer one click from the full one | 14 of 19 spent half their time or more in it (l.170); the toggle rated 4.5 of 5 (l.255) | McGrenere et al. 2002, [10.1145/503376.503406](https://doi.org/10.1145/503376.503406) | measured |
| The menu people adapted beat the menus that adapted themselves | 75% found the adaptive split menu confusing once frequencies changed (l.494) | Park et al. 2007, [10.1016/j.ergon.2007.04.006](https://doi.org/10.1016/j.ergon.2007.04.006) | measured |
| Task-relevant information helps most, and change detection adds a little, in an earlier study this thesis proposal reports (l.43) | none | Matthews 2006, [10.1145/1142405.1142457](https://doi.org/10.1145/1142405.1142457) | measured |
| Showing what automation does looks promising for awareness, without adding workload, where people supervise it (l.15) | 17 studies | van de Merwe et al. 2024, [10.1177/00187208221077804](https://doi.org/10.1177/00187208221077804) | measured |

The stills are bevy_dark_factory `2ae918ea`, captured with the editor's own still tool on big under Xvfb 1280×720, map bedroom, on 2026-11-29.
Two were taken after the Night Shift turned the armchair or the pouffe while a key was held, one after it handed both turns back in Look, and two before either turn.

Code locations at that commit, all under `crates/bevy_dark_factory/src/` unless named:

- `shell_view.rs:1-11`, `:552-590`: what Look folds, and the Art control.
- `follow.rs:57-63`, `:188-195`: the two-second wait while your hands are on the view.
- `follow.rs:487-499`: your first gesture clears the list of unseen changes.
- `follow.rs:555-627`, `:1196-1201`, `:1256-1261`: the look chip, made only when needed, and its backing.
- `night_shift.rs:62-66`, `ops_brp.rs:4305-4311`: the hand-back opens as a box unless the AGENT block is open and you turned on answering hand-backs there.
- `ops_brp.rs:4254-4258`: a second hand-back is refused while one waits.
- `present.rs:6-12`, `docs/guide/keys.md:98`: the box's Yes is Undo, and Y also tips a piece.
- `terminal_agent.rs:576-584`: the agent light is the self-test.
- `ops_brp.rs:783-796`: the Art share is the room's region over the window.
- `settings.rs:483`, `:914-919`: one layout per workspace, and a project's layout replaces yours.
- `style/editor.yaml:97-108`: the room's floors and the 12 px divider.
- `docs/ui/vision.md:22`, `:24`, `:31`: no overlapping regions, badges while a modifier is held, and the 24 px rule.
- `keys.rs:1697-1698`: the badges are bound to K.
- `ops.rs:126-128`, `session.rs:22-27`: the log's line numbers, and your session file, kept outside the repository.

# A visibly different shell: the room fills the window and the chrome recedes until called — a guide

Explains [A visibly different Dark Factory shell](2026-12-01-viewport-first-editor-shell.md). Status: proposals, not yet decided.

## What you are deciding

The question: which of fifteen changes should the editor take?
The aim: the room fills the window, the shell recedes until you call it, and you and the Night Shift still see each other.
The options are:

- Leave it as it is: Work, Look, and Cmd+B for the left panel.
- Take all fifteen changes below, in rank order, as you chose at the last checkpoint.
- Take only the ten that the checkpoint form had ticked.

The recommendation is the fifteen.
No study measures an authoring tool with its chrome removed, so a larger redesign would rest on nothing.
Each of these changes is small, can be taken back, and answers something Look hides today.
How sure: eight rest on measured studies and seven on reasoning from other tools, and none of the studies is of an editor.
A timed test of people finding changed pieces, with and without marks, would settle the first change.

## The problem, in one scene

You are furnishing the bedroom, and you press Look so that the room fills the window.
You drag the sofa to the wall.
While your hands are busy, the Night Shift turns the armchair and the pouffe from a note you left earlier.
In Look a small count says that something changed, and nothing on the room says which piece.
You bring the shell back and the bars return at once.
The left panel takes a third of a second, and the room's share counts up through numbers it never rests at.
Switch workspace in Look and nothing on screen tells you where you arrived.

## Today's editor

In Work the room gets 41 per cent of the window; the docks, the bars and the status band take the rest.

<img src="media/2026-12-01-viewport-first-editor-shell/today-work.png" alt="The editor in Work over the bedroom map, with five numbered boxes: the three bars at the top, the left dock, the cue reading a change not yet looked at, the right dock and the Art control reading 41 per cent.">

*Work today, from a capture of the running editor.*

Look is one press away, on the Art control or with Shift+Cmd+M.
It folds every bar, both docks and the toolbar, so the room gets nearly the whole window.
What stays is the Art control, the compass, toasts, the notes' pills and one cue that says what the Night Shift has done.

<img src="media/2026-12-01-viewport-first-editor-shell/today-look.png" alt="The same room in Look: no bars and no docks. Three numbered boxes mark the cue at the top left, the compass at the bottom left and the Art control at the bottom right, which reads 100 per cent.">

*Look today: one press folds everything except the cue, the compass and the Art control.*

Between the two there is only Cmd+B, which folds the left panel.

<img src="media/2026-12-01-viewport-first-editor-shell/today-left-folded.png" alt="Work with the left dock slid shut by Cmd+B: the icon rail stays at the left edge, the right dock, the toolbar and the status band remain, and the Art control reads 56 per cent. Three numbered boxes mark the left dock, the right dock and the Art control.">

*Cmd+B today: the left dock folds to its icon rail and the room reaches 56 per cent of the window.*

## Words you need

- **Look**: the state in which the editor folds its chrome so the room fills the window; **Work** is the layout before it.
- **The cue**: the one small chip in Look that says what the Night Shift is doing.
- **Hand-back**: the Night Shift's question at the end of a turn: keep its work or undo all of it.
- **Held note**: a note the Night Shift has claimed, with the pieces it declares it will write.
- **Skin**: the set of colours the editor is drawn in.

## A mark on pieces the Night Shift changed

**What you would see.**
In Look, a thin line under the armchair and the pouffe says that the Night Shift changed them since you last looked.
The sofa you moved has none.
Your own next edit of the armchair clears its line, and so does looking at it.

<img src="media/2026-12-01-viewport-first-editor-shell/concept-marks.png" alt="A concept image of the bedroom in Look with a thin cyan line on the floor along the near edge of the armchair and of the small patterned cube beside it, and none at the sofa.">

*The marks on the changed pieces, proposed; a concept image, not the editor.*

**What it costs.**
One more thing drawn over the room, outside the window's layout.
Cues drawn at the object were called cluttered in the one study that measured them.
**How sure.** Evidence: measured in studies, none in an editor. Balance: trade-off.

<sub>Sources: research document, [A mark on every piece the Night Shift changed](2026-12-01-viewport-first-editor-shell.md#i1-a-mark-on-every-piece-the-night-shift-changed-that-you-have-not-looked-at); code `follow.rs:78`, `oplog_index.rs:102`; Molina 2024 (10.1016/j.jss.2024.112276), Park 2026 (10.1145/3772318.3790793).</sub>

## A ring on what a held note will write

**What you would see.**
While the Night Shift holds your note, the pieces it will write are ringed, and a small chip names who holds it.
The ring and the chip go when the hold ends.

<img src="media/2026-12-01-viewport-first-editor-shell/concept-ring.png" alt="A concept image of the bedroom in Look with a ring on the floor round the armchair and another round the side table, and a second chip under the cue reading Night Shift holds: tidy the bedroom.">

*Rings and a chip while a note is held, proposed; a concept image, not the editor.*

**What it costs.**
A 24 px chip over the room, and a ring drawn before anything changes; today a ring only appears after a write lands.
**How sure.** Evidence: measured in studies, none in an editor. Balance: trade-off.

<sub>Sources: research document, [A ring on what a held note declares it will write](2026-12-01-viewport-first-editor-shell.md#i2-a-ring-on-what-a-held-note-declares-it-will-write-and-who-holds-it); code `blueprint_model/src/notes.rs:330-375`; Lehmann 2026 (10.1145/3772318.3790648), Piumsomboon 2019 (10.3389/frobt.2019.00005).</sub>

## The way back from Look is one frame

**What you would see.**
You press the Art control and the whole shell is back in the next frame, with the share at its Work number.
Dragging the divider still glides.

<img src="media/2026-12-01-viewport-first-editor-shell/one-frame.svg" alt="Two lines over the frames after the press: today the left panel glides in over about eighteen frames; proposed, it is back in the first frame, inside the 41 millisecond budget.">

*Today the panel takes 0.3 s to arrive; proposed, one frame; schematic.*

**What it costs.**
Cmd+B keeps its slide, because a test pins it; only the Look chord and the Art control change.
**How sure.** Evidence: measured in studies, none in an editor. Balance: net gain.

<sub>Sources: research document, [The way back from Look is one frame](2026-12-01-viewport-first-editor-shell.md#i3-the-way-back-from-look-is-one-frame); code `style/editor.yaml:76`, `harness.rs:702`; Declé 2009 (10.1145/1613858.1613899).</sub>

## Look names the workspace you are in

**What you would see.**
In Look a small mark at the bottom left of the room reads Map with its chord, and changes when you press Cmd+4.
It is not a control, and it is not drawn in Work.

<img src="media/2026-12-01-viewport-first-editor-shell/concept-workspace.png" alt="A concept image of the bedroom in Look with a small chip at the bottom left, beside the compass, reading Map Cmd+2 with a map icon.">

*The workspace's name in Look, proposed; a concept image, not the editor.*

**What it costs.**
24 px of the room's corner, clear of the compass in a small window.
**How sure.** Evidence: reasoned. Balance: net gain.

<sub>Sources: research document, [Look names the workspace you are in](2026-12-01-viewport-first-editor-shell.md#i4-look-names-the-workspace-you-are-in); code `workspace.rs:52`, `shell_view.rs:454-508`; Godot manual First look, Unreal manual Viewport controls, Houdini Interface intro.</sub>

## The Night Shift reads your attention before it moves the view

**What you would see.**
If your hands are on the view when the Night Shift asks to frame a piece, the view stays put.
It moves two seconds after your hands stop.
The Night Shift is told that it waited, and why.

```mermaid
flowchart TD
    A["The Night Shift asks the editor to frame a piece"] --> B{"Are your hands on the view: a drag, a scroll or a held key?"}
    B -- "no" --> C["The view moves now, as it does today"]
    B -- "yes" --> D["The view stays; the Night Shift is told that it waited"]
    D --> E["Two seconds after your hands stop"]
    E --> C
```

*The wait, proposed; schematic.*

**What it costs.**
A new field the Night Shift can read, and a wait on one verb only.
**How sure.** Evidence: measured in studies, none in an editor. Balance: net gain.

<sub>Sources: research document, [The agent reads the person's attention](2026-12-01-viewport-first-editor-shell.md#i5-the-agent-reads-the-persons-attention-before-it-moves-the-view); code `follow.rs:56-66`; Lehmann 2026 (10.1145/3772318.3790648), Fairy Cursor (hci.ucsd.edu/papers/fairy.pdf).</sub>

## A lighter scope between Work and Look

**What you would see.**
One new key folds the menu bar, the chrome bar, the status band and the toolbar and keeps both docks.
The room grows by exactly the height of what folded, and the same key brings it back.
Blender and Photoshop each ship a level like this.

<img src="media/2026-12-01-viewport-first-editor-shell/lighter-scope.svg" alt="Two windows drawn as plain boxes. Work today has a menu bar, a chrome bar and a toolbar at the top, a status band at the bottom, a dock on each side and the room between them. The lighter scope folds the four bands and keeps both docks, so the room and the docks are taller.">

*The lighter scope, proposed; schematic.*

**What it costs.**
One more fixed chord, which a focused terminal must not receive as bytes.
**How sure.** Evidence: reasoned. Balance: net gain.

<sub>Sources: research document, [A lighter scope between Work and Look](2026-12-01-viewport-first-editor-shell.md#i6-a-lighter-scope-between-work-and-look-fold-the-bands); code `shell_view.rs:8-11`, `chords.rs:164`, `chords.rs:299-317`; Blender manual Areas, Photoshop Hide or show panels.</sub>

## Map and World keep the camera you left

**What you would see.**
You zoom into the bedroom, go to Project and come back, and the camera is still in the bedroom, not on the whole map.
A different map starts at its own framing.

```mermaid
flowchart LR
    A["You zoom into the bedroom on Map"] --> B["You press Cmd+4 for Project"]
    B --> C["The editor keeps the Map camera for this map"]
    C --> D["You press Cmd+2"]
    D --> E["Map returns to the zoomed bedroom"]
```

*The kept camera, proposed; schematic.*

**What it costs.**
A saved camera per workspace, Map and World only; Kit and Animation own a stage camera.
**How sure.** Evidence: reasoned. Balance: net gain.

<sub>Sources: research document, [Map and World keep the camera](2026-12-01-viewport-first-editor-shell.md#i7-map-and-world-keep-the-camera-the-person-left-them-at); code `screen.rs`, `tiles.rs:415-500`; Blender manual Workspaces.</sub>

## A kept hand-back can be looked at again

**What you would see.**
Come back at nine and the kept turns are a list.
Look on the third one frames the pieces it changed, and a turn you later undid reads as taken back.
There is no Undo button on a past turn.

```mermaid
flowchart TD
    A["The Night Shift hands back a turn"] --> B["You keep it, or undo all of it"]
    B --> C["A kept turn stays in a list"]
    C --> D["You press Look on a turn"]
    D --> E["The view frames the pieces that turn changed"]
    C --> F["A later undo of its changes marks it taken back"]
```

*Walking the kept turns, proposed; schematic.*

**What it costs.**
A list that grows with the night, and no per-turn undo until a guard can refuse it correctly.
**How sure.** Evidence: reasoned. Balance: net gain.

<sub>Sources: research document, [A kept hand-back can be looked at again](2026-12-01-viewport-first-editor-shell.md#i8-a-kept-hand-back-can-be-looked-at-again-turn-by-turn); code `present.rs`, `night_shift.rs`, `turn_ledger.rs`; Lehmann 2026 (10.1145/3772318.3790648), Chan 2024 (10.1145/3630106.3658948).</sub>

## The shell's state is on every still

**What you would see.**
A picture the editor takes for the Night Shift has a caption strip under it.
The strip names the map, the workspace, the scope, the window size and what was drawn over the room.

<img src="media/2026-12-01-viewport-first-editor-shell/still-caption.svg" alt="A picture of the bedroom with a caption strip under it naming the map, the workspace, the scope and the window size, and the same words in the editor's state beside it.">

*The caption is added to the file and never to the screen; schematic.*

**What it costs.**
22 px added to the file and not to the screen, so the room's share is untouched.
**How sure.** Evidence: reasoned, from agent cards. Balance: net gain.

<sub>Sources: research document, [The shell's state is readable by the agent](2026-12-01-viewport-first-editor-shell.md#i9-the-shells-state-is-readable-by-the-agent-and-written-on-every-still); Chan 2024 (10.1145/3630106.3658948), Molina 2024 (10.1016/j.jss.2024.112276).</sub>

## Inspect reports the art under a chip's words

**What you would see.**
You inspect the cue over a bright slope.
The report gives the patch behind its words: the darkest and the brightest one per cent, the mean, and whether the words read.

<img src="media/2026-12-01-viewport-first-editor-shell/art-under-words.svg" alt="A chip reading 3 changes since you looked over a bright snowy slope, a dashed box around its words, and an inspect report listing the darkest, the mean and the brightest values with a verdict.">

*An inspect report for one chip, with example numbers; schematic.*

**What it costs.**
A one-frame readback, during which the inspected chip is hidden and cannot be pressed.
**How sure.** Evidence: measured in studies, none of a chip over a live 3D render. Balance: uncertain trade-off.

<sub>Sources: research document, [Inspect reports the art under a chip's words](2026-12-01-viewport-first-editor-shell.md#i10-inspect-reports-the-art-under-a-chips-words); code `tests/floating_chips_stay_legible_over_any_art.rs`; Manghisi 2017 (10.1162/pres_a_00285), Leykin 2004, Merenda 2016.</sub>

## A skin derived from three seeds, refused by name

**What you would see.**
You write a base colour, an accent and a contrast in your style file.
If the text on a surface would read at 3.9 to 1, the editor keeps the last skin that worked and says which pair failed.
The three skins that ship stay as they are.

<img src="media/2026-12-01-viewport-first-editor-shell/seed-skin.svg" alt="Two rows: a readable seed of three colours becomes a ladder of surfaces and is used; a seed whose text would read at 3.9 to 1 is refused by name and the last skin stays.">

*A seed checked before it is shown; schematic.*

**What it costs.**
Parchment's warm hue and High contrast's 7 to 1 cannot be seeds, so they stay hand-written.
**How sure.** Evidence: measured in studies, none in an editor. Balance: trade-off.

<sub>Sources: research document, [A skin derived from three seeds](2026-12-01-viewport-first-editor-shell.md#i11-a-skin-derived-from-three-seeds-and-refused-by-name); `bevy_gooey/src/seed.rs:44,134`; While 2024 (10.1109/vis55277.2024.00050), Linear's theme post.</sub>

## A refused undo names and rings its blocker

**What you would see.**
You press Undo and the editor refuses, as today, but the message now has Show.
Show selects the piece in your way and rings it.
A second button undoes that line first.

```mermaid
flowchart TD
    A["You press Undo"] --> B{"Does a later change stand in the same place?"}
    B -- "no" --> C["The change is undone"]
    B -- "yes" --> D["The editor refuses and says why, as today"]
    D --> E["The message gains Show, which selects and rings the piece in the way"]
    E --> F["A second button undoes that line first"]
```

*The refused undo, proposed; schematic.*

**What it costs.**
It needs the finer undo guard, or the blocker is the whole map.
**How sure.** Evidence: measured in studies, none in an editor. Balance: uncertain trade-off.

<sub>Sources: research document, [A refused undo names and rings its blocker](2026-12-01-viewport-first-editor-shell.md#i12-a-refused-undo-names-and-rings-its-blocker); code `oplog_index.rs:160-200`; Masson 2024 (10.1145/3613904.3642462), Park 2026 (10.1145/3772318.3790793).</sub>

## The hand-back card shows the turn's before and after

**What you would see.**
The hand-back card shows two small pictures of the room, before the turn and after it, beside Keep and Undo all.
If the camera moved between them the caption says so.
Where no picture could be taken, the box reads as a caption.

Today:

<img src="media/2026-12-01-viewport-first-editor-shell/today-handback.png" alt="The hand-back card over the bedroom in Look, with three numbered boxes: the card, its steps listing the two turns by name, and its two buttons, Undo 2 operations and Keep.">

*Today's hand-back card, from a capture of the running editor.*

Proposed:

<img src="media/2026-12-01-viewport-first-editor-shell/concept-pair.png" alt="A concept image of the hand-back card in which two small pictures of the room, captioned Before and After, replace the steps, with the caption camera moved under them and the two buttons unchanged.">

*The pair, proposed; a concept image, not the editor.*

**What it costs.**
Pictures are often absent, so the empty box is the common case; there is no wipe and no full-window mode.
**How sure.** Evidence: reasoned. Balance: trade-off.

<sub>Sources: research document, [The hand-back card shows the turn's before and after](2026-12-01-viewport-first-editor-shell.md#i13-the-hand-back-card-shows-the-turns-before-and-after); code `turn_ledger.rs`, `present.rs`; Zhou 2024 (10.1145/3613904.3642812).</sub>

## The smallest type is stated in arc minutes

**What you would see.**
Settings gains one line: the angle of the smallest words at a viewing distance you state, in amber under 25 arc minutes.
Nothing on screen changes size.

<img src="media/2026-12-01-viewport-first-editor-shell/arc-minutes.svg" alt="An eye looking at a letter on a screen, with the angle the letter fills and the formula for that angle in arc minutes, with one worked example.">

*Type as an angle at the eye; schematic.*

**What it costs.**
Someone must state a viewing distance, which nobody has; and the one study behind 25 arc minutes had four observers on a CRT.
**How sure.** Evidence: measured in studies, thin. Balance: uncertain trade-off.

<sub>Sources: research document, [The smallest type is stated in arc minutes](2026-12-01-viewport-first-editor-shell.md#i14-the-smallest-type-is-stated-in-arc-minutes); code `style/editor.yaml:96`, `surface.rs`; Ayama 2007 (10.1007/s10043-007-0048-7).</sub>

## The bars and the divider follow your style file live

**What you would see.**
You change the bar height in your style file and the bars grow in the next frame.
Today the colours change at once and the bars wait for a workspace switch.
Only the bars and the divider do this.

<img src="media/2026-12-01-viewport-first-editor-shell/live-bars.svg" alt="Two bars drawn at twice their size: today, after the bar height is edited to 40, the bar stays 26 until a workspace switch; proposed, it becomes 40 in the next frame.">

*Editing the bar height, today and proposed; schematic.*

**What it costs.**
One existing test keeps checking that a dock's height asks for a rebuild; only the bars and the divider are exempt.
**How sure.** Evidence: reasoned. Balance: uncertain trade-off.

<sub>Sources: research document, [The bars and the divider follow the sheet live](2026-12-01-viewport-first-editor-shell.md#i15-the-bars-and-the-divider-follow-the-sheet-live); code `style/editor.yaml:110`, `docs/loop/iterations/2026-11-27-review.md:106`.</sub>

## How it fits

Goal 2, one vocabulary for the person and the agent, is served by the lighter scope, the shell's state and your attention: an agent can run or read each.
Goal 5, every visible change ships a picture, is served by the caption on every still.
Goal 6, the record is in the repository, is served by the kept turns and the named refusal of a skin.
Every change lands in the authoring layer, with at most one flag in the interface crate, so goals 1 and 3 are not strained.

```mermaid
flowchart TD
    subgraph E["In the editor, where you work"]
        E1["Marks, rings and the workspace name over the room"]
        E2["The lighter scope, the one-frame return and the kept camera"]
        E3["Kept turns, before and after, and the refused-undo message"]
        E4["The type angle, the live bars and the Inspect report"]
    end
    subgraph T["In the editor's tool server, where the Night Shift works"]
        T1["Your attention, readable before the view moves"]
        T2["The shell's state, and a caption on every picture"]
    end
    subgraph G["In the interface crate"]
        G1["A skin from three seeds, refused by name"]
        G2["A return without the glide, if a flag is needed"]
    end
```

*Where each change lands; schematic.*

## Alternatives and what would decide them

- **A mark on the piece, or the count and walk you have.** Twelve changes read by three people, timed, decide it.
- **A ring and a chip, or a chip alone.** How often a held note declares a piece in view decides it.
- **Skip the glide, or shorten it.** The first frame after a press, against 41 ms, decides it.
- **A name in Look, or a peek at the strip.** A peek is a hover shell, which Figma dropped as unstable.
- **Defer framing, or only publish attention.** How often framing lands within two seconds of your gesture decides it.
- **A lighter scope, or Look with a residue.** Whether people press the bands key more than Look decides it.
- **Camera per workspace, or per map.** How often you return to a workspace within a minute decides it.
- **Look on a kept turn, or a per-turn undo.** The undo waits for the finer guard.
- **Caption the picture, or a sidecar file.** Only a tool reads a sidecar; a person sees the caption.
- **Inspect only, or live plates.** If no chip fails over a real map, Inspect is the whole idea.
- **Seed, or editing the sheet by hand.** Whether anyone writes a fourth skin decides it.
- **A toast action, or a card.** The toast already stands in Look.
- **A pair, or three alternatives.** A hand-back is for keeping or undoing, so a pair is enough.
- **State the angle, or raise the type.** A reading test at 11 px and at 13 px decides it.
- **Live bars, or a faster respawn.** If a respawn can take one frame, the idea is moot.

## Open questions and what is not yet true

Every change above is a proposal: none of them is in the editor.
No study tests an agent's presence in a 3D scene.
The refused-undo button and the kept turns' undo wait for the finer undo guard.
Open for you: which key the lighter scope takes.
Open for you: whether Cmd+B should land in one frame too, which would change the test that pins its slide.
Open for you: whether the type line's viewing distance is yours to state.

## Sources

| Finding | Number | Source | Label |
|---|---|---|---|
| Showing the other person's viewport sped the work up: "the radar condition was faster by about 25%" | about 25% | Gutwin and Greenberg 1999, doi:10.1145/329693.329696 | measured |
| Authorship was the worst-rated awareness dimension: "The worst-rated subdimension was Authorship" | 2.95 of 5 | Molina 2024, doi:10.1016/j.jss.2024.112276 | measured |
| Cues drawn at the object improved the shared model and cluttered it: "Most participants raised concerns about overwhelming visual feedback" | not stated | Park 2026, doi:10.1145/3772318.3790793 | measured |
| Work the agent started was accepted far less often: "agent-initiated comments were accepted far less often than user-initiated ones" | not stated | Lehmann 2026, doi:10.1145/3772318.3790648 | measured |
| A cue that ends on the object lifted co-presence: "The gaze ray indicated a precise location of where the user was looking" | not stated | Piumsomboon 2019, doi:10.3389/frobt.2019.00005 | measured |
| An animation after a committed stroke made people slower: "subjects were faster with the Direct Control than with the Planned Control" | 19 s and 18% of the time | Declé 2009, doi:10.1145/1613858.1613899 | measured |
| Recovering from a mistake was one of the larger gains of direct manipulation: "Recovering from a mistake was easy" | third-largest gain | Masson 2024, doi:10.1145/3613904.3642462 | measured |
| A preview in the person's own pane: "The preview window displays the latest output of OptiMuse, offering users a dynamic visual representation of the design" | not stated | Zhou 2024, doi:10.1145/3613904.3642812 | measured, with a limit: the abstract's completion claim has no figure in the results |
| No polarity is best for everyone: "each polarity benefiting comparable proportions of participants" | not stated | While 2024, doi:10.1109/vis55277.2024.00050 | measured |
| Legibility over a textured background can be predicted from the background: "it is possible to predict legibility, just analyzing the background" | not stated | Manghisi 2017, doi:10.1162/pres_a_00285 | measured |
| Character size and contrast act together: "contrast and the size of characters contribute to legibility in a complementary fashion" | 25 arc minutes a target, 23 slightly deficient | Ayama 2007, doi:10.1007/s10043-007-0048-7 | measured, thin: four observers |
| Every shell that gives the canvas the screen does so at more than one scope: "keeping only the editor's menu bar and status bar visible" | not stated | Blender manual, Areas, https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/interface/window_system/areas.rst | reported |
| One key, two states: "Press Shift + Tab to hide all panels except the Tools panel and Options bar" | not stated | Adobe, Hide or show panels, https://helpx.adobe.com/photoshop/desktop/get-started/learn-the-basics/hide-show-panels.html | reported |
| A hover-called shell was dropped as unstable: "These iterations made the work environment too unstable, but inched us closer to our ultimate solution" | not stated | Figma, Behind our redesign UI3, https://www.figma.com/blog/behind-our-redesign-ui3/ | reported |
| A theme from three variables: "instead of having to define 98 specific variables for each theme, we defined three" | 3 against 98 | Linear, How we redesigned the Linear UI, https://linear.app/now/how-we-redesigned-the-linear-ui | reported |

Code at the stills' commit `5a5279b3963d0289ff06cfad8ae86864f8fb4e67`: `follow.rs:56-66`, `follow.rs:78`, `shell_view.rs:8-11`, `shell_view.rs:454-508`, `chords.rs:164`, `chords.rs:299-317`, `workspace.rs:52`, `oplog_index.rs:102`, `oplog_index.rs:160-200`, `style/editor.yaml:76`, `style/editor.yaml:96`, `style/editor.yaml:110`, `blueprint_model/src/notes.rs:330-375`, `bevy_gooey/src/seed.rs:44,134`.
The seven stills were captured by `blueprint_capture_still` from that commit on host big, Xvfb 1280 x 720, on a scratch copy of the editor's assets, map bedroom. Each still's tool sequence, time, sha256 and measured state are in `media/2026-12-01-viewport-first-editor-shell/sources/stills-manifest.json`, and the four used above carry them in `media/2026-12-01-viewport-first-editor-shell/figures.json`. The four concept images were drawn by `google/gemini-3-pro-image` from those stills, about $0.14 a call; a concept for the lighter scope drew a colour chart in place of the bars twice and is replaced by a schematic, so the ledger in `sources/ledger.jsonl` holds $0.98 of the $1.00.

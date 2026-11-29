# Pointing at a thing and leaving the Night Shift a note on it — a guide

Explains [Point at anything, leave a note: an agentic-first Dark Factory editor](2026-11-28-point-and-note-agentic-editor-ui.md).
Status: decided; bevy_dark_factory issues [#703]–[#716].

## What you are deciding

The question: should a note for the Night Shift sit at the thing it points at, and should it limit what the Night Shift may touch?

The options were:

- Leave notes as they are: outlines on the map, words in a side panel, and a limit the Night Shift may skip.
- Improve the side panel and change nothing else.
- Move notes to the object, with a pointer that says what to change and what to copy, a limit that always applies, a short briefing, and a history for each object.

The third was adopted as fourteen issues while you were away, on the draft selection.
The reason is that pointing names the thing, so your words need only say what to do, and a limit drawn from what you pointed at stops words reaching past it.
How sure: the studies are small, and none tested a card at the object in a 3D editor.
A timed task showing that a better side panel is as quick, with the panel folded away, would change the recommendation.
Still open for you: confirm the adoption, and four questions at the end.

## The problem, in one scene

You are furnishing the bedroom map in the Dark Factory.
You click the teal armchair and write "turn the armchair to face the sofa, like the one by the lamp".
You press Send.
You also start a second note, "a rug under the bed", and leave it as a draft.
The Night Shift is the agent that works your notes.
It takes the first note, turns the armchair, and asks you: "Square to the sofa, or angled like the chair by the desk?"
Where do you see that question?
How do you stop the work, or take it back?
What may the Night Shift touch, and what was it told about the armchair?

## Today's editor

Today the question does not appear at the armchair.
Both notes are bare outlines on the map; their words and the question sit in the Inspector, on the far side of the screen.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/today-notes.png" alt="The bedroom with a white outline round the bed and an accent outline round the armchair, while the draft's text and the Night Shift's question with Yes and No sit in the Inspector on the left.">

*Today's notes: outlines on the map, words in the dock; still, map bedroom.*

Zen mode folds that panel away, so when you clear the screen to look at the room, the question goes with it.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/today-zen.png" alt="The same bedroom in Zen mode: the two outlines remain, but neither note's text nor the Night Shift's question is anywhere on screen.">

*Zen mode hides every word of both notes, including the question; still, map bedroom.*

Three more things go wrong out of sight.
Undoing the Night Shift's work on the armchair note takes one Cmd+Z per change, and refuses anything but placements.
The limit meant to keep the Night Shift on the armchair runs only when the agent asks for it.
And the log does not record that your note asked for the turn.

<sub>Sources: research document, "The Dark Factory today"; the two stills were seen running; the three failures are read in the code at the stills' commit: `shell_view.rs:96`, `ops_notes.rs:954`, `ops_brp.rs:2511-2530`, `ops.rs:117-169`.</sub>

## Words you need

- **Note**: your words plus the things it points at, each an anchor. On screen it is an outline on the map and a row in the Inspector.
- **The Night Shift**: the agent that works your notes, asking for the same operations your keys ask for.
- **Held note**: a note the Night Shift has claimed, until it hands it back or the claim runs out.
- **Fence**: a check that refuses a Night Shift write outside the reach of the note it holds, found by trying the write on a scratch copy.
- **Operation log**: the map's record of every change, whoever made it.

## First, two repairs

Two changes come first, because the ideas lean on them; [undo grouping for agent edits](2026-11-28-undo-grouping-for-agent-edits.md) already recommended both.

**What you would see.**
The log line for the armchair's turn would name your note, and taking the work back would be one Cmd+Z step.

**What it costs.**
The editor sets the note's name on each line itself, never from anything the agent passes.
The undo that handles placements only goes; the hand-back card's Undo all takes its place, as one step.

**How sure.**
Evidence: read in the code, with a reasoned design.
Balance: not judged in this document, which takes the earlier recommendation.

<sub>Sources: research document, "Ideas", the two changes before them; issues [#703] (stamp the held note) and [#704] (undo a note in one step); code `ops_notes.rs:954`, `present.rs:929-990`, `ops.rs:117-169`; DirectGPT, 10.1145/3613904.3642462.</sub>

## The note lives at the object

**What you would see.**
Each note becomes a small pill at the thing it points at, with a symbol for its state.
Click the armchair's pill and a card opens beside the armchair.
It holds your note, the Night Shift's question with Yes and No, its assumptions, before and after pictures, Keep, Undo this note, and Stop while the note is held.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/concept-pill-card.png" alt="A concept of the bedroom with a pill above the armchair showing that it is asking, and a card holding the note, the question and Yes, No and Stop buttons, while a smaller pill for the draft sits above the bed.">

*The pill and the card at the armchair; concept, google/gemini-3-pro-image, not the editor.*

The card stays in Zen mode, and the Inspector's Notes rows stay as an index that opens the same card.
Stop is new.
Once you press it, the Night Shift's next write under that note is refused with one sentence.
The note becomes done, "stopped by the person", and Keep and Undo apply to the changes made so far.

```mermaid
stateDiagram-v2
    [*] --> Draft: you write it
    Draft --> Open: you press Send
    Open --> Held: the Night Shift takes it
    Held --> Open: handed back, or the claim runs out
    Held --> Done: the Night Shift reports
    Held --> Done: you press Stop (proposed)
    Done --> Kept: you press Keep
    Done --> Open: you undo the work
    Kept --> Open: you reopen it
```

*A note's life, with the one proposed change, Stop; schematic.*

**What it costs.**
The card's buttons call the operations the Night Shift already answers to, so every action has one path.
The only new thing stored is the Stop ending.
Release stays as the Night Shift's own hand-back, and Pause agent writes stays as the project-wide switch.
A card over the map needs an exception to the editor's rule that panels never overlap.

**How sure.**
Evidence: reasoned; the problem is seen running, but no study tested a card at the object in a 3D editor.
Balance: trade-off: the research ranks it first, and among the dearer to build.

<sub>Sources: research document, "I1. The note lives at the object"; issues [#707] (Stop per note) and [#708] (pill and card); code `editor.rs:4049-4052`, `shell_view.rs:96`, `ops_notes.rs:1271`; JELLY, 10.1145/3706598.3713285; DirectGPT, 10.1145/3613904.3642462; Horvitz, 10.1145/302979.303030.</sub>

## One pointer, with a role

**What you would see.**
Your armchair note names two things: the armchair, which should change, and "the one by the lamp", which is the model to copy.
Today only the armchair can be pointed at, and the Night Shift guesses the other from your words.
With this change, a click with a modifier held opens the note box on a thing as a **Change** anchor.
A Shift-click adds another thing, and clicking an anchor's chip flips it between Change and **Like**.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/concept-anchors.png" alt="A concept of the bedroom with the zigzag pouffe tagged CHANGE, the sofa outlined in cyan and tagged LIKE, and a note box reading the same colour as this with the chips Change: pouffe and Like: sofa.">

*One note, two anchors with different roles (the pouffe to change, the sofa to copy); concept, google/gemini-3-pro-image, not the editor.*

A drag makes a region anchor, so a patch of ground can carry a note, and a Cmd+\ snip becomes that drag with a picture attached.
The armed Note tool, its button and its key go: one gesture for pointing, not three.

**What it costs.**
The Night Shift's briefing says which anchor is which, and the fence refuses a write to a Like anchor.
A note's target becomes a thing plus a role, so the notes file gets a new version and older notes must migrate.
Carves in a volume cannot carry a note yet, because they have no stable names.

**How sure.**
Evidence: measured in studies, for the problem; the role chip itself is reasoned.
Balance: trade-off: it removes three gestures and needs a file migration.

<sub>Sources: research document, "I2. One pointer for notes"; issues [#705] (anchors with a role), [#709] (point from the select tool) and [#710] (a snip becomes a region); code `notes.rs`, `snip.rs`, `volume.rs`; DirectGPT, 10.1145/3613904.3642462; Code Shaping, 10.1145/3706598.3713822.</sub>

## The fence is the note

**What you would see.**
The research's own test is the clearest case: five books on a shelf, and a note on book 3 that says "change book to purple".
Today the fence is opt-in, so nothing stops the word "book" reaching all five.
With this change the write to book 4 is refused, and the card offers to widen the note.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/fence.svg" alt="One note on book 3 saying change book to purple: today an unfenced write changes every book; with the fence as the note, the write to book 4 is refused until the person widens the note.">

*Today's opt-in fence beside the note as the fence; schematic.*

In the bedroom, the fence for your armchair note is the armchair.
If the Night Shift decided the sofa should turn too, that write would be refused, and only your Allow could add the sofa.

**What it costs.**
Every write while the Night Shift holds a note is fenced, whether or not the agent asks.
When it takes a note it may declare what it means to touch; the card shows that first and compares it with what was measured.
A refused write names the extra things, and only your button can widen the note.
Nothing new is stored in the map.
The fence still tries each write on a scratch copy, but now measures terrain cells, volume carves and written files too.

**How sure.**
Evidence: measured in studies, small ones: one incident in a VR editor and six people for the preview effect.
Balance: trade-off: it needs scratch copies of terrain and volume files.

<sub>Sources: research document, "I3. The fence is mandatory"; issues [#706] (fence by the held note), [#711] (measure terrain, carves and files), [#713] (the person widens) and [#714] (declared against touched); code `ops_brp.rs:64-68`, `ops_notes.rs:1152`, `ops_notes.rs:1175`, `notes.rs:254`; Chen et al. 2025, 10.1109/VR59515.2025.00045; Code Shaping, 10.1145/3706598.3713822.</sub>

## A short briefing when the note is taken

**What you would see.**
Nothing on screen; you see fewer wrong guesses.
Today the Night Shift reads every piece within reach, the whole palette and every earlier note, with no size limit, and is not told what the armchair is, who last moved it, or what it looks like.
With this change the editor builds a short briefing at the moment the Night Shift takes the note.

```mermaid
sequenceDiagram
    actor P as You
    participant E as The editor
    participant N as The Night Shift
    P->>E: you send the armchair note
    N->>E: takes the note
    E->>E: builds the briefing
    N->>E: asks for the note
    E-->>N: the briefing, kept short
    N->>E: turns the armchair
```

*The briefing is built when the note is taken and read before the first write; schematic.*

The briefing holds the armchair in full: its piece, position, look and who last moved it.
It lists what is near, with a cap, counts everything else, and adds one sentence restating the note and the before picture the editor already takes for each agent turn.
The armchair's entry and the sentence are never cut.

**What it costs.**
The briefing replaces the old whole-bundle reply.
Nothing is stored, because it is built at claim and never saved at Send.
"Who last moved it" needs the first repair's stamp.

**How sure.**
Evidence: measured in studies, on automated benchmarks.
Balance: net gain.

<sub>Sources: research document, "I4. The editor hands the Night Shift a bounded brief at claim"; issue [#715]; code `ops_notes.rs:1083`, `turn_ledger.rs`; LLMR, 10.1145/3613904.3642579; BlenderAlchemy, 10.48550/arXiv.2404.17672.</sub>

## A history for each object

**What you would see.**
Today the Agent workspace lists recent changes for the whole map, one row per change.
The armchair's turn does not say it came from your note.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/today-history.png" alt="The Agent workspace's recent-changes list for the bedroom, with the armchair's turn as one row that names no note, and an undo button on every row.">

*Today's history: one list per map, one row per change; still, map bedroom.*

With this change, selecting the armchair shows a strip of at most seven rows: who did it, what it did, which note caused it, and Undo for that row.
The Agent workspace's list becomes the same question asked about no object, so there is one list, and the Night Shift can ask the log the same question.

```mermaid
flowchart LR
    L["Every change in the log, stamped with its note"] --> X["An index of what each change touched, kept in memory"]
    X --> Q{"What happened to the armchair?"}
    Q --> S["The armchair's strip, at most seven rows"]
    Q --> R["The Night Shift's answer from the log"]
```

*Both doors read one index, so the strip and the Night Shift's answer give the same rows; schematic.*

**What it costs.**
Nothing new on disk.
The editor keeps the index in memory, because reading a 50,000-line log takes a 431 ms frame, and it needs the first repair's stamp.

**How sure.**
Evidence: measured for the need, reasoned for the design.
Balance: net gain.

<sub>Sources: research document, "I5. Each object's own history"; issues [#712] (the log by object) and [#716] (the history strip); code `oplog_view.rs` header comment, `ops.rs:117-169`; Cheng et al. 2023, 10.1145/3610220.</sub>

## How it fits

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/bigger-picture.svg" alt="The fourteen issues sit in three places: the person's door in the editor, the one set of operations both doors call, and the Night Shift's door; the note's anchors change in the world model beneath.">

*Where the fourteen issues land: two doors, one set of operations, one model change; schematic.*

| Idea | Serves (`VISION.md` goal) | Strains | Lands in (`docs/ARCHITECTURE.md` layer) | Issues |
|---|---|---|---|---|
| Two repairs | 6, the record is in the repository | none | authoring: the editor's dispatch and log | [#703], [#704] |
| Note at the object | 2, one vocabulary; 5, every visible change ships a picture | the editor rule that panels never overlap | authoring: the editor | [#707], [#708] |
| Typed anchors | 3, engine-free: the anchor lives in the world model | the notes file changes version | the blueprint: the world model | [#705], [#709], [#710] |
| The fence is the note | 2, one fence for every write | 2 as well: only the person's door may widen a note | authoring: the editor and its agent door | [#706], [#711], [#713], [#714] |
| Short briefing | 7, nobody trusts an agent's memory | none | authoring: the editor and its agent door | [#715] |
| History per object | 6 and 7, read from the record | none | authoring: the editor and its agent door | [#712], [#716] |

Stamping the held note (#703) and typed anchors (#705) depend on nothing and can start the same day.

```mermaid
flowchart TD
    i703["#703 stamp the held note"] --> i704["#704 undo a note in one step"]
    i703 --> i706["#706 fence by the held note"]
    i703 --> i715["#715 short briefing"]
    i703 --> i707["#707 Stop at the card"]
    i704 --> i707
    i704 --> i708["#708 pill and card"]
    i707 --> i708
    i705["#705 typed anchors"] --> i709["#709 point from select"]
    i705 --> i710["#710 a snip is a region"]
    i709 --> i710
    i706 --> i711["#711 measure terrain, carves, files"]
    i703 --> i712["#712 history by object"]
    i711 --> i712
    i706 --> i713["#713 ask to widen"]
    i708 --> i713
    i705 --> i713
    i711 --> i714["#714 declared write set"]
    i708 --> i714
    i712 --> i716["#716 history strip at the object"]
    i704 --> i716
```

*The fourteen issues in dependency order, from their bodies; schematic.*

## Alternatives and what would decide them

- **A better side panel, not a card at the object.** It costs less; a timed task with the Inspector folded and unfolded would decide it.
- **A role on each anchor, or a role read from your words.** Reading fails on two things, but the chip adds a gesture; counting how often real notes name two things would decide it.
- **A fence measured by trying the write, or declared per operation.** Trying needs scratch copies of large files; declaring needs 144 operations annotated; timing a scratch copy of the largest terrain file would decide it.
- **The briefing built at claim, or saved at Send.** Saved is auditable but stale by claim; how long notes wait between Send and claim says how stale.
- **A model judging the declared statements.** It is over-confident as shipped; refitting it on this project's labels would decide it.
- **Leaving notes as they are.** It costs nothing now, but the question stays hidden in Zen mode and the fence stays optional; it wins only if the timed task shows no gain.

Three more ideas were ranked and not recommended: operations listed by target kind, a warning at the card when work reached outside the scope, and candidates at the object ([the ranked ideas](2026-11-28-point-and-note-agentic-editor-ui.md#i6-operations-by-target-kind-for-the-night-shift)).

## Open questions and what is not yet true

- None of the five ideas, nor the two repairs, is in the editor yet; every "would" above is a proposal.
- The two CONCEPT images are made by an image model from a real still; the editor does not look like that.
- Today one undo per note is not true, the fence runs only when the agent asks, and a log line names no note.
- No source measured a card at the object in a 3D editor, an authoring tool with its chrome removed, or notes on anything but meshes.
- Your adoption is unconfirmed, as is leaving out the three ideas not recommended: you were away.
- Four questions are open for you:
  - may widening a note be the one operation only the person's door calls;
  - how should existing notes files migrate to anchors;
  - does the snip-listing tool go with the change that makes a snip a region;
  - should the editor's borrowing from the Mixar reference editor move to the newer version this research read?

<sub>Sources: research document, "The Dark Factory today", "Method and limits" and "Decision"; code `ops_brp.rs:64-68`, `ops_notes.rs:954`, `ops_notes.rs:1152`, `ops_notes.rs:1175`, `ops_notes.rs:1271`, `ops.rs:117-169`; the borrowing pin is `39b9d27` and the version read is `c9a40a0`.</sub>

## Sources

Labels are the research document's: *measured* is a number from a study, *reasoned* is argued or demonstrated without one.

| Finding | Number | Source | Label |
|---|---|---|---|
| Pointing supplies the noun: "the prompt needs only to describe the verb whereas the physical action unambiguously specifies the noun" (l.141) | tasks took 56 s against 1 min 57 s; 1.90 prompts against 3.67 (n = 12) | DirectGPT, [10.1145/3613904.3642462](https://doi.org/10.1145/3613904.3642462) | measured |
| Words widen the scope past the pointer: "I selected a particular book and asked it to change book to purple, but the system changed all the books" (l.178) | one incident | Chen et al. 2025, [10.1109/VR59515.2025.00045](https://doi.org/10.1109/VR59515.2025.00045) | measured |
| One mark can mean two things: "arrows were used inconsistently, sometimes indicating context [P1] and other times denoting targets of changes [P4]" (l.194) | 23.2% of sketches needed another try (l.220; n = 18) | Code Shaping, [10.1145/3706598.3713822](https://doi.org/10.1145/3706598.3713822) | measured |
| Showing what will be touched before acting helps (l.370) | Commit pressed 32.4% more often (n = 6) | Code Shaping, as above | measured |
| Detail opens where you point: "We choose the popup as a default form of revealing the details for in-situ inspection" (l.229) | n = 8 | JELLY, [10.1145/3706598.3713285](https://doi.org/10.1145/3706598.3713285) | reasoned |
| Checking a chat agent's work is hard: "verifying that it actually only did the thing that you wanted it to do, it's a bunch of text... basically impossible" (l.298) | interviews | DirectGPT, as above | measured |
| One undo per pointed act: "this whole interaction is considered as one revertible operation" (l.175) | none | DirectGPT, as above | reasoned |
| Send a filtered slice, not the scene: "The output is a filtered, relevant summary of the scene, which is then used for conditioning subsequent modules like the Builder" (l.343) | CLIP 25.7 without the rendered state, 28.2 with it | LLMR, [10.1145/3613904.3642579](https://doi.org/10.1145/3613904.3642579); BlenderAlchemy, [10.48550/arXiv.2404.17672](https://doi.org/10.48550/arXiv.2404.17672) | measured on an automated benchmark |
| People want history per part: "Current tools only support branching of an entire project file, but CAD users expressed the need to branch just a subset of the project" (l.349) | 719 forum posts | Cheng et al. 2023, [10.1145/3610220](https://doi.org/10.1145/3610220) | measured |
| Do less when unsure: an agent should act only when acting is worth more than not acting (l.108) | none | Horvitz, [10.1145/302979.303030](https://doi.org/10.1145/302979.303030) | reasoned |

The stills are bevy_dark_factory `63ab4f72`, captured on big under Xvfb 1280×720, map bedroom, on 2026-11-29.
The research read Mixar at `c9a40a0`.

Code locations at that commit:

- `crates/bevy_dark_factory/src/shell_view.rs:96`: Zen mode folds the dock that holds the Notes section.
- `crates/bevy_dark_factory/src/editor.rs:4049-4052`: the Notes list sits in the Inspector.
- `crates/bevy_dark_factory/src/ops_notes.rs:954`: the undo that handles placements and stamps only.
- `crates/bevy_dark_factory/src/ops_notes.rs:1083`: what the Night Shift receives about a note.
- `crates/bevy_dark_factory/src/ops_notes.rs:1152`, `:1175`, `:1271`: the 16 fenced operations, what the fence measures, and when it does nothing.
- `crates/bevy_dark_factory/src/ops_brp.rs:64-68`, `:2511-2530`: the fence runs only when the agent asks.
- `crates/bevy_dark_factory/src/ops.rs:117-169`: a log line names no target, note, turn or agent.
- `crates/bevy_dark_factory/src/present.rs:929-990`: the hand-back card's Undo all.
- `crates/bevy_dark_factory/src/oplog_view.rs`, header comment: 24.8 MB and a 431 ms frame for 50,000 lines.
- `crates/blueprint_model/src/notes.rs:254`: the reach a note already has; `volume.rs`: carves have no ids.

[#703]: https://github.com/dark-incorporated/bevy_dark_factory/issues/703
[#704]: https://github.com/dark-incorporated/bevy_dark_factory/issues/704
[#705]: https://github.com/dark-incorporated/bevy_dark_factory/issues/705
[#706]: https://github.com/dark-incorporated/bevy_dark_factory/issues/706
[#707]: https://github.com/dark-incorporated/bevy_dark_factory/issues/707
[#708]: https://github.com/dark-incorporated/bevy_dark_factory/issues/708
[#709]: https://github.com/dark-incorporated/bevy_dark_factory/issues/709
[#710]: https://github.com/dark-incorporated/bevy_dark_factory/issues/710
[#711]: https://github.com/dark-incorporated/bevy_dark_factory/issues/711
[#712]: https://github.com/dark-incorporated/bevy_dark_factory/issues/712
[#713]: https://github.com/dark-incorporated/bevy_dark_factory/issues/713
[#714]: https://github.com/dark-incorporated/bevy_dark_factory/issues/714
[#715]: https://github.com/dark-incorporated/bevy_dark_factory/issues/715
[#716]: https://github.com/dark-incorporated/bevy_dark_factory/issues/716

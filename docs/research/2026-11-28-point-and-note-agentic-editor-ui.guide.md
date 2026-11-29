# Pointing at a thing and leaving the Night Shift a note on it — a guide

Explains [Point at anything, leave a note: an agentic-first Dark Factory editor](2026-11-28-point-and-note-agentic-editor-ui.md); stills from bevy_dark_factory `63ab4f72`.
**Status:** findings and proposals, not a decision; adopted through `/dark-inc-feature-backlog` as bevy_dark_factory issues [#703]–[#716].

## The problem, in one scene

You are furnishing the `bedroom` map in the Dark Factory.
You click the teal armchair, write "turn the armchair to face the sofa, like the one by the lamp", and press Send: that is note **n1**.
You also start a second note, **n2**, "a rug under the bed", and leave it as a draft.
The Night Shift, the agent that works the notes, claims n1, turns the armchair, and then asks you a question: "Square to the sofa, or angled like the chair by the desk?"
Everything in this guide is about what happens next: where you see that question, how you stop the work or take it back, what the Night Shift is allowed to touch, and what it is told about the armchair.

## Today's editor

Today the question does not appear at the armchair.
On the map, both notes are bare outlines; their words, the question and its Yes and No sit in the NOTES section of the Inspector, on the far side of the screen.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/today-notes.png" alt="The bedroom with a white outline round the bed and an accent outline round the armchair, while the draft's text and the Night Shift's question with Yes and No sit in the Inspector on the left.">

*Today's notes: outlines on the map, words in the dock; still, 63ab4f72, map bedroom.*

Zen mode folds that dock (`shell_view.rs:96`), so the moment you clear the screen to look at the room, the question disappears with it.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/today-zen.png" alt="The same bedroom in Zen mode: the two outlines remain, but neither note's text nor the Night Shift's question is anywhere on screen.">

*Zen mode hides every word of both notes, including the question; still, 63ab4f72, map bedroom.*

Three more things go wrong out of sight.
Undoing the Night Shift's work on n1 takes one Cmd+Z per operation, and `note_undo_work` refuses anything that is not a placement or stamp change (`ops_notes.rs:954`).
The fence that should keep the Night Shift on the armchair runs only when the agent chooses to pass its name (`ops_brp.rs:2511-2530`).
And the operation log records that the armchair was turned, but not that n1 asked for it (`ops.rs:117-169`).

## The names you need

- **Note**: your words plus what they point at, with a state: Draft, Open, Claimed, Resolved or Kept (`crates/blueprint_model/src/notes.rs`).
- **Target**, and the proposed **anchor**: what a note points at; today a placed piece or a cell (`notes.rs`, `Target`).
- **The Night Shift**: the agent, working through the `dark_factory_mcp` tools; it calls the same operations your keys call.
- **Held note**: a note the Night Shift has claimed on a lease (`notes.rs:633`, `claim`); Release or the lease running out returns it to Open.
- **Operation** and **oplog**: every change is a typed operation, and each one appends an `Entry` to the map's append-only operation log (`ops.rs:117`).
- **Fence**: the editor's check that refuses an agent write outside the held note's reach, measured by trying the write on a scratch copy (`ops_notes.rs:1271`, `fence_refusal`).
- **Brief**: what `blueprint_state note=<id>` returns to the Night Shift about a note (`ops_notes.rs:1083`).

The life of a note today, with the one state change the research adds:

```mermaid
stateDiagram-v2
    [*] --> Draft: you write it
    Draft --> Open: Send
    Open --> Claimed: note_claim
    Claimed --> Open: Release, or the lease runs out
    Claimed --> Resolved: note_resolve
    Claimed --> Resolved: Stop, proposed in #707
    Resolved --> Kept: Keep
    Resolved --> Open: undo the work
    Kept --> Open: reopen
    note right of Claimed: note_ask records a question here, and asking is not a state
```

*A note's states in `notes.rs` at 63ab4f72, plus the proposed Stop; schematic.*

## First, two repairs

Two changes come before any of the ideas, because the ideas lean on them.
Both were already recommended in [undo grouping for agent edits](2026-11-28-undo-grouping-for-agent-edits.md).

- **Stamp the held note** ([#703]): every oplog line the Night Shift writes carries n1's id, set by the editor from the note it holds, never from an argument the agent passes.
- **Undo a note in one step** ([#704]): taking back n1's work is the walk the hand-back card's Undo all already does, grouped into one Cmd+Z step; the placement-only body of `note_undo_work` goes.

The first gives every later idea a way to ask "which note did this?"; the second makes "undo this note" mean one thing.

## I1. The note lives at the object

[Research section](2026-11-28-point-and-note-agentic-editor-ui.md#i1-the-note-lives-at-the-object-a-pill-a-card-and-a-per-note-stop) · [#707] · [#708]

**What you see.**
Each note becomes a small pill at the thing it points at, with a glyph for its state: draft, sent, held, asking, done.
Clicking n1's pill opens a card beside the armchair holding your note, the Night Shift's question with Yes and No, its assumptions, before and after pictures, Keep and Undo this note, and Stop while the note is held.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/concept-pill-card.png" alt="A concept of the bedroom with a pill reading n1 asking above the armchair and a card holding the note, the question and Yes, No and Stop buttons, while a smaller n2 draft pill sits above the bed.">

*The pill and the card at the armchair; concept, google/gemini-3-pro-image, not the editor.*

The card is not modal, can be pinned, is reachable by keyboard, and stays in Zen mode.
The Inspector's NOTES rows stay as the index: clicking a row frames the armchair and opens the same card.

**What the Night Shift calls.**
Nothing new: the card's buttons are doors onto the operations it already answers to, so there is one path per action.
Stop is new: once you press it, the Night Shift's next write under n1 is refused with one sentence, and n1 becomes Resolved, "stopped by the person", with the operations done so far.
Keep and Undo then apply to that partial work.
Release stays as the Night Shift's own hand-back, and Pause agent writes stays as the project-wide switch.

**What is stored.**
One new way for a note to end (the Stop arrow in the diagram above); the card and pill are drawing, not data.

## I2. One pointer for notes: typed anchors

[Research section](2026-11-28-point-and-note-agentic-editor-ui.md#i2-one-pointer-for-notes-typed-anchors-with-a-change-or-like-role) · [#705] · [#709] · [#710]

**What you see.**
n1 already names two things: the armchair, which should change, and "the one by the lamp", which is the model to copy.
Today only the armchair can be pointed at, and the Night Shift has to guess the other from words.
With I2, a click with the select tool and a modifier held opens the note box on that thing as a **Change** anchor, a Shift-click adds another thing, and clicking an anchor's chip flips it between Change and **Like**.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/concept-anchors.png" alt="A concept of the bedroom with the zigzag pouffe tagged CHANGE, the sofa outlined in cyan and tagged LIKE, and a note box reading the same colour as this with the chips Change: pouffe and Like: sofa.">

*One note, two anchors with different roles; concept, google/gemini-3-pro-image, not the editor.*

A drag makes a region anchor, so a patch of ground can carry a note; a `Cmd+\` snip becomes that same drag with a picture attached.
The armed Note tool, its button and its key go, so there is one gesture for pointing, not three.

**What the Night Shift calls.**
The same note operations; the brief (I4) tells it which anchor is which, and the fence (I3) refuses a write to a Like anchor.

**What is stored.**
A note's `Target` becomes `Anchor { subject, role }`, where the subject is a placed piece, a cell, a region or a style area; the notes file gets a new version and older notes migrate.
Volume carves and the editor's own interface are not anchors yet: carves have no stable ids (`volume.rs`).

## I3. The fence is the note

[Research section](2026-11-28-point-and-note-agentic-editor-ui.md#i3-the-fence-is-mandatory-measured-and-widened-only-by-the-person) · [#706] · [#711] · [#713] · [#714]

**What you see.**
The research's own test is the clearest case: five books on a shelf, a note on book 3 saying "change book to purple".
Today the fence is opt-in, so nothing stops the word "book" from reaching all five; with I3 the write to book 4 is refused, and the card offers to widen the note.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/fence.svg" alt="Two shelves of five books: on the left all five turn purple because today's fence is opt-in; on the right only book 3 turns purple, the write to book 4 is crossed out and refused, and a card offers the person a Widen to 1 thing button.">

*Today's opt-in fence beside the note as the fence; schematic.*

In the bedroom, n1's fence is the armchair: if the Night Shift decided the sofa should turn too, that write would be refused, and only your Allow could add the sofa to n1.

**What the Night Shift calls.**
Every write while it holds a note is fenced, whether or not it passes the optional `agent` argument, which is deleted.
At `note_claim` it may declare what it means to touch, and the card draws that before the first write and compares it with what was measured afterwards.
A refused write names the extra things; widening is a `note_widen` operation that only your button calls.

**What is stored.**
Nothing new in the map: the fence measures the effect by trying the write on a scratch copy, as it does today, but extended from placements, stamps and runs to terrain cells, volume carves and the files an operation writes.
The scope is the note's Change anchors plus the reach the claim order already uses; for a note on pieces only, that reach is empty (`notes.rs:254`, `reach_rect`), so the fence is the piece.

## I4. The Night Shift gets a bounded brief at claim

[Research section](2026-11-28-point-and-note-agentic-editor-ui.md#i4-the-editor-hands-the-night-shift-a-bounded-brief-at-claim) · [#715]

**What you see.**
Nothing on screen; you see the result as fewer wrong guesses.
Today `blueprint_state note=n1` returns every piece within reach, the whole palette and every earlier note, with no size bound, and it does not say what the armchair is, who last moved it, or what it looks like (`ops_notes.rs:1083`).

**What the Night Shift calls.**
The same `blueprint_state note=n1`, which now returns a brief built at the moment of claim:

```mermaid
sequenceDiagram
    actor P as You
    participant E as The Dark Factory
    participant N as The Night Shift
    P->>E: Send n1 (armchair)
    N->>E: note_claim n1
    E->>E: build the brief: focus, near, far, sentence, before picture
    N->>E: blueprint_state note=n1
    E-->>N: the brief, bounded
    N->>E: placement_set_yaw on the armchair
```

*The brief is built at claim and read before the first write; schematic.*

`focus` is each anchor in full (the armchair: piece, transform, look, and its last author from the stamps of [#703]); `near` lists what is within reach, capped; `far` is counts per kind; `sentence` restates the anchors and their roles in one line; and the before picture is the one the editor already takes for each agent turn (`turn_ledger.rs`).
`focus` and `sentence` are never cut to fit.

**What is stored.**
Nothing: the brief is built at claim, never saved at Send, so the notes file does not change.

## I5. Each object's own history

[Research section](2026-11-28-point-and-note-agentic-editor-ui.md#i5-each-objects-own-history-for-the-person-and-the-night-shift) · [#712] · [#716]

**What you see.**
Today the Agent workspace lists recent operations for the whole map, one row per operation, and the armchair's turn does not say it came from n1.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/today-history.png" alt="The Agent workspace's recent-changes list for the bedroom, with the armchair's turn as one operation row that names no note, and an undo button on every row.">

*Today's history: one list per map, one row per operation; still, 63ab4f72, map bedroom.*

With I5, selecting the armchair shows a strip of at most seven rows: who did it, what it did, the note that caused it, and Undo for that row.
The Agent workspace's list becomes the same query with no object, so there is one list.

**What the Night Shift calls.**
`blueprint_read_oplog` gains an `object` parameter and returns the lines that touched it, each with its source, note id and the note's text.

```mermaid
flowchart LR
    L[oplog lines, each stamped with its note] --> X[footprint index, kept in memory, rebuilt when the file changes]
    X --> Q{object = the armchair}
    Q --> S[the armchair's strip, at most seven rows]
    Q --> R[blueprint_read_oplog with object = armchair]
```

*Both doors read one index, so the strip and the tool return the same rows; schematic.*

**What is stored.**
Nothing new on disk: the index lives in memory, because one read of a 50,000-line oplog is 24.8 MB and a 431 ms frame (`oplog_view.rs`, header comment).

## Why: the evidence

Labels are the research document's: *measured* is a number from a study, *reasoned* is argued or demonstrated without one.

- **Pointing supplies the noun** (measured, n = 12): DirectGPT says "the prompt needs only to describe the verb whereas the physical action unambiguously specifies the noun" ([10.1145/3613904.3642462](https://doi.org/10.1145/3613904.3642462), l.141).
  Against a chat replica, tasks took 56 s instead of 1 min 57 s, with 1.90 prompts instead of 3.67 (research document, l.86).
  This is I2's gesture.
- **Words widen the scope past the pointer** (measured, one incident): in VR scene editing, "I selected a particular book and asked it to change book to purple, but the system changed all the books" ([10.1109/VR59515.2025.00045](https://doi.org/10.1109/VR59515.2025.00045), l.178).
  This is I3's test.
- **One mark can mean two things** (measured, n = 18): in Code Shaping, "arrows were used inconsistently, sometimes indicating context [P1] and other times denoting targets of changes [P4]", and 23.2% of sketches needed another try ([10.1145/3706598.3713822](https://doi.org/10.1145/3706598.3713822), l.194 and l.220).
  This is why I2's anchors carry a role.
- **Showing what will be touched before acting helps** (measured, n = 6): participants pressed Commit 32.4% more often once the inferred action was always shown (same paper, l.370).
  This is I3's declared write set.
- **Detail opens where you point** (reasoned, n = 8): JELLY says "We choose the popup as a default form of revealing the details for in-situ inspection" ([10.1145/3706598.3713285](https://doi.org/10.1145/3706598.3713285), l.229).
  This is I1's card.
- **Checking a chat agent's work is hard** (measured, interviews): "verifying that it actually only did the thing that you wanted it to do, it's a bunch of text... basically impossible" (DirectGPT, l.298).
  This is I1's before and after at the object.
- **One undo per pointed act** (reasoned): "this whole interaction is considered as one revertible operation" (DirectGPT, l.175).
  This is the repair [#704].
- **Send a filtered slice, not the scene** (measured on an automated benchmark): LLMR says "The output is a filtered, relevant summary of the scene, which is then used for conditioning subsequent modules like the Builder" ([10.1145/3613904.3642579](https://doi.org/10.1145/3613904.3642579), l.343).
  BlenderAlchemy without the rendered state scored CLIP 25.7 against 28.2 with it ([10.48550/arXiv.2404.17672](https://doi.org/10.48550/arXiv.2404.17672); research document, l.132).
  These are I4's bound and its picture.
- **People want history per part** (measured, 719 forum posts): "Current tools only support branching of an entire project file, but CAD users expressed the need to branch just a subset of the project" ([10.1145/3610220](https://doi.org/10.1145/3610220), l.349).
  This is I5.
- **Do less when unsure** (reasoned): Horvitz argues an agent should act only when acting is worth more than not acting ([10.1145/302979.303030](https://doi.org/10.1145/302979.303030), l.108).
  This is I3's refusal and I1's Stop.

No source measured an at-object agent card in a 3D editor, an authoring tool with its chrome removed, or notes on anything but meshes (research document, "Method and limits").

## How it fits

The fourteen issues land in two doors onto one set of operations, with one change in the engine-free world model underneath.

<img src="media/2026-11-28-point-and-note-agentic-editor-ui/bigger-picture.svg" alt="Three columns: the person's door in bevy_dark_factory and the Night Shift's door in dark_factory_mcp both point into the shared operations, and an arrow runs down from the operations into blueprint_model, where a note's target becomes an anchor with a role.">

*Where the fourteen issues land: two doors, one set of operations, one model change; schematic.*

| Idea | Serves (`VISION.md` goal) | Strains | Lands in (`docs/ARCHITECTURE.md` layer) | Issues |
|---|---|---|---|---|
| Repairs | 6, the record is in the repository: the oplog says which note did what | none | authoring: the editor's dispatch and oplog | [#703], [#704] |
| I1 | 2, one vocabulary: the card calls the operations the Night Shift calls; 5, every visible change ships a picture: before and after on the card | `docs/ui/vision.md` P2, "Regions do not overlap", needs a rule for a card over the viewport | authoring: `bevy_dark_factory` | [#707], [#708] |
| I2 | 3, engine-free: `Anchor` lives in `blueprint_model` | the notes file changes version and must migrate | the blueprint: `blueprint_model` | [#705], [#709], [#710] |
| I3 | 2, one vocabulary: one fence for every write | 2 as well: `note_widen` is an operation only the person's door may call | authoring: dispatch and `dark_factory_mcp` | [#706], [#711], [#713], [#714] |
| I4 | 7, nobody trusts an agent's memory: the brief is rebuilt from the map at every claim | none | authoring: `bevy_dark_factory` and `dark_factory_mcp` | [#715] |
| I5 | 6 and 7: the history is read from the record, not remembered | none | authoring: `bevy_dark_factory` and `dark_factory_mcp` | [#712], [#716] |

The order to build them follows from what each needs:

```mermaid
flowchart TD
    i703["#703 stamp the held note"] --> i704["#704 undo a note in one step"]
    i703 --> i706["#706 fence by the held note"]
    i703 --> i715["#715 bounded brief"]
    i703 --> i707["#707 Stop at the card"]
    i704 --> i707
    i704 --> i708["#708 pill and card"]
    i707 --> i708
    i705["#705 typed anchors"] --> i709["#709 point from select"]
    i705 --> i710["#710 a snip is a region"]
    i709 --> i710
    i706 --> i711["#711 measure terrain, carves, files"]
    i703 --> i712["#712 oplog by object"]
    i711 --> i712
    i706 --> i713["#713 ask to widen"]
    i708 --> i713
    i705 --> i713
    i711 --> i714["#714 declared write set"]
    i708 --> i714
    i712 --> i716["#716 the object's history"]
    i704 --> i716
```

*The fourteen issues in dependency order, from their bodies; schematic.*

[#703] and [#705] depend on nothing and can start the same day.

## Alternatives and what would decide them

- **The note at the object, or a better dock panel**: the sources favour the object, but none measured it in a 3D editor, and a timed task of answering, stopping and reviewing with the Inspector folded and unfolded would decide it.
- **A role on each anchor, or the role inferred from words**: words override pointing and inference fails on two things, so counting how often real notes name two things would say whether the chip is worth its place.
- **A fence measured by a trial write, or declared per operation**: a trial write needs scratch copies of terrain and volume files while declaring needs 144 operation schemas annotated, and timing a scratch copy of the largest terrain file decides it.
- **The brief built at claim, or saved at Send**: saved is auditable but stale by claim, and measuring how long notes wait between Send and claim says how stale.
- **The decision model judging the declared statements folded into I3**: it is over-confident as shipped, and refitting it on this project's own labels would decide whether its verdict can lead the card.

Three more ideas were ranked and not recommended: operations listed by target kind for the Night Shift, a warning at the card when work reached outside the scope, and several candidates at the object with "leave as is" as one of them ([research document](2026-11-28-point-and-note-agentic-editor-ui.md#i6-operations-by-target-kind-for-the-night-shift)).

## What is not yet true

- None of I1 to I5, nor either repair, is in bevy_dark_factory at `63ab4f72`; every "becomes" above is a proposal.
- The two images labelled CONCEPT are pictures of a proposal, made by an image model from a real still; the editor does not look like that.
- One undo per note is not true today: `note_undo_work` undoes only placement and stamp rows, one Cmd+Z per operation (`ops_notes.rs:954`).
- Today's fence runs only with the `agent` argument (`ops_brp.rs:64-68`), covers 16 operations (`ops_notes.rs:1152`), measures only placements, stamps and runs (`ops_notes.rs:1175`), and does nothing once the note is released (`ops_notes.rs:1271`).
- An oplog `Entry` names no target, note, turn or agent (`ops.rs:117-169`); the still above shows the armchair's turn with no note.
- The research ran with the owner away: its checkpoints went unanswered and its draft selection stands.
- Open questions for the owner: whether `note_widen` may be the one operation only the person's door calls; how existing `maps/*.notes.yaml` files migrate to anchors; whether `blueprint_list_snips` goes with [#710]; and whether the editor's Mixar borrowing pin moves from `39b9d27` to `c9a40a0`, the commit this research read.

## In three lines

- A note lives at the thing it points at, names what to change and what to copy, and fences the Night Shift to exactly that until you widen it.
- Pointing gives the noun and words give the verb (DirectGPT), and words alone overreach (the purple books).
- Build first: stamp the held note on every oplog line ([#703]) and typed anchors ([#705]).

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

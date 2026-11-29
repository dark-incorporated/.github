# One undo history shared by you and the Night Shift — a guide

Explains [Undo grouping for agent edits: how a person and the Night Shift should share one history](2026-11-28-undo-grouping-for-agent-edits.md); stills from bevy_dark_factory `2ae918ea`.
**Status:** findings and proposals, not a decision; the owner recommended all six ideas, and no bevy_dark_factory issue carries them yet.

## The problem, in one scene

You are furnishing the `bedroom` map in the Dark Factory, and you have asked the Night Shift to turn the sitting area to face the room.
It turns the pouffe to 45 degrees: call that **a1**.
While it works, you turn the teal armchair yourself: **h1**.
It then turns the sofa (**a2**) and the desk chair (**a3**), and hands its turn back to you as one card covering a1, a2 and a3.
You keep it, and later change your mind and press Cmd+Z.
The sofa and the desk chair turn back, the pouffe does not, and the pouffe's turn is left with no row in History from which to take it back.
Everything in this guide is about that Cmd+Z: what one undo should take back, whose edits it may reach, and what you and the Night Shift should see.

## Today's editor

Before the hand-back, History lists the four turns in the order they happened, each marked "you" or "the Night Shift".

<img src="media/2026-11-28-undo-grouping-for-agent-edits/today-before.png" alt="The bedroom with the Inspector's history listing the original map, then the pouffe turned by the Night Shift, the armchair turned by you, the sofa and the desk chair turned by the Night Shift, in that order.">

*Four turns in real-time order before the hand-back; still, 2ae918ea, map bedroom.*

The hand-back card lists one bullet per operation the Night Shift named, and offers Undo all and Keep.

<img src="media/2026-11-28-undo-grouping-for-agent-edits/today-card.png" alt="The hand-back card titled Sitting area turned to face the room, listing the pouffe, sofa and desk chair turns as three bullets above a red Undo 3 operations button and a Keep button.">

*The hand-back card for a1, a2 and a3; still, 2ae918ea, map bedroom.*

At the hand-back the editor folds the turn into one undo entry, and in doing so moves it above your armchair turn, although your turn came between a1 and a2 (`editor.rs:422-445`).

<img src="media/2026-11-28-undo-grouping-for-agent-edits/today-kept.png" alt="After Keep, History shows the original map, then your armchair turn, then one row reading now: 3 changes by the Night Shift, and the Inspector's UNDO line names the desk chair's turn plus two more.">

*After Keep: the turn is one row, now above your armchair turn; still, 2ae918ea, map bedroom.*

Your Cmd+Z then takes that row first.
It undoes a3 and a2, refuses a1 because your h1 changed the map after it, and drops the whole row from the stack.

<img src="media/2026-11-28-undo-grouping-for-agent-edits/today-refused.png" alt="After Cmd+Z a notice reads cannot undo turned pouffe to 45 deg because 0001 changed the map after 0000, History's top row is your armchair turn, the redo row reads 2 changes again, and the pouffe on the map is still turned.">

*Cmd+Z on the kept turn: a1 refused and left with no row; still, 2ae918ea, map bedroom.*

The research read this behaviour from the code without running it (its departures 2 and 3); the capture above ran it at `2ae918ea`, and it happened as read.
The research places the refusal in the status line; at run time it shows as a notice over the map with a Dismiss button.
The pouffe's turn can now be reached only by its operation id.

## The names you need

- **Operation** and **oplog line**: every change, yours or the Night Shift's, is a typed operation that appends an `Entry` to the map's operation log (`ops.rs:117-170`); an undo is itself a new line naming the line it takes back (`ops.rs:8951-8966`).
- **Undo stack**: what Cmd+Z walks, newest entry first; your Cmd+Z reaches both actors' changes ("One undo history", `docs/PROJECT.md:80`), while the Night Shift's undo without an id takes back only its own newest change (`ops.rs:9033-9040`, #530).
- **Turn**: the Night Shift's writes from its first write after its last hand-back to its next hand-back (`turn_ledger.rs:1-18`).
- **Hand-back** and **group**: `blueprint_present` names the turn's operation ids and shows the card; the editor then folds those entries into one `Undo::Group`, shown as "N changes" (`editor.rs:390-448`, `group_turn`; `editor.rs:1257`).
- **Undo all**: the card's red button; it walks the turn newest first and stops at the first refusal (`present.rs:929-961`).
- **The guards**: before an undo, `undo_target` refuses if any newer change is in effect anywhere on the map (`ops.rs:9102-9117`), and, for operations that declare their state, if that state no longer matches what the line left (`ops.rs:9136-9160`).
- **Turn ledger**: the record of every turn with before and after pictures, and your Keep or Undo all as its verdict (`turn_ledger.rs:741-748`).
- **Footprint**: proposed in I5, the part of the map one line touched.

## I1. Stamp the turn, keep real-time order

[Research section](2026-11-28-undo-grouping-for-agent-edits.md#i1-stamp-the-turn-on-every-oplog-line-keep-cmdz-in-real-time-order-delete-the-reorder)

**What you see.**
History stays in the order things happened, before and after the hand-back.
Your armchair turn splits the Night Shift's turn into two runs: a1 below it, a2 and a3 above it.
Cmd+Z takes a3 and a2 together, then your h1, then a1, and refuses nothing.

<img src="media/2026-11-28-undo-grouping-for-agent-edits/stack.svg" alt="Two stacks for a1, h1, a2, a3: today the group of a1 to a3 sits above h1 and one Cmd+Z refuses a1 and orphans it; with I1 the stack holds a3 and a2 on top, then h1, then a1, and three Cmd+Z presses refuse nothing.">

*Today's stack after the hand-back beside I1's; schematic.*

Undo all on the card still takes the whole turn; only Cmd+Z works run by run.

**What the Night Shift calls.**
Nothing new.
`blueprint_present` refuses an operation id that does not carry the turn's stamp, so the card can only name lines from the turn it hands back.

**What is stored.**
Every oplog line gains a `turn` id, minted in one place that both the turn ledger and the undo stack read.
Every undo line records its route: Cmd+Z, Undo all, the Agent workspace's per-row Undo, by id, or the agent.
The drain and reorder in `group_turn` are deleted.

## I2. One atomic undo of a set of ids

[Research section](2026-11-28-undo-grouping-for-agent-edits.md#i2-one-atomic-undo-of-a-set-of-ids-used-by-every-walker)

**What you see.**
Today four walkers take back a group by two rules: Cmd+Z skips a refused member and carries on, while Undo all, the agent's turn undo and a jump in History stop at the first refusal (departure 3).
With I2 all four call one operation, "undo exactly these ids", which either undoes the whole set or changes nothing.

```mermaid
flowchart LR
    Z[Cmd+Z on a turn] --> P
    U[Undo all on the card] --> P
    A[the Night Shift's turn undo] --> P
    J[a jump in History] --> P
    P{{undo exactly these ids}} --> T[a verdict per id: undo, or stays because of a blocker]
    T --> C[commit all of them in one write]
    T --> N[or change nothing]
```

*Four walkers, one planner; schematic.*

Azurite's three outcomes become three inputs to that one operation: the free ids, the free ids with their blockers, or nothing.
When a member is blocked, the button says so before you press it, and a table says which member stays and why.
In the bedroom, on today's map-wide guard, that reads "Undo 2 of 3; 1 stays because you turned the armchair after it".

<img src="media/2026-11-28-undo-grouping-for-agent-edits/concept-undo-plan.png" alt="A concept of the hand-back card with a three-row table marking the desk chair and sofa turns will undo and the pouffe turn stays because your armchair turn came after it, above a red button reading Undo 2 of 3; 1 stays because you turned the armchair after it.">

*I2's verdict table on the card, on today's guard; concept, google/gemini-3-pro-image, not the editor.*

With I5 as well, your armchair turn would not block the pouffe, and the button would offer all three again.

**What the Night Shift calls.**
Its turn undo with `dry_run` returns the same table, so its preview no longer claims the full count when a member would be refused (departure 9, `ops_brp.rs:3037-3045`).

**What is stored.**
Nothing new, but one prerequisite: today each operation's commit saves the file itself (for example `ops.rs:1788`), so judging the second member on the map left by the first needs a commit that does not write.

## I3. Open the turn in History

[Research section](2026-11-28-undo-grouping-for-agent-edits.md#i3-open-the-turn-in-the-history-panel-and-the-hand-back-card)

**What you see.**
Today a kept turn is one row, "3 changes", and you cannot see where your own edits fell inside it.
With I3 the row is titled with the hand-back's summary and opens into the turn's plan steps and their operations, with your armchair turn shown in place as "mine, during turn".

<img src="media/2026-11-28-undo-grouping-for-agent-edits/concept-turn-opened.png" alt="A concept of History with a highlighted row Sitting area turned to face the room by the Night Shift, opened to step 1 of 1 and four turns, the armchair's marked mine, during turn and outlined in cyan.">

*The turn opened in History, stage 1; concept, google/gemini-3-pro-image, not the editor.*

This turn had no plan, so it is one step.
In a second stage, after I2 and I5, each step gets an "Undo step" that calls I2 with that step's ids, and a jump into the turn shows I2's table before it runs.

**What the Night Shift calls.**
Nothing new; the steps come from its last `plan_set`.

**What is stored.**
Nothing: step status is computed from the log and never written back to `plan.yaml`.

## I4. The Night Shift sees what you took back

[Research section](2026-11-28-undo-grouping-for-agent-edits.md#i4-standing-the-agent-sees-which-of-its-changes-a-person-took-back)

**What you see.**
A later card from the Night Shift leaves off what you already undid, and says so.

**What the Night Shift calls.**
Today, after your Cmd+Z, it learns only that the undo stack's next entry changed (departure 7), and a later hand-back would still list a2 and a3, because the card shows each id's logged result (`ops_brp.rs:4290-4294`).
With I4, `blueprint_state` reports each id of the open turn and the last presented turn as in effect or undone, by whom and by which route.

```mermaid
sequenceDiagram
    actor P as You
    participant E as The Dark Factory
    participant N as The Night Shift
    P->>E: Cmd+Z on the turn
    E->>E: a3 and a2 undone
    N->>E: blueprint_state
    E-->>N: today: undo_next changed
    E-->>N: with I4: a2 and a3 undone by you, by Cmd+Z
    N->>E: blueprint_present a1, a2, a3
    E-->>N: with I4: a2 and a3 left off the card, and named
```

*What the Night Shift hears after your Cmd+Z, today and with I4; schematic.*

**What is stored.**
Nothing new: one pure function reads each id's standing from the oplog, using I1's route to say how it was undone, so it survives an editor restart.

## I5. Each line's own footprint

[Research section](2026-11-28-undo-grouping-for-agent-edits.md#i5-footprint-derived-from-the-recorded-line)

**What you see.**
Today any newer change anywhere on the map blocks an undo, and only the newest blocker is named (departure 4).
With I5 a line is blocked only by a newer line that touched the same things, and every blocker is named.

<img src="media/2026-11-28-undo-grouping-for-agent-edits/footprint.svg" alt="Two plans of the bedroom: on the left the whole room is a1's footprint, so your armchair turn blocks undoing the pouffe; on the right a1's footprint is the pouffe and h1's is the armchair, so a1 can be undone, and a turn of the pouffe itself would still block it.">

*Undoing a1 with your h1 in effect, today and with I5; schematic.*

**What the Night Shift calls.**
Nothing new; its refusals name every blocker.

**What is stored.**
Every operation must declare `footprint(line)`, with no default, derived from the line it already records, so old logs need no migration.
An operation that really touches everything declares the whole map, and a line that changes no map data, such as `plan_set`, declares an empty footprint.
The second guard's declared state becomes this same declaration.

## I6. The Night Shift asks before taking your edit

[Research section](2026-11-28-undo-grouping-for-agent-edits.md#i6-undo_ask-the-agent-asks-before-taking-a-persons-edit)

**What you see.**
If the Night Shift wants to undo your armchair turn, a row appears in the Agent block asking you, with I2's table, and nothing changes until you answer.

```mermaid
flowchart TD
    W[The Night Shift wants to undo a line by id] --> Q{did a person make it?}
    Q -->|no| G[I2 undoes it]
    Q -->|yes| K[undo_ask: a row in the Agent block with I2's table]
    K -->|you say yes| G
    K -->|you say no| L[the line stays]
```

*The ask before the Night Shift takes your edit; schematic.*

**What the Night Shift calls.**
`undo_ask`, copied from `note_ask`.
Its `edit.undo` through `blueprint_run_command`, which presses your Cmd+Z today, goes through the same rule, closing a second door past #530's fence (`ops_brp.rs:3636`, read, not run).
How often a Night Shift tries this is to be measured on the bench first.

**What is stored.**
The answer is an oplog line with an empty footprint.

## Why: the evidence

Labels are the research document's: *measured* is a number from a study with people, *harness* a number from agents with no person, *reported* a product or forum claim.

- **Refusing what people consider undoable frustrates them** (measured, DistEdit): "users tend to get frustrated when they are unable to undo something that they consider to be undoable", and its map-wide rule was "too restrictive in practice" ([10.1145/198425.198427](https://doi.org/10.1145/198425.198427), l.1943 and l.1939).
  This is I5.
- **Offering the choice halves the time** (measured, n = 12): Azurite's three outcomes on a conflict took 386.3 s against 768.8 s (research document, l.264); its authors wrote "Unfortunately, since it is not entirely clear what the user wants, it would not be appropriate for the system to choose arbitrarily without user intervention." ([10.1109/icse.2015.43](https://doi.org/10.1109/icse.2015.43), l.190).
  This is I2.
- **Undoing an old step should take what depends on it** (measured, n = 28): "1 used linear, 7 used script, and 18 used cascading" ([10.1145/1182475.1182478](https://doi.org/10.1145/1182475.1182478), l.329).
  It is the only measured preference among the conflict policies, and it comes from a single-user task (research document, l.237).
- **Among human peers, local undo is preferred** (measured, n = 20): "Out of all the participants, 70% preferred a local undo stack in both scenarios" (Nuss 2016, [thesis](http://scholarsarchive.byu.edu/etd/5875), l.1220), and 40–45% expected a confirmation before undoing something another person's change depended on (research document, l.577).
  The second number is I6.
- **But a shared stack can suit close work** (measured, n = 32): two people building one tower rated a shared world stack highest on social connection, IOS 4.48 (Rasch 2024, [10.1145/3613904.3642864](https://doi.org/10.1145/3613904.3642864); research document, l.252).
  This is why the scope of your Cmd+Z stays an open alternative below.
- **Agents do better when told what was undone** (harness): resuming without the environment rewound scored 43.9% against 87.8% with it (AgentRewind, [10.48550/arXiv.2608.14380](https://doi.org/10.48550/arXiv.2608.14380); research document, l.525).
  This is I4.
- **Whole rewrites force whole restores** (measured, n = 12): ChatGPT Canvas rewrites forced version-history restores in 8 instances across 6 of 12 participants (Semantic Commit, [10.1145/3746059.3747778](https://doi.org/10.1145/3746059.3747778); research document, l.303).
  This is the "too coarse" side of the research's RQ4 (l.342).

No source measured undo with an AI agent as the second actor in an editor with a person in the loop (research document, l.183).

## How it fits

| Idea | Serves (`VISION.md` goal) | Strains | Lands in (`docs/ARCHITECTURE.md` layer) | Issues |
|---|---|---|---|---|
| I1 | 6, the record is in the repository: the oplog says which turn wrote each line and how each undo was made | your Cmd+Z stays global, the scope human peers rated lowest | authoring: `bevy_dark_factory`'s dispatch and oplog | none yet |
| I2 | 2, one vocabulary: your keys and the Night Shift's tools call one undo | every operation's `commit` must stop writing the file | authoring: `bevy_dark_factory` and `dark_factory_mcp` | none yet |
| I3 | 6: History is read from the record | plan steps are only as good as the Night Shift's plan | authoring: `bevy_dark_factory` | none yet |
| I4 | 7, nobody is asked to trust an agent's memory: the Night Shift reads its standing from the log | none | authoring: `dark_factory_mcp` | none yet |
| I5 | 2: one declaration serves both guards | about 65 operations gain a method, and an under-declared footprint allows an overwrite | authoring: every operation in `bevy_dark_factory` | none yet |
| I6 | 2: one rule for every door to your edits | none | authoring: `bevy_dark_factory` and `dark_factory_mcp` | none yet |

The order of work, from the research document (l.432):

```mermaid
flowchart TD
    I1[I1 turn stamp] --> W[a commit that does not write]
    W --> I2[I2 one atomic undo]
    I2 --> I5[I5 footprints]
    I1 --> S1[I3 stage 1: the opened turn]
    I2 --> S2[I3 stage 2: Undo step]
    I5 --> S2
    I1 -.cheapest after.-> I4[I4 standing]
    I2 --> I6[I6 undo_ask]
    I5 --> I6
```

*The six ideas in dependency order; schematic.*

Two adopted issues from the point-and-note research sit next to this work: stamping the held note on every oplog line ([#703]) and undoing a note in one step ([#704]).

## Alternatives and what would decide them

- **Whose edits your Cmd+Z may reach: everyone's (today), per actor, or a region**: human peers preferred local undo, but a shared stack did best under close collaboration; once I1 records routes, how often your Cmd+Z of a Night Shift change is redone within a minute would decide it.
- **The turn live and stamped, or held pending until Keep**: reading nsgo-dev/game's code, and whether people undo single Night Shift edits before they answer, which I1's routes will show.
- **Atomic or partial**: how often a turn undo meets a blocker, and which of Azurite's three outcomes people pick when it does.
- **Plan steps as a middle level, or none**: the ledger's count of operations per turn; if most turns are a handful, steps add little.
- **The Night Shift pulls its standing, or is told**: how often it acts on an id you already undid, under each design.
- **Footprints, values or consequences as the conflict test**: replaying recorded interleavings through each and comparing false refusals with missed overwrites.
- **Ask, or refuse outright**: how often the Night Shift tries to undo your edit and how often you say yes; rare attempts or a rare yes favour the refusal.

## What is not yet true

- None of I1 to I6 is in bevy_dark_factory at `2ae918ea`; every "with" above is a proposal.
- The two images labelled CONCEPT are pictures of a proposal, made by an image model from a real still; the editor does not look like that.
- The stills confirm departures 2 and 3 at run time; the others, including that a newer `plan_set` blocks a turn's undo and that `edit.undo` lets the Night Shift press your Cmd+Z, are still read from the code, not run.
- I2 needs a commit that does not write, which touches every operation's `commit`.
- Every conclusion is transferred from studies of human peers, single users or agents with no person (research document, l.685).
- Pages in bevy_dark_factory still say Cmd+Z takes "the newest change still in effect, whoever made it" (`docs/PROJECT.md:80`); the research lists them, and their scope half waits for the decision above.

## In three lines

- The hand-back's reorder is what makes your Cmd+Z refuse and orphan part of a Night Shift turn; a turn stamp written as it happens (I1) removes it.
- One undo of a set of ids, judged per member and committed whole (I2), with footprints instead of the whole map (I5), says what stays and why.
- Build first: the turn stamp (I1), then a commit that does not write.

[#703]: https://github.com/dark-incorporated/bevy_dark_factory/issues/703
[#704]: https://github.com/dark-incorporated/bevy_dark_factory/issues/704

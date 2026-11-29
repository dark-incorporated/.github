# One undo history shared by you and the Night Shift — a guide

Explains [Undo grouping for agent edits: how a person and the Night Shift should share one history](2026-11-28-undo-grouping-for-agent-edits.md).
Status: proposals, not yet decided; the owner recommended all six ideas, and no issue carries them yet.

## What you are deciding

Which of six changes to the shared undo history should be built, and in what order?

- **Leave things as they are.** Whenever you edit during a Night Shift turn, one of its changes can end up with no way back.
- **Fix only the cause.** Stamp each change with its turn and keep History in the order things happened (the first idea).
- **Build all six, in the order of work below.** Some ideas wait on others; that section shows which.

**Recommended: build all six, starting with the turn stamp.**
The stamp removes the cause of the lost change, and the other five make undo predictable and visible.
How sure: the failure was seen running; the remedies rest on studies of other editors and of agents working alone, because no study has a person and an AI agent editing the same world.
One fact would change this: how often the Night Shift tries to undo something you made.
If that is rare, refusing outright beats asking (the sixth idea).

## The problem, in one scene

You are furnishing the bedroom map in the Dark Factory, and you ask the Night Shift to turn the sitting area to face the room.
It rotates the pouffe to 45 degrees.
While it works, you rotate the teal armchair yourself.
It then rotates the sofa and the desk chair, and hands its turn back as one card covering the pouffe, the sofa and the desk chair.
You keep it, and later you change your mind and press Cmd+Z.
The sofa and the desk chair turn back, but the pouffe does not, and now it has no row in History from which to take it back.
Everything below is about that Cmd+Z: what it should take back, whose edits it may reach, and what you and the Night Shift should see.

## Today's editor

Before the hand-back, History lists the four changes in the order they happened, each marked "you" or "the Night Shift".

<img src="media/2026-11-28-undo-grouping-for-agent-edits/today-before.png" alt="The bedroom with the Inspector's history listing the original map, then the pouffe turned by the Night Shift, the armchair turned by you, the sofa and the desk chair turned by the Night Shift, in that order.">

*Four changes in real-time order before the hand-back; still, map bedroom.*

The hand-back card lists one bullet for each change the Night Shift named, and offers Undo all and Keep.

<img src="media/2026-11-28-undo-grouping-for-agent-edits/today-card.png" alt="The hand-back card titled Sitting area turned to face the room, listing the pouffe, sofa and desk chair turns as three bullets above a red Undo 3 operations button and a Keep button.">

*The hand-back card for the pouffe, sofa and desk chair; still, map bedroom.*

When you press Keep, the editor folds the turn into one row and moves it above your armchair rotation, although you made that change between the pouffe and the sofa.

<img src="media/2026-11-28-undo-grouping-for-agent-edits/today-kept.png" alt="After Keep, History shows the original map, then your armchair turn, then one row reading now: 3 changes by the Night Shift, and the Inspector's UNDO line names the desk chair's turn plus two more.">

*After Keep, the turn is one row, now above your armchair rotation; still, map bedroom.*

Your Cmd+Z then takes that row first.
It undoes the desk chair and the sofa, refuses the pouffe because you changed the map after it, and drops the whole row.

<img src="media/2026-11-28-undo-grouping-for-agent-edits/today-refused.png" alt="After Cmd+Z a notice reads cannot undo turned pouffe to 45 deg because 0001 changed the map after 0000, History's top row is your armchair turn, the redo row reads 2 changes again, and the pouffe on the map is still turned.">

*Cmd+Z on the kept turn: the pouffe refused and left with no row; still, map bedroom.*

The pouffe's rotation can now be reached only by looking up its number in the record of changes.
Running the editor confirmed this; the refusal shows as a notice over the map.

## Words you need

- **Undo.** Cmd+Z takes back the newest change still in effect, whoever made it.
  The Night Shift's own undo, given no number, takes back only its own newest change.
- **Turn.** Everything the Night Shift writes from its first change after one hand-back until the next.
- **Hand-back.** The card that ends a turn, listing each change, with Undo all and Keep.
  Afterwards History shows the turn as one row, "N changes".
- **Blocker.** A newer change that stops an older one being undone.
  Today any newer change anywhere on the map blocks.
- **Footprint.** The things on the map that one change touched.
  The fifth idea would record it.

## Stamp each change with its turn

**What you would see.**
History stays in the order things happened, before and after the hand-back.
Your armchair rotation splits the Night Shift's turn into two runs: the pouffe below it, the sofa and the desk chair above it.
Cmd+Z takes the desk chair and the sofa together, then your armchair, then the pouffe, and refuses nothing.

<img src="media/2026-11-28-undo-grouping-for-agent-edits/stack.svg" alt="Two stacks of the same four rotations, the pouffe, your armchair, the sofa and the desk chair: today the group of three Night Shift changes sits above your armchair rotation and one Cmd+Z refuses the pouffe and leaves it with no row; with a turn stamp the stack holds the desk chair and sofa on top, then your armchair, then the pouffe, and three Cmd+Z presses refuse nothing.">

*Today's stack after the hand-back beside the stamped one; schematic.*

Undo all on the card still takes the whole turn.
Only Cmd+Z works run by run.

**What it costs.**
The Night Shift calls nothing new.
Every change in the record gains its turn's number.
Every undo records how it was made: Cmd+Z, Undo all, the Agent workspace's Undo on a row, by number, or by the Night Shift.
The code that lifts the turn above your edits is deleted.
The hand-back refuses any change that lacks the turn's stamp.
It does not settle whose edits Cmd+Z may reach: that stays everyone's.

**How sure.**
Evidence: *reasoned*; the failure it removes was seen running.
Balance: *net gain*.

<sub>Sources: research [I1](2026-11-28-undo-grouping-for-agent-edits.md#i1-stamp-the-turn-on-every-oplog-line-keep-cmdz-in-real-time-order-delete-the-reorder); code `editor.rs:422-445`, `ops.rs:117-170`, `turn_ledger.rs:413-415`; engines' caller-owned scopes (Roblox, Unreal, Houdini, tldraw); issues: none yet.</sub>

## Undo a set of changes all at once or not at all

**What you would see.**
Today four ways of undoing a turn follow two rules.
Cmd+Z skips a refused change and carries on.
Undo all, the Night Shift's own turn undo and a jump back in History stop at the first refusal and keep what they undid.
With this idea all four use one operation, "undo exactly these changes", which either undoes the whole set or changes nothing.

```mermaid
flowchart LR
    Z[Cmd+Z on a turn] --> P
    U[Undo all on the card] --> P
    A[the Night Shift's undo of a turn] --> P
    J[a jump back in History] --> P
    P{{undo exactly these changes}} --> T[a verdict for each change: undo it, or it stays because of a blocker]
    T --> C[undo all of them in one save]
    T --> N[or change nothing]
```

*Four ways to undo, one shared check; schematic.*

One earlier editor, Azurite, offered three outcomes when an undo met a conflict: undo only the free changes, undo the blockers too, or cancel.
Here those three become three inputs to the one operation.
When a change is blocked, the button says so before you press it, and a table says which change stays and why.
In the bedroom, on today's rule, it reads "Undo 2 of 3; 1 stays because you turned the armchair after it".

<img src="media/2026-11-28-undo-grouping-for-agent-edits/concept-undo-plan.png" alt="A concept of the hand-back card with a three-row table marking the desk chair and sofa turns will undo and the pouffe turn stays because your armchair turn came after it, above a red button reading Undo 2 of 3; 1 stays because you turned the armchair after it.">

*The verdict table on the card, on today's rule; concept, google/gemini-3-pro-image, not the editor.*

**What it costs.**
The Night Shift's preview of a turn undo returns the same table, so it stops claiming the full count when a change would be refused.
One prerequisite is large: today every change saves the map file as it commits.
Judging the second change on the map left by the first needs a commit that does not save, and that touches every operation.

**How sure.**
Evidence: *measured in studies*, one of 12 people in another editor.
Balance: *trade-off*; the cost is the commit change.

<sub>Sources: research [I2](2026-11-28-undo-grouping-for-agent-edits.md#i2-one-atomic-undo-of-a-set-of-ids-used-by-every-walker); code `present.rs:929-961`, `ops_brp.rs:3037-3045`, `ops_brp.rs:3071-3085`, `editor.rs:13866-13925`, `editor.rs:14055-14079`, `ops.rs:1778`; Azurite 10.1109/icse.2015.43; issues: none yet.</sub>

## Open the turn in History

**What you would see.**
Today a kept turn is one row, "3 changes", and you cannot see where your own edits fell inside it.
With this idea the row carries the hand-back's summary and opens into the turn's plan steps and their changes.
Your armchair rotation shows in place, marked "mine, during turn".

<img src="media/2026-11-28-undo-grouping-for-agent-edits/concept-turn-opened.png" alt="A concept of History with a highlighted row Sitting area turned to face the room by the Night Shift, opened to step 1 of 1 and four turns, the armchair's marked mine, during turn and outlined in cyan.">

*The turn opened in History, first stage; concept, google/gemini-3-pro-image, not the editor.*

This turn had no plan, so it is one step.
In a second stage, after the all-or-nothing undo and footprints, each step gets an "Undo step", and a jump into the turn shows the verdict table before it runs.

**What it costs.**
The Night Shift calls nothing new; the steps come from its last plan.
Nothing is stored: each step's status is worked out from the record and never written back to the plan file.
The result is only as good as the Night Shift's plan, which is optional.

**How sure.**
Evidence: *reasoned*.
Balance: *net gain*.

<sub>Sources: research [I3](2026-11-28-undo-grouping-for-agent-edits.md#i3-open-the-turn-in-the-history-panel-and-the-hand-back-card); code `editor.rs:1257`, `present.rs:138-145`; prior art in nsgo-dev/game, VS Code, Windsurf, Replit; issues: none yet.</sub>

## Tell the Night Shift what you took back

**What you would see.**
A later hand-back from the Night Shift leaves off what you already undid, and says so.
Today, after your Cmd+Z, the Night Shift learns only that the next undo has changed.
A later hand-back would still list the sofa and the desk chair, because the card shows each change's logged result.
With this idea the Night Shift can ask where each change of the open turn and the last handed-back turn stands: in effect or undone, by whom and by which route.

```mermaid
sequenceDiagram
    actor P as You
    participant E as The Dark Factory
    participant N as The Night Shift
    P->>E: Cmd+Z on the turn
    E->>E: desk chair and sofa undone
    N->>E: asks what has changed
    E-->>N: today: only that the next undo is different
    E-->>N: with the idea: sofa and desk chair undone by you, with Cmd+Z
    N->>E: hands back pouffe, sofa and desk chair
    E-->>N: with the idea: sofa and desk chair left off the card, and named
```

*What the Night Shift hears after your Cmd+Z, today and with the idea; schematic.*

**What it costs.**
Nothing new is stored.
One calculation reads each change's standing from the record, using the turn stamp's route to say how it was undone, so it survives an editor restart.

**How sure.**
Evidence: *measured in studies*, but only with agents and no person in the loop.
Balance: *net gain*.

<sub>Sources: research [I4](2026-11-28-undo-grouping-for-agent-edits.md#i4-standing-the-agent-sees-which-of-its-changes-a-person-took-back); code `ops_brp.rs:4290-4294`; AgentRewind 10.48550/arXiv.2608.14380; issues: none yet.</sub>

## Judge blockers by what each change touched

**What you would see.**
Today any newer change anywhere on the map blocks an undo, and only the newest blocker is named.
With this idea a change is blocked only by a newer change that touched the same things, and every blocker is named.

<img src="media/2026-11-28-undo-grouping-for-agent-edits/footprint.svg" alt="Undoing the pouffe rotation while your armchair rotation is newer: today the whole bedroom counts as the pouffe rotation's footprint, so your rotation blocks it; with footprints the pouffe rotation touches the pouffe and yours touches the armchair, they do not overlap and the pouffe can be undone, while a rotation of the pouffe itself would still block it and be named.">

*Undoing the pouffe with your armchair rotation in effect, today and with footprints; schematic.*

**What it costs.**
Every operation must declare its footprint, with no default, worked out from the line it already records.
An operation that really touches everything declares the whole map.
The existing second check on an operation's declared state becomes this same declaration.
About 65 operations gain a method, and an under-declared footprint would let an undo overwrite an edit without warning.

**How sure.**
Evidence: *measured in studies*.
Balance: *trade-off*.

<sub>Sources: research [I5](2026-11-28-undo-grouping-for-agent-edits.md#i5-footprint-derived-from-the-recorded-line); code `ops.rs:9102-9117`, `ops.rs:9136-9160`, `ops.rs:1830-1845`, `ops_plan.rs:161`; DistEdit 10.1145/198425.198427; issues: none yet.</sub>

## Make the Night Shift ask before undoing your edit

**What you would see.**
If the Night Shift wants to undo your armchair rotation, a row appears in the Agent block asking you, with the verdict table, and nothing changes until you answer.

```mermaid
flowchart TD
    W[The Night Shift wants to undo a change by its number] --> Q{did a person make it?}
    Q -->|no| G[the undo goes ahead]
    Q -->|yes| K[a row in the Agent block asks you, with the verdict table]
    K -->|you say yes| G
    K -->|you say no| L[the change stays]
```

*The question before the Night Shift takes your edit; schematic.*

**What it costs.**
The Night Shift gains an "ask before undoing" request, copied from the one it already uses before removing a piece you placed.
Its own press of Cmd+Z through the editor's command tool follows the same rule.
That closes a second way round the rule that already stops its plain undo reaching your edits.
How often the Night Shift tries this is to be measured on the bench first.

**How sure.**
Evidence: *reasoned*; no source shows agents doing this.
Balance: *uncertain trade-off*.

<sub>Sources: research [I6](2026-11-28-undo-grouping-for-agent-edits.md#i6-undo_ask-the-agent-asks-before-taking-a-persons-edit); code `ops.rs:9033-9040`, `ops_brp.rs:3636`, issue #530; Nuss 2016; issues: none yet.</sub>

## How it fits

The table gives each idea's goal in `VISION.md`, what it strains, its layer in `docs/ARCHITECTURE.md` and its issues.

| Idea | Serves (`VISION.md` goal) | Strains | Lands in (`docs/ARCHITECTURE.md` layer) | Issues |
|---|---|---|---|---|
| Turn stamp | 6, the record is in the repository: the record says which turn wrote each change and how each undo was made | your Cmd+Z stays global, the scope human peers rated lowest | authoring: `bevy_dark_factory`'s dispatch and record | none yet |
| All-or-nothing undo | 2, one vocabulary: your keys and the Night Shift's tools call one undo | every operation's commit must stop saving the file | authoring: `bevy_dark_factory` and `dark_factory_mcp` | none yet |
| Open the turn | 6: History is read from the record | plan steps are only as good as the Night Shift's plan | authoring: `bevy_dark_factory` | none yet |
| Tell the Night Shift | 7, nobody is asked to trust an agent's memory: the Night Shift reads its standing from the record | none | authoring: `dark_factory_mcp` | none yet |
| Footprints | 2: one declaration serves both checks | about 65 operations gain a method, and an under-declared footprint allows an overwrite | authoring: every operation in `bevy_dark_factory` | none yet |
| Ask first | 2: one rule for every way to your edits | none | authoring: `bevy_dark_factory` and `dark_factory_mcp` | none yet |

The order of work, from the research document:

```mermaid
flowchart TD
    A[Turn stamp] --> W[A commit that does not save the file]
    W --> B[All-or-nothing undo]
    B --> F[Footprints]
    A --> S1[Open the turn in History: show it]
    B --> S2[Open the turn in History: Undo step]
    F --> S2
    A -.cheapest after.-> T[Tell the Night Shift what you took back]
    B --> K[Ask before undoing your edit]
    F --> K
```

*The six ideas in dependency order; schematic.*

Two adopted issues from the point-and-note research sit next to this work: putting the held note's stamp on every record line ([#703]) and undoing a note in one step ([#704]).

## Alternatives and what would decide them

- **Leave things as they are.**
  It costs the lost pouffe change, and the pages promising "one undo history" stay wrong.
  It is better if such edits are rare; no count exists yet.
- **Whose edits Cmd+Z may reach: everyone's (today), per actor, or a region.**
  Human peers preferred local undo, but a shared stack did best under close work, and a regional Cmd+Z needs a setting and a second key.
  Recorded routes would show how often you redo a Cmd+Z within a minute, a sign it took too much.
- **The turn live and stamped, or held until Keep.**
  Holding it, as nsgo-dev/game does, keeps its writes out of History until you answer.
  Whether people undo single Night Shift edits before they answer would decide it.
- **All-or-nothing or partial undo.**
  DistEdit shipped partial because its users preferred it.
  How often a turn undo meets a blocker, and which of Azurite's outcomes people pick, would decide it.
- **Plan steps, or none.**
  Steps add little if most turns are a handful of changes.
- **The Night Shift pulls its standing, or is told.**
  Telling pushes each undo into its next answer, as Claude Code does after a restore.
  How often the Night Shift acts on a change you already undid would decide it.
- **Footprints, values or consequences as the conflict test.**
  Consequences, meaning the map's own checks, was dropped as unsound; comparing values is what paper-lite does.
  Replaying recorded interleavings through each, counting false refusals against missed overwrites, would decide it.
- **Ask, or refuse outright.**
  Refusing extends the rule that already stops the plain undo reaching your edits.
  Rare attempts, or a rare yes from you, would favour it.

## Open questions and what is not yet true

- None of the six ideas is in the Dark Factory today; every "with this idea" above is a proposal.
- The two images captioned as concepts are pictures of a proposal, made by an image model from a real still; the editor does not look like that.
- The stills confirm the reorder, the partial undo and the lost row.
  Other behaviours, including that a newer plan update blocks a turn's undo and that the Night Shift can press your Cmd+Z, are read in the code and not run.
- Every conclusion is carried over from studies of human peers, single users or agents with no person.
- Pages in the Dark Factory's own guide still say Cmd+Z takes "the newest change still in effect, whoever made it"; the research lists them, and their scope half waits for the decision above.
- For you: whether Cmd+Z should reach everyone's changes, as today, or only your own.

## Sources

Labels are the research document's: *measured* is a number from a study, *reported* a product, forum or issue claim.

| Finding | Number | Source | Label |
|---|---|---|---|
| Refusing what people consider undoable frustrates them, and a whole-map rule was too restrictive (footprints) | "users tend to get frustrated when they are unable to undo something that they consider to be undoable" | DistEdit, [10.1145/198425.198427](https://doi.org/10.1145/198425.198427), l.1943 and l.1939 | measured |
| Offering the choice halves the time spent backtracking (all-or-nothing undo) | 386.3 s against 768.8 s, n = 12 | Azurite, [10.1109/icse.2015.43](https://doi.org/10.1109/icse.2015.43), l.190; research document l.264 | measured |
| Undoing an old step should take what depends on it | "1 used linear, 7 used script, and 18 used cascading", n = 28; one user at a time | [10.1145/1182475.1182478](https://doi.org/10.1145/1182475.1182478), l.329; research document l.237 | measured |
| Among human peers, local undo is preferred | "Out of all the participants, 70% preferred a local undo stack in both scenarios", n = 20 | Nuss 2016, [thesis](http://scholarsarchive.byu.edu/etd/5875), l.1220 | measured |
| People expect a confirmation before undoing what another person's change depended on (ask first) | 40–45% | Nuss 2016; research document l.577 | measured |
| A shared stack can suit close work | IOS 4.48, n = 32 | Rasch 2024, [10.1145/3613904.3642864](https://doi.org/10.1145/3613904.3642864); research document l.252 | measured |
| Agents do better when told what was undone (tell the Night Shift) | 43.9% against 87.8%; agents only, no person | AgentRewind, [10.48550/arXiv.2608.14380](https://doi.org/10.48550/arXiv.2608.14380); research document l.525 | measured, no person |
| Whole rewrites force whole restores | 8 instances across 6 of 12 participants | Semantic Commit, [10.1145/3746059.3747778](https://doi.org/10.1145/3746059.3747778); research document l.303 | measured |

No source measured undo with an AI agent as the second actor in an editor with a person in the loop (research document, l.183).

Code locations, as the research document read them at `bevy_dark_factory` main `63ab4f724a`:

- The record's entries and undo lines: `ops.rs:117-170`, `ops.rs:8951-8966`; the agent's plain undo: `ops.rs:9033-9040`.
- The two refusal checks: `ops.rs:9102-9117`, `ops.rs:9136-9160`; commit saves the file at `ops.rs:1778`; the layout accept line at `ops.rs:1830-1845`.
- The hand-back and its reorder: `editor.rs:390-448`, `editor.rs:422-445`; the group row: `editor.rs:1257`; group undo: `editor.rs:14055-14079`; the refusal notice: `editor.rs:14325-14335`; the jump: `editor.rs:13866-13925`.
- The card and Undo all: `present.rs:138-145`, `present.rs:929-961`; the Agent workspace's Undo: `present.rs:979-991`.
- The Night Shift's side: turn undo `ops_brp.rs:3071-3085`, its preview `ops_brp.rs:3037-3045`, the card's results `ops_brp.rs:4290-4294`, the command door `ops_brp.rs:3636`, the stack check `ops_brp.rs:3275-3307`; plan updates are logged at `ops_plan.rs:161`.
- The turn ledger: `turn_ledger.rs:1-18`, `turn_ledger.rs:413-415`, `turn_ledger.rs:741-748`; the stated scope of Cmd+Z: `docs/PROJECT.md:80`.

The stills were captured from `bevy_dark_factory` `2ae918eabb7a182711fefe91cb8e80ec365b6006` on big (Xvfb 1280x720), map bedroom, on 2026-11-29.
The two concept images were made by `google/gemini-3-pro-image` from those stills.

[#703]: https://github.com/dark-incorporated/bevy_dark_factory/issues/703
[#704]: https://github.com/dark-incorporated/bevy_dark_factory/issues/704

# What game editors and agent interfaces teach the Dark Factory — a guide

Explains [the research document](2026-11-02-game-editor-best-practices.md).
**Status:** findings, not a decision; the research offered four options and none has been adopted, though option 2 has since been answered by later work.

## What you are deciding

You are choosing which, if any, of the research's four follow-ups to pursue so that the Dark Factory's editor works well for you and for the Night Shift.

- Leave things as they are.
- Option 1: measure how well the Night Shift's tools work, on a small fixed set of editor tasks.
- Option 2: check whether one Night Shift turn becomes one undo step (answered since).
- Option 3: acquire and read a book on how to design game-tool interfaces.
- Option 4: do not copy the big engines' tool counts.

The research ranks none of them.
Option 1 is the only one that is still open and backed by measured numbers, though they come from another domain, so the evidence is moderate in the research's own word.
One fact would change that: the book of option 3 is the most relevant source the research found, and it could not be read.

## The problem, in one scene

You are furnishing the bedroom map in the Dark Factory while the Night Shift works on the same map.
It turns the pouffe, the sofa and the desk chair; you turn the armchair.
You both use the same verbs, and one list of changes shows you both.
The research asked whether anyone has written down how to build an editor that an agent drives as well as a person.
It also asked where the Dark Factory already follows that advice and where it departs from it.

## Today's editor

Every change in the scene is a row in one list called History, whoever made it.
One UNDO line names the newest change, and it does not matter whose it is.

<img src="media/2026-11-02-game-editor-best-practices/today-one-history.png" alt="The bedroom with the Inspector's history listing the pouffe, sofa and desk chair turns by the Night Shift and the armchair turn by you in one list, and an UNDO line naming the desk chair's turn.">

*One history for both authors; still, map bedroom.*

A command palette (Ctrl+K) lists every verb with its key.
The Night Shift can run the same verbs by name.
A verb that does not apply on the current tab stays in the list with the reason.

<img src="media/2026-11-02-game-editor-best-practices/today-palette.png" alt="The command palette filtered by turn, its first row Map: Turn the piece left with the key R highlighted, and four Meshes and Tiles rows marked Not on this tab.">

*The palette: a verb, its key, and why some verbs are refused here; still, map bedroom.*

Two things go wrong, or are unknown.
The Inspector's LAST line says an agent framed the whole map, yet History has no row for it, so that change cannot be undone.
And nobody has measured how easily the Night Shift finds the right tool, or how long its replies are.

## Words you need

- **Operation**: one named change, such as turning the armchair; keys, menus and the Night Shift all make changes through the same operations.
- **History**: the list of changes in the Inspector, which UNDO walks back one row at a time.
- **The Night Shift's tools**: the set of calls the Night Shift uses to drive the editor; each one runs an operation.
- **Hand-back**: the moment the Night Shift presents its finished turn to you.
- **Grouping**: the rule for which changes one undo takes back together.

## Option 1: measure the Night Shift's tools

**What you would see.**
Picture the Night Shift turning the desk chair.
It makes one call and gets a reply.
The test would run a small fixed set of tasks like that one.
It would show whether long replies, too many tools or missing guardrails make the Night Shift fail.

The reason to suspect the interface matters comes from SWE-agent, an agent that fixes real code.
With the same model, its interface changed the results.
Its principles were simple actions, compact actions that do the common thing in one step, short feedback and early guardrails.
The full setup solved 18.0% of a set of real code-fixing tasks.
Removing one piece cost this much:

| Change to the agent's interface | Resolved | Difference (points) |
|---|---|---|
| No dedicated edit command | 10.3% | -7.7 |
| Edit without the syntax check | 15.0% | -3.0 |
| Show the whole file instead of a 100-line window | 12.7% | -5.3 |
| Iterative search instead of summarised search | 12.0% | -6.0 |

These come from one benchmark, one kind of task and 2024 models.
The research judged the direction credible and the sizes possibly not transferable to a game editor.

The research read two things in the Dark Factory as matching good practice.
A test fails if any change can be made by a person but not by the Night Shift, or the reverse; no source the research found asks for that.
The guardrails partly match: a change can be previewed before it is written, and a note keeps the Night Shift inside its area, though only by agreement.

```mermaid
flowchart LR
    subgraph DF[The Dark Factory today]
        N[the Night Shift] -->|its tools| M[the tool server]
        M -->|remote link| E[the editor]
        Y[you] -->|keys, menus, palette| E
        E -->|starts it, then remote link| G[the running game]
    end
    subgraph BV[The Bevy editor plan, reported]
        BE[the editor] -->|remote link| BG[the game]
        BG --- BT[dev tools as plugins in the game, behind a flag]
    end
```

*Both designs keep the editor apart from the game and talk to it over a remote link; schematic.*

The research marked that separation as matching the Bevy project's plan.

**What it costs.**
It changes nothing in the editor.
It takes some Night Shift turns on a fixed task set and someone to read the results.
The research gives no estimate of the effort.

**How sure.**
Evidence: *measured in studies*, from another domain. Balance: *not judged*.

<sub>Sources: [research section 2](2026-11-02-game-editor-best-practices.md#2-agents-are-a-new-kind-of-user-and-need-their-own-interface-swe-agent) and its option 1, l.31–40, l.62–64, l.66, l.73; SWE-agent, doi:10.52202/079017-1601; Bevy editor prototypes page and "editor questions"; parity test `tests/operations_have_two_front_ends.rs:74` and `:433`; tools `crates/bevy_dark_factory/README.md:64`; the game started over the remote link `crates/blueprint_model/src/play.rs:1-5`; no issues.</sub>

## Option 2: check how undo groups work

**What you would see.**
Today your armchair turn and the Night Shift's three turns are four rows in one History.
The question is what happens when the Night Shift does one request that touches several things.
You should get one undo step, not many.

Ousterhout's *A Philosophy of Software Design* describes the design that answers this.
He splits undo into three parts: a general history, actions that each know one kind of change, and a grouping rule.
The third part belongs to the top of the program: "The policy for grouping actions (implemented by high-level user interface code to provide the right overall application behavior)."

<img src="media/2026-11-02-game-editor-best-practices/three-parts.svg" alt="Ousterhout's three parts of undo, a general history, actions that each know one kind of change, and a grouping policy set by high-level code, beside where the 2026-11-02 research placed the Dark Factory: the first two match its one registry of operations, each previewed, applied and undone, and the third was not checked then and has been answered since by the hand-back grouping.">

*Ousterhout's three parts beside the research's reading of the Dark Factory; schematic.*

The research found the first two parts in the Dark Factory: every verb is one operation in one registry, and each can be previewed, applied and undone.
It did not check who decides the grouping.
Since then the hand-back folds a whole Night Shift turn into one undo entry.
The later [undo-grouping research](2026-11-28-undo-grouping-for-agent-edits.md) records option 2 as answered by that, and lists what the grouping still gets wrong.

The Bevy project's own editor plans leave undo open and call it "one of the hardest aspects".
A community proposal would make layout and view changes undoable as well.
On the Dark Factory's History it might look like this.

<img src="media/2026-11-02-game-editor-best-practices/concept-view-history.png" alt="A concept of the Inspector's history with the four turns followed by two more rows: a widened inspector panel by you, tagged layout, and a framing of the whole map by the Night Shift, tagged view.">

*The Bevy community proposal's undo of layout and view, drawn on the Dark Factory's History; concept, google/gemini-3-pro-image, not the editor.*

The research did not examine whether the Dark Factory's undo reaches beyond map data.
Nothing in it proposes the extra rows for the Dark Factory.

**What it costs.**
The check itself costs nothing in the editor.
What it settled is where grouping lives: in the interface layer, not inside each operation.

**How sure.**
Evidence: *measured in studies*, for the passage the research read; the Dark Factory's side was *read in the code*. Balance: *not judged*; the research calls the evidence strong as a design principle.

<sub>Sources: [research section 1](2026-11-02-game-editor-best-practices.md#1-one-general-history-mechanism-many-small-actions-ousterhout), l.27, l.47, l.61, l.67, l.74; Ousterhout, §6.7, l.1447 and l.1429; work item E-071, `docs/loop/borrowing-from-mixar.md:69`; the hand-back grouping `EditorState::group_turn`, called by `blueprint/present`; no issues.</sub>

## Option 3: acquire and read Lightbown's book

**What you would see.**
Nothing in the bedroom changes.
The book is *Designing the User Experience of Game Development Tools*, the most relevant source the research found.
It is now in the home-still academic store, and no research has read it.

**What it costs.**
Reading time.
It is a reading, not a change, so it rules nothing out.

**How sure.**
Evidence: none yet, because the book is unread. Balance: *not judged*.

<sub>Sources: [research options](2026-11-02-game-editor-best-practices.md#what-the-evidence-supports-as-options-for-the-owner), l.15, l.75; Lightbown, doi:10.1201/9781003597780; no issues.</sub>

## Option 4: do not copy the big engines' tool counts

**What you would see.**
Every turn the Night Shift made in the bedroom was one of the editor's own operations, the ones you reach from the palette.
Search results say Unity has a first-party agent-control beta, Unreal 5.8 an experimental one, and Godot several from its community, one claiming 180 tools.
If that is true, an editor an agent can call is becoming ordinary.
The question then moves to how well the interface is designed, and a count of tools says nothing about that.

**What it costs.**
It rules out using a tool count as a target.
It asks for no work.

**How sure.**
Evidence: *reasoned*; the engine claims behind it are reported and unverified. Balance: *not judged*.

<sub>Sources: [research section 4](2026-11-02-game-editor-best-practices.md#4-editor-control-by-agents-is-arriving-in-the-big-engines-reported-only), l.18, l.53, l.76, l.82–83; no issues.</sub>

## How it fits

None of the options changes the editor; each is a check or a reading.
They sit as follows.

| Option | Serves (`VISION.md` goal) | Strains | Lands in (`docs/ARCHITECTURE.md` layer) | Issues |
|---|---|---|---|---|
| 1. Measure the Night Shift's tools | 7, automation is bounded and observable | none | authoring: the Night Shift's tools | none |
| 2. Check how undo groups | 2, one vocabulary: one undo for both authors | none | authoring: the editor | none; answered since |
| 3. Read Lightbown's book | none: it is a reading, not a change | none | none | none |
| 4. Do not copy tool counts | 2, the tools are the editor's own verbs | none | authoring: the Night Shift's tools | none |

```mermaid
flowchart LR
    O1["Option 1: measure the Night Shift's tools"] --> S1["no measurement recorded in docs/research"]
    O2["Option 2: check undo grouping"] --> S2["answered: the hand-back grouping and the undo-grouping research"]
    O3["Option 3: read Lightbown's book"] --> S3["in home-still's academic store, unread by any research"]
    O4["Option 4: do not copy tool counts"] --> S4["a caution; the 180-tool claim is unverified"]
```

*Where each option stands at the time of this guide; schematic.*

## Alternatives and what would decide them

- **Leave things as they are.** The Night Shift's interface stays unmeasured, so long replies or missing guardrails would go unseen. It is the better choice if you accept the research's reading that the interface already matches the practices it found.
- **Option 1, measure.** It costs some turns and a reader. It would be the better choice if you want to know whether verbosity, tool count or missing guardrails hurt, which is the research's own test.
- **Option 2, who sets the grouping.** Decided since, by the hand-back grouping and the undo-grouping research.
- **Option 3, read or not.** Reading the book would say whether it changes any reading above.
- **Option 4, how many tools.** Nothing in the research decides a number, and the 180-tool figure says nothing about quality.

## Open questions and what is not yet true

- No paper on game-editor design was read, because the home-still corpus held none.
- The engine claims of option 4 are unverified, and no engine's code or documentation was read.
- The research did not measure the Night Shift's interface, and no later research records a measurement of it.
- The comparison with the Dark Factory was the research's earlier reading of the code, not a fresh audit.
- The research marked the data files as probably merge-friendly and did not check how they diff and merge. It read an earlier file format; project files are YAML today.
- The image labelled CONCEPT shows the Bevy community proposal on today's History, made by an image model from a real still. Neither the Dark Factory nor the research plans it.
- Lightbown's book has not been read by any research.
- For you: whether to run the measurement of option 1, and whether to have the book read.

## Sources

Labels are the research document's: *measured* means the research read the passage or the numbers itself, *reported* a plan or a second-hand claim, *unread* a source it found and could not read.

| Finding | Source | Label |
|---|---|---|
| Undo splits into a general history, actions for one kind of change each, and grouping owned by high-level code. "The placement of fences is determined by higher-level code" (l.1429) | Ousterhout, *A Philosophy of Software Design*, 2nd ed., §6.7 | measured (the passage read) |
| Interface design moves agent results: 18.0% falls to 10.3%, 15.0%, 12.7% and 12.0% in four ablations | SWE-agent, [10.52202/079017-1601](https://doi.org/10.52202/079017-1601); the page was read to 100,000 of 204,000 characters (l.81) | measured, for its ablations |
| The editor stays apart from the game; undo is open | Bevy editor prototypes page and "editor questions" | reported: plans, not results |
| Unity, Unreal and Godot have agent-control servers | search snippets only | reported, unverified |
| The most relevant book on game-tool design | Lightbown, [10.1201/9781003597780](https://doi.org/10.1201/9781003597780) | unread |

The home-still corpus held no paper on game-editor design (l.11), so the research calls itself a small synthesis of three solid sources, not a survey of how Unity, Unreal or Godot are built (l.21).

Code locations, at the stills' commit:

- the verb ids and palette: `commands.rs:344` (`map.turn_left`), `ops_brp.rs:3562` (`blueprint_run_command`);
- the operations and the remote link: `docs/PROJECT.md:30`, `crates/blueprint_model/src/play.rs:20-21`;
- the project file format: `crates/blueprint_model/tests/a_project_file_is_yaml.rs`.

Stills: bevy_dark_factory `2ae918eabb7a182711fefe91cb8e80ec365b6006`, captured on big, map bedroom.

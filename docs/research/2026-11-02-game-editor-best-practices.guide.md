# What game editors and agent interfaces teach the Dark Factory — a guide

Explains ["What game editors and agent interfaces teach, measured against the Cauldron"](2026-11-02-game-editor-best-practices.md); stills from bevy_dark_factory `2ae918ea`.
**Status:** findings, not a decision; the research offered four options and none has been adopted.

## The problem, in one scene

You are furnishing the `bedroom` map in the Dark Factory while the Night Shift works on the same map.
It turns the pouffe, the sofa and the desk chair; you turn the armchair.
You both use the same verbs, and one History lists you both.
The research of 2026-11-02 asked whether anyone has written down how to build an editor that an agent drives as well as a person, and where the Dark Factory already follows that advice or departs from it.
The research document's title, quoted above, uses the editor's earlier name; this guide uses the current one.

## Today's editor

Every change in the scene, yours or the Night Shift's, is a row in one History, and one UNDO line names whichever change is newest.

<img src="media/2026-11-02-game-editor-best-practices/today-one-history.png" alt="The bedroom with the Inspector's history listing the pouffe, sofa and desk chair turns by the Night Shift and the armchair turn by you in one list, and an UNDO line naming the desk chair's turn.">

*One history for both authors; still, 2ae918ea, map bedroom.*

The command palette (Ctrl+K) lists every verb with its key.
Each row is a registered command with an id, such as `map.turn_left` for "Map: Turn the piece left" (`commands.rs:344`), and the Night Shift can run the same command by that id through `blueprint_run_command` (`ops_brp.rs:3562`).
A verb that does not apply on the current tab stays in the list with its reason.

<img src="media/2026-11-02-game-editor-best-practices/today-palette.png" alt="The command palette filtered by turn, its first row Map: Turn the piece left with the key R highlighted, and four Meshes and Tiles rows marked Not on this tab.">

*The palette: a verb, its key, and why some verbs are refused here; still, 2ae918ea, map bedroom.*

## The names you need

- **Operation** and **registry**: "there is one way to change anything, a typed operation in a single registry, and the keyboard, the menus and the agent all dispatch it" (`docs/PROJECT.md:30`).
- **plan, commit, Undo**: each operation has a pure `plan`, a `commit` that writes, and an `Undo` (research document, l.61 and l.64).
- **BRP**: the Bevy Remote Protocol, Bevy's JSON-over-HTTP interface; the editor starts a project's game as a separate process rather than linking it, and talks to it over BRP (`crates/blueprint_model/src/play.rs:1-5` and `:20-21`).
- **MCP** and **`dark_factory_mcp`**: the Model Context Protocol is how the Night Shift calls tools; `dark_factory_mcp` speaks it on one side and the editor's BRP on the other, as 32 typed tools that run the same operations a key press runs (`crates/bevy_dark_factory/README.md:64`).
- **The parity test**: every operation must have a BRP command, which is how the Night Shift reaches it, and a way in for a person, and every way in for a person must reach an operation (`tests/operations_have_two_front_ends.rs:74` and `:433`).
- **Hand-back**: the moment the Night Shift presents its finished turn to you; since work item E-071 it folds everything that turn did into one undo entry (`EditorState::group_turn`, called by `blueprint/present`; `docs/loop/borrowing-from-mixar.md:69`).
- **Fence**: Ousterhout's word for a marker in a history list that closes one group of undoable actions.
  It is not the note fence, which keeps the Night Shift inside a note's area.

## 1. One history, many small actions (Ousterhout)

[Research section](2026-11-02-game-editor-best-practices.md#1-one-general-history-mechanism-many-small-actions-ousterhout)

**What the source says.**
Ousterhout describes student editors that put undo inside the text class, which leaked knowledge between modules (research document, l.27).
His fix splits undo into three parts: a general history that stores actions and walks them back and forth, actions that each understand one kind of change, and a grouping policy.
The third part is owned by the top of the program: "The policy for grouping actions (implemented by high-level user interface code to provide the right overall application behavior)." (*A Philosophy of Software Design*, 2nd ed., §6.7, l.1447).
"The placement of fences is determined by higher-level code" (l.1429).

<img src="media/2026-11-02-game-editor-best-practices/three-parts.svg" alt="Ousterhout's three parts of undo, a general history, actions for one kind of change each, and a grouping policy set by high-level code, beside the research's reading: the first two match the Dark Factory's one registry of operations with plan, commit and Undo, and the third was not checked then and has been answered since by the hand-back grouping.">

*Ousterhout's three parts beside the research's reading of the Dark Factory; schematic.*

**What the research read in the Dark Factory.**
Every verb is an operation with `plan`, `commit` and `Undo` in one registry, which the research marked as matching the pattern the source recommends (l.61).
It did not check the third part: whether the grouping of actions is decided by the interface layer rather than inside operations (l.61), and it left that as option 2 (l.74).
In the bedroom, each turn is one such operation, and the History list is the general history that walks them back and forth.

**Since then.**
The hand-back now folds a Night Shift turn into one undo entry, and the later [undo-grouping research](2026-11-28-undo-grouping-for-agent-edits.md) records option 2 as answered by that and by itself, in its table "Guidance this contradicts".

## 2. The agent is a user with its own interface (SWE-agent)

[Research section](2026-11-02-game-editor-best-practices.md#2-agents-are-a-new-kind-of-user-and-need-their-own-interface-swe-agent)

**What the source says.**
SWE-agent ([10.52202/079017-1601](https://doi.org/10.52202/079017-1601)) claims that the design of the interface changes an agent's results even with the same model (research document, l.31).
Its four principles are simple actions, compact actions that do the common thing in one step, short feedback that reports the effect of the last action, and guardrails that catch mistakes early.
Changing one piece of its interface lowers the share of tasks resolved on SWE-bench Lite, a benchmark of real code-fixing tasks, from 18.0% with the full setup (l.31-38):

| Change to the agent's interface | Resolved | Difference (points) |
|---|---|---|
| No dedicated edit command | 10.3% | -7.7 |
| Edit without the syntax check | 15.0% | -3.0 |
| Show the whole file instead of a 100-line window | 12.7% | -5.3 |
| Iterative search instead of summarised search | 12.0% | -6.0 |

These numbers come from one benchmark, one task type (fixing code) and 2024 models; the research judged the direction credible and the sizes possibly not transferable to a game editor (l.40).

**What the research read in the Dark Factory.**
The parity test goes beyond every source the research found: none of them requires each operation to have both a way in for a person and one for an agent (l.62).
Whether the Night Shift's tools are simple and compact enough, and whether their results are short, was marked unknown and never measured (l.63).
In the bedroom, the Night Shift turned the desk chair with one operation; whether the reply tells it the effect in a line or in a page is the part never measured.
The guardrails partly match: `plan` is pure and `commit` writes, and the note fence limits the Night Shift to its area, though the fence is cooperative (l.64).

## 3. Bevy's own editor plans

[Research section](2026-11-02-game-editor-best-practices.md#3-the-bevy-projects-own-editor-plans-bevy-prototypes-editor-questions)

**What the source says.**
The Bevy project's editor prototypes page and its "editor questions" document are plans, not results, so the research labelled them reported (l.17).
The editor is meant as a scene-creation and debugging tool for mixed teams, "Hammer, not Unity" (l.44).
It does not inspect the running game; it talks to the game over BRP, and reusable dev tools are plugins compiled into the game behind a flag (l.46).
Settings and assets that merge cleanly in version control are a stated goal (l.45).

```mermaid
flowchart LR
    subgraph DF[The Dark Factory today]
        N[the Night Shift] -->|MCP| M[dark_factory_mcp]
        M -->|BRP| E[bevy_dark_factory, the editor]
        Y[you] -->|keys, menus, palette| E
        E -->|starts it from play.yaml, then BRP| G[the running game]
    end
    subgraph BV[The Bevy editor plan, reported]
        BE[the editor] -->|BRP| BG[the game]
        BG --- BT[dev tools as plugins in the game, behind a flag]
    end
```

*Both designs keep the editor apart from the game and talk to it over BRP; schematic.*

The research marked the Dark Factory's separation as matching the Bevy plan (l.66), and its RON data files as probably merge-friendly, not checked for how generated files diff and merge (l.65).
Project files are YAML today (`crates/blueprint_model/tests/a_project_file_is_yaml.rs`), so that reading was of an earlier format.
The Bevy documents call undo "one of the hardest aspects" and leave it open; a community proposal goes beyond scene data to settings and interface state (l.47).

<img src="media/2026-11-02-game-editor-best-practices/concept-view-history.png" alt="A concept of the Inspector's history with the four turns followed by two more rows, widened the inspector panel by you tagged layout, and now: framed the whole map by the Night Shift tagged view.">

*The Bevy community proposal's undo of layout and view, drawn on the Dark Factory's History; concept, google/gemini-3-pro-image, not the editor.*

The research did not examine whether the Dark Factory's undo reaches beyond map data (l.67), and nothing in it proposes the rows above for the Dark Factory.
In the still of today's editor, the Inspector's LAST line reads "an agent framed the whole map", and History has no row for it.

## 4. Agent control in the big engines (reported only)

[Research section](2026-11-02-game-editor-best-practices.md#4-editor-control-by-agents-is-arriving-in-the-big-engines-reported-only)

**What the source says.**
Search results said Unity has a first-party MCP beta, Unreal 5.8 an experimental first-party MCP server, and Godot several community ones, one claiming 180 tools (l.53).
The research did not open any vendor's documentation or code, so every one of these claims is reported and unverified (l.18, l.83).
If they are true, an editor that an agent can call is becoming ordinary, and the question moves to how well that interface is designed (l.53).
That is the source of option 4: do not copy a tool count (l.76).
Every turn the Night Shift made in the bedroom was one of the editor's own operations, the ones you reach from the palette; option 4 says that how many such tools an editor has is not itself a measure of quality.

## Why: the evidence

Labels are the research document's: *measured* means the research read the passage or the numbers itself, *reported* a plan or a second-hand claim, *unread* a source it found and could not read.

| Source | Label | What it carries |
|---|---|---|
| Ousterhout, §6.7 | measured (the passage read) | the three parts of undo; grouping owned by high-level code |
| SWE-agent, [10.52202/079017-1601](https://doi.org/10.52202/079017-1601) | measured, for its ablations; the page was read to 100,000 of 204,000 characters (l.81) | interface design moves agent results |
| Bevy editor prototypes and "editor questions" | reported: plans, not results | editor apart from the game; undo open |
| Unity, Unreal and Godot MCP servers | reported, unverified: search snippets only | agent control is arriving |
| Lightbown, *Designing the User Experience of Game Development Tools*, 2nd ed., [10.1201/9781003597780](https://doi.org/10.1201/9781003597780) | unread | the most relevant source found |

The home-still corpus held no paper on game-editor design (l.11), so the research calls itself a small synthesis of three solid sources, not a survey of how Unity, Unreal or Godot are built (l.21).

## How it fits

The research offered options rather than ideas; each is placed the same way.

| Option | Serves (`VISION.md` goal) | Strains | Lands in (`docs/ARCHITECTURE.md` layer) | Issues |
|---|---|---|---|---|
| 1. Measure the agent interface on a fixed set of editor tasks | 7, automation is bounded and observable | none | authoring: `dark_factory_mcp` | none |
| 2. Check how undo groups work | 2, one vocabulary: one undo for both authors | none | authoring: `bevy_dark_factory` | none; answered since by E-071 |
| 3. Acquire and read Lightbown's book | none: it is a reading, not a change | none | none | none |
| 4. Do not copy the big engines' tool counts | 2: the tools are the editor's own verbs | none | authoring: `dark_factory_mcp` | none |

```mermaid
flowchart LR
    O1["Option 1: measure the agent interface"] --> S1["no measurement recorded in docs/research"]
    O2["Option 2: check undo grouping"] --> S2["answered: E-071 and the undo-grouping research"]
    O3["Option 3: acquire Lightbown"] --> S3["in home-still's academic store, unread by any research"]
    O4["Option 4: do not copy tool counts"] --> S4["a caution; the 180-tool claim is unverified"]
```

*Where each option stands at the time of this guide; schematic.*

## Alternatives and what would decide them

- **Option 1, measure or keep guessing**: the research's own test is a small fixed set of editor tasks run by an agent against the current tools, which would show whether verbosity, tool count or missing guardrails hurt (l.73).
- **Option 2, who sets the fences**: decided since, by E-071's hand-back grouping and by the undo-grouping research, which also lists what that grouping still gets wrong.
- **Option 3, read Lightbown or not**: the book is now in home-still's academic store (`10.1201_9781003597780`), and reading it is the only thing that would say whether it changes any reading above.
- **Option 4, how many tools**: nothing in the research decides a number; the 180-tool figure is unverified and says nothing about quality (l.76).

## What is not yet true

- No paper on game-editor design was read, because the corpus held none (l.11).
- The engine claims of section 4 are unverified, and no engine's code or documentation was read (l.82-83).
- The research did not measure the Night Shift's interface, and no later document in `docs/research/` records a measurement of it.
- The comparison with the Dark Factory was not a fresh audit, but the research's earlier reading of the code (l.57).
- How the data files diff and merge was not checked (l.65).
- The image labelled CONCEPT is a picture of the Bevy community proposal on today's History, made by an image model from a real still; neither the Dark Factory nor the research plans it.
- Lightbown's book is in home-still's academic store but has not been read by any research.

## In three lines

- The Dark Factory follows the first two of Ousterhout's three parts of undo, and its parity test goes beyond every source the research found.
- What the research did not measure is the Night Shift's interface, the part SWE-agent's ablations say moves results.
- Still open: option 1, a small fixed set of editor tasks run by the Night Shift against today's tools.

# Changing the editor's own words, panels and look while it runs, and shipping the same files in a release — a guide

This guide explains [the research document](2026-12-04-dark-factory-editor-development-mode.md).
Status: proposals, not yet decided. The owner's plan of 2026-12-04 named all seven ideas, and this guide is for the owner's decision on them.

## What you are deciding

Should every part of the editor's own interface become files that an agent changes while the editor runs, with a release that carries the same files inside it and lets nothing change them?
The options:

- Leave it as it is: colours and sizes are files, and words, panels and timings stay in Rust.
- Make it all files, in seven steps (the plan).
- Go narrower: files only for panels that are tables of fields, and Rust for the rest.
- Wait for Bevy's own scene files, which have no loader yet.

The recommendation is the second option, because each of the others leaves a 55-second build between you and every word and panel.
How sure: reasoned, and the two largest risks are named below.
The one fact that would change it: a first test on two real panels. If one of them needs more than one hand-written part, choose the third option.

## The problem, in one scene

You open the Map workspace and look at the inspector on the left.
The heading says MAP SIZE (m), and you want it to say SIZE (m).
You have opened the history fold and want to see it stay open.
You ask the agent that works on the editor.
It finds the word in Rust, changes it, builds for about a minute and restarts the editor.
Your fold is shut, your camera and your selection are gone, and nothing tells you what else the change touched.

## Today's editor

The inspector is built in code, and so are the words in it.
In the first picture, box 1 is the heading you want to change, box 2 holds the rows above it, and box 3 is the fold you opened, which has to stay open after any change.

![A capture of the Map workspace's inspector with three numbered boxes: the heading MAP SIZE, the rows above it, and the history fold.](media/2026-12-04-dark-factory-editor-development-mode/today-map-inspector.png)

*The inspector as it is today. still, map courtyard*

What does change within a second today is colour and size, because those are in a style file the editor watches.
The editor reads that file from the folder it was built from, in every build, so a release on a developer's machine can read files a release should carry inside it.
The one question an agent can ask about how the interface is made is the style question in the second picture, and it answers only for the thing under your pointer.

![The top right corner of the editor with a small box saying STYLE: the pointer is not over the window.](media/2026-12-04-dark-factory-editor-development-mode/today-style-question.png)

*The style question, with no pointer over the window. still, map courtyard*

## Words you need

- **Chrome file**: any file the editor reads to draw or behave as its own interface, such as the style file, a words file or a panel file.
- **View**: a chrome file that lists a panel's widgets, their words and what they show.
- **Verb and source**: a verb is what a button does and a source is the data a panel shows. Both stay in Rust and a view only names them.
- **Development mode**: a build that reads chrome files from your checkout and redraws when one is saved.
- **Ratchet**: a test that lets a count of leftover hand-built pieces fall and never rise.

## The ideas

### The agent gets tools made for the editor's own interface

**What you would see.**
You point at MAP SIZE.
The agent asks the editor for the interface as a tree, one line for each node with the file and line that drew it.
It changes the word with a tool that reads the whole new file first and refuses a bad one, so the old picture stays on screen.

![A concept of the same inspector with a small tag beside the heading naming the word, its file and line, and that a change shows in about a second.](media/2026-12-04-dark-factory-editor-development-mode/concept-pick.png)

*A pick resolved to its word, file and line. concept, google/gemini-3-pro-image, not the editor*

```mermaid
flowchart LR
    A[You point at the heading] --> B[The editor names the word, the file and the line]
    B --> C[The agent changes the word through a tool that checks the file first]
    C -->|file is fine| D[The window redraws about a second later]
    C -->|file is refused| E[Nothing is written and the old picture stays]
```

*From a pointed heading to a changed window. schematic*

**What it costs.**
A tree that is cut says what it left out, and a refused change writes nothing and names the next call.
Most of the tree reads "built by hand" until the panels move to files, so its value comes late.

**How sure.**
Evidence: measured in studies for the shape (one agent scored 18.0% with its own editing interface and 10.3% without one) and reasoned for this editor. Balance: trade-off, because the agent can already edit files with its own tool and a check tool might be enough.

<sub>Sources: research heading I1; rows HC-06, HC-10, HC-11; `crates/dark_factory_mcp/src/main.rs`, `yaml_surgery.rs`; arXiv 2405.15793 and 2610.28601.</sub>

### A report reaches the open agent and the loop is timed

**What you would see.**
You press Cmd+D, point, type a note and send it.
A small card ticks off Sent, Picked up, First change written and Live, and a clock file records each tick.
If the editor has to restart, your workspace, camera and selection come back.

![A concept of the editor's lower right corner with a card titled Report 1 ticking four steps from sent to live.](media/2026-12-04-dark-factory-editor-development-mode/concept-delivery.png)

*The report's progress. concept, google/gemini-3-pro-image, not the editor*

**What it costs.**
A once-a-second check in the agent's extension, and a rule that a report written by a newer build stays readable by an older one.

**How sure.**
Evidence: reasoned, and one hour with a stub would measure the delay. Balance: net gain, small and off the critical path.

<sub>Sources: research heading I2; rows HC-12 to HC-15; `terminal_agent.rs`, `feedback.rs`; the 2026-12-03 research document.</sub>

### Development mode reads the files and a release carries them inside

**What you would see.**
A build you start with the development flag reads the chrome files from your checkout and redraws within about a second of a save.
A release has the same files compiled in and reads none from disk.

![A two-column table: today only colours and sizes are files, and with the idea words, panels, timings, defaults and icons are files too, while what a button does stays in Rust.](media/2026-12-04-dark-factory-editor-development-mode/where-things-live.svg)

*Where each part lives. schematic*

The editor finds a saved file by looking every second, so today it can take up to 1.1 seconds, and the plan sets a 100-millisecond look.

![Three bars on a time scale: a one-second look finds a file between 0.1 and 1.1 seconds after a save, a 100 millisecond look within about 0.23 seconds, and a tool that tells the editor itself, in the next frame.](media/2026-12-04-dark-factory-editor-development-mode/one-second-budget.svg)

*Finding the saved file. schematic*

**What it costs.**
A person's own style file and a project's stop working, because nobody but the developer restyles the editor.
The first row of this idea is the largest at the root of the series.

**How sure.**
Evidence: read in the code, and reasoned from Firefox's and Vite's builds. Balance: trade-off.

<sub>Sources: research heading I3; rows HC-04 to HC-06; `style.rs`, `settings.rs`, `project_index.rs`; Firefox jar manifests.</sub>

### A panel is a file, and a button names a verb written in Rust

**What you would see.**
The inspector becomes a view: a column of widgets, each with its words and what it shows.
Changing MAP SIZE to SIZE is a one-line edit and adding a row is four lines.
Your history fold stays open, because the engine carries it across the redraw by the widget's name.

```mermaid
flowchart LR
    A[A view file lists the widgets and their words] --> D[The inspector on screen]
    B[A Rust source gives the data the panel shows] --> D
    C[A Rust verb gives what a button does] --> D
    E[You save the view file] --> F[The inspector is redrawn and your open fold is kept]
```

*How the inspector would be made. schematic*

**What it costs.**
The code that decides what a panel shows stays in Rust as sources and verbs, and a canvas, the terminal grid and the code editor stay hand-built.
A first test on two real panels, the reload list and a Settings row, counts the hand-built parts before nineteen lanes start.

**How sure.**
Evidence: reasoned; an earlier measurement in this repository found 12.8 lines of Rust for each string a person reads, and 8 of 16 panels are tools or live. Balance: uncertain trade-off, and with the migration the riskiest idea.

<sub>Sources: research heading I4; rows HC-01 to HC-03 and HC-09; `docs/design/panel-authoring-format.md` (issue #488); Unity runtime binding, Qt, Dioxus.</sub>

### Every word and every delay becomes data

**What you would see.**
Each drawn string gets a name in a words file for its area, and each delay becomes a named number in the style file.
A file that is missing a word is refused, and a test fails for a word nothing draws.

```mermaid
flowchart LR
    A[The inspector asks for the word MAP SIZE by its name] --> B{Is the name in the words file?}
    B -->|yes| C[The word is drawn]
    B -->|no| D[The file is refused and the old inspector stays]
    E[A name that no panel asks for] --> F[A test fails]
```

*What happens to a word's name. schematic*

**What it costs.**
About a thousand names to invent, a rule for words that two areas draw, and plural forms.

**How sure.**
Evidence: reasoned. Balance: trade-off, because an agent can already search for a sentence and edit it.

<sub>Sources: research heading I5; rows HC-07, HC-08; Fluent, `i18n-tasks`, SEKE 2015.</sub>

### The move to views changes no picture, and a count proves it

**What you would see.**
Nothing on screen changes.
After each pair of areas moves, the director compares thirty pictures with the ones from before, and a count of hand-built pieces falls.

```mermaid
flowchart LR
    A[A batch of areas moves to view files] --> B[Thirty pictures are compared with the ones from before]
    B -->|identical| C[The count of hand-built pieces falls and the batch merges]
    B -->|different| D[The batch goes back to its lane]
```

*How one batch is judged. schematic*

**What it costs.**
About 1,280 pieces over 19 lanes, and a picture check that cannot see tab order or hit targets, so a list of targets is added.

**How sure.**
Evidence: seen running for the picture check (two runs matched on 28 of 30 pictures, and the other two differ only by a clock) and reasoned for the rest. Balance: uncertain trade-off.

<sub>Sources: research heading I6; rows HC-19 to HC-37; `tests/the_editor_keeps_its_raw_nodes_counted.rs`; the baseline stills of this run.</sub>

### Default layouts, icons, fonts and keys become files

**What you would see.**
The default dock layouts, the icon sheet, the fonts and the key list are read the same way as the rest.

```mermaid
flowchart LR
    A[Default layouts, icons, fonts and keys are files] --> B[The editor reads them like the rest]
    B --> C[A layout you customised is never changed by a new default]
```

*What changes for the defaults. schematic*

**What it costs.**
The lowest value for its risk, and a rule that a changed default must not touch a layout you customised. Cut this first if the series must shrink.

**How sure.**
Evidence: reasoned. Balance: uncertain trade-off.

<sub>Sources: research heading I7; rows HC-16 to HC-18; `keys.rs`, `workspace.rs`.</sub>

## How it fits

The ideas serve three goals of `VISION.md`.
Goal 2, one vocabulary for the person and the agent: a view's buttons name the same verbs the keymap runs.
Goal 5, every visible change ships a picture: here nothing visible changes.
Goal 1, every crate earns its place alone: the view engine lives in `bevy_gooey`, which is useful without the editor.
The work lands in three layers: the view engine in `bevy_gooey`, the editor crate, and the `dark_factory_mcp` server.

```mermaid
flowchart TD
    A[The view engine in gooey] --> D[The editor draws its first panel from a file]
    B[Development mode and the file table] --> C[Words and delays in files]
    B --> D
    C --> D
    D --> E[The tools: tree, pick and patch]
    D --> F[Nineteen areas move to files]
    B --> G[The report loop]
    F --> H[A test says no hand-built panel is left]
```

*The order the series runs in. schematic*

## Alternatives and what would decide them

- **Leave it as it is.** It costs nothing now and keeps the 55-second build between you and each word. It is the better choice if the first test on two panels shows that most panels need hand-written parts.
- **Files only for tables of fields.** This is what issue #488 recommended after measuring 16 panels. It is cheaper and safer, and it leaves words, timings and most panels in Rust. It is the better choice if the first test fails.
- **Wait for Bevy's scene files.** Bevy 0.19 and 0.20 have no loader for them, and their wiring is Rust closures. It is the better choice if Bevy ships a loader before the engine is built.
- **No patch tool.** The agent edits files with its own tool and a check tool tells it what was refused. It is the better choice if twenty edits done both ways show no difference in turns or failures.

## Open questions and what is not yet true

Everything in the ideas above is a proposal. None of it exists in the editor today, and no row has been built.

- The one-second claim is arithmetic on constants, not a measurement. The series times it.
- Whether the editor's panels need few enough hand-built parts is unknown until the first test.
- The critic corrected seven premises of the first drafts, among them an operating-system watcher that this editor does not have, a settings file that a stale development key would refuse whole, and a count rule that missed 105 layout calls.
- For you to answer: whether to cut the last idea first if the series must shrink, and whether the two-panel first test is the right gate before nineteen lanes start.
- The owner was asleep, so every checkpoint of the research command was filled by the director's own draft and is recorded as an assumed decision.

## Sources

| Finding | Number | Source | Label | Quotation |
|---|---|---|---|---|
| An agent did worse without an edit tool, and invalid edits are refused before they land | 18.0% default, 10.3% without the editor, 15.0% without linting | doi:10.48550/arxiv.2405.15793 | measured | "Invalid edits are discarded, and the agent is asked to try editing the file again." |
| A structured, file-level interface raised one model's success | 5.56% to 25.93% | doi:10.48550/arxiv.2610.28601 | measured | |
| Screenshots alone scored lowest | 5.26% | doi:10.48550/arxiv.2404.07972 | measured | "The setting that relies solely on screenshots exhibits the lowest performance, at only 5.26%, among all." |
| A tool plus the screen beat either alone, and tool coverage limited the tool-only runs | 75.12%, 70.65%, 53.23% | doi:10.48550/arxiv.2506.07672 | measured | |
| Silent fallback to a default text is the common localisation failure | about 32% of locale files landed more than six months late | doi:10.18293/seke2015-018 | measured | |
| A live update without a migration corrupts instances | 26 of 72 refactorings (36.11%) | doi:10.1016/j.future.2020.04.010 | measured | |
| A panel is mostly procedure | 12.8 lines of Rust per authored string; 8 of 16 panels are tools or live | `docs/design/panel-authoring-format.md` (issue #488) | measured | |
| A reload that rebuilds the interface loses state unless it is stored | none | Unity manual, UI Toolkit live reload | vendor claim | "Live reload recreates the entire UI. If you need to preserve state or values, store them so the window restores them after recreation." |
| A local build can read chrome files from the source tree while a package carries them inside | none | Firefox source docs, JAR manifests | vendor claim | "A plain entry is installed as a symlink to its source file, so an edit to the source file is live the next time Firefox starts, with no rebuild." |
| Bevy's scene files have no first-party loader in 0.19 | none | Bevy 0.19 release notes | vendor claim | "while **Bevy 0.19** technically supports scene assets, we aren't yet shipping a first-party `.bsn` asset loader." |
| Finding a saved file takes 0.1 to 1.1 s today | median 0.6 s | `crates/bevy_dark_factory/src/project_index.rs` constants | reasoned | |

Code locations are at `bevy_dark_factory` f07a676b (origin/main when the stills were taken) and `fleet/hcinteg` 982b8277 for the later checks: `style.rs:828-841`, `settings.rs:679-681` and `:879-889`, `project_index.rs`, `editor.sh:87`, `tools/loop/hooks/pre-push:29`.
The stills were taken on mac_air (MacBook Air M5, macOS 26.4.1) from the running editor in the Classic layout, scratch home, project `games/sample`, map `courtyard`, with `blueprint_capture_still` on 2026-12-05 between 04:38 and 04:42 UTC.
The four concept calls cost $0.56 in total, two of them for images that were replaced: one changed the editor's colours, and one misspelled words of the real interface.

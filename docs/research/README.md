# Research

The *because* behind a design: the papers, the measurements, the alternatives that were rejected. Deliberately separate from [`../ARCHITECTURE.md`](../ARCHITECTURE.md) and [`../STYLE.md`](../STYLE.md), which state what we do — a reader who wants the decision, not the argument, only has to read those.

## What belongs here

| Kind | An example of the question it settles |
|---|---|
| **A cited source** | a paper that changes a rule: the README rules in [`DOCUMENTATION.md`](../../DOCUMENTATION.md) each name the study behind them |
| **A measurement** | "150 test binaries took 61 minutes; one took 132 seconds" — and the commands that produced both numbers |
| **A decision record** | the options, what each cost, which was chosen, and what would make us revisit it |
| **A post-mortem** | what went wrong, the evidence, and the rule that prevents it |

A document here that ends without a decision is a note, not research — say so at the top, and say when it will be decided.

## The shape of a research document

1. **The question**, in one sentence.
2. **What is measured and what is reasoned**, kept apart. Numbers name their source: a command, a test, a bench, a citation. A claim that was not measured says so.
3. **The alternatives**, and what each would cost.
4. **The decision**, or an explicit "undecided" with the date it is needed by.
5. **The date and the commit** it was written at, so a later reader knows what it was true of.

## Naming

`<date>-<topic>.md`, e.g. `2026-11-02-engine-free-crate-names.md`. A topic that is revisited gets a new file with a new date that links the old one — the old file is not rewritten, because a record of what was believed is the thing worth keeping.

## How research is run

`/dark-inc-feature-research [--quick|--deep|--exhaustive] <subject | S-nnn>` researches one subject for the Dark Factory with the home-still corpus and the open web, and invents design ideas from it: it writes a findings-and-proposals document here and saves a cited synthesis in home-still.
`/dark-inc-feature-backlog <doc>` adopts that document's recommended ideas: it files them as issues in the repositories that own the work, appends a `## Decision` to the document, updates `docs/EDITOR-DESIGN.md` (made on the first adoption) and the reference documents, and fixes the guidance they make stale across the family.
The research command also writes an explanatory guide beside each document, `<stem>.guide.md` with its figures in `media/<stem>/`: what the decision is, why, and where it fits, for a reader who did not run the research; `/dark-inc-feature-research --guide <doc>` writes one for a document that has none, following the skill [`dark-inc-research-guide`](../../.omp/skills/dark-inc-research-guide/SKILL.md).
Both commands live in [`.omp/commands/`](../../.omp/commands/), run from `~/dark-incorporated/.github`, and deliver through a worktree and a pull request.
The owner's seed ideas live in [`ideas.md`](ideas.md).

## Papers already relied on

These are cited by [`DOCUMENTATION.md`](../../DOCUMENTATION.md), and a new claim about how people read or trust a repository should extend that list rather than repeat it:

- Prana et al. 2019, *Categorizing the Content of GitHub README Files* — [10.1007/s10664-018-9660-3](https://doi.org/10.1007/s10664-018-9660-3)
- Venigalla & Chimalakonda 2022, *Readme Content and Project Popularity* — [arXiv 2206.10772](https://arxiv.org/abs/2206.10772)
- Lee 2018, *Ten simple rules for documenting scientific software* — [10.1371/journal.pcbi.1006561](https://doi.org/10.1371/journal.pcbi.1006561)
- Tan, Wagner & Treude 2023, *Detecting outdated code element references in documentation* — [10.1007/s10664-023-10397-6](https://doi.org/10.1007/s10664-023-10397-6)
- Chatlatanagulchai et al. 2026, *Agent READMEs* — [10.1145/3840295](https://doi.org/10.1145/3840295)
- Gloaguen et al. 2026, *Evaluating AGENTS.md* — [arXiv 2602.11988](https://arxiv.org/abs/2602.11988)

## Documents

- [`ideas.md`](ideas.md): the owner's seed ideas, and which research and issues each led to.
- [`2026-11-02-python-scripting.md`](2026-11-02-python-scripting.md): can the Coven script its crates in Python (Monty, RustPython, PyO3) without losing performance or determinism? **Shelved**: measured, but no concrete need yet. Harness in [`2026-11-02-python-scripting-spike/`](2026-11-02-python-scripting-spike/).
- [`2026-11-02-game-editor-best-practices.md`](2026-11-02-game-editor-best-practices.md): what the little published guidance on game editors and agent interfaces says, compared with the Cauldron. **Findings only**; the home-still corpus has almost nothing on editors; [guide](2026-11-02-game-editor-best-practices.guide.md).
- [`2026-11-28-undo-grouping-for-agent-edits.md`](2026-11-28-undo-grouping-for-agent-edits.md): when the Night Shift makes a multi-step change to a blueprint a person is also editing, what should one undo take back, whose edits may it reach, and what must the person see? **Findings and proposals**; 6 ideas, 6 recommended; [guide](2026-11-28-undo-grouping-for-agent-edits.guide.md).
- [`2026-11-28-point-and-note-agentic-editor-ui.md`](2026-11-28-point-and-note-agentic-editor-ui.md): how should the Dark Factory let a person point at anything on screen, leave a note, and have the Night Shift do that note on that thing, while the editor's chrome recedes and the loop between person and agent stays fast? **Findings and proposals**; 8 ideas, 5 recommended; [guide](2026-11-28-point-and-note-agentic-editor-ui.guide.md).
- [`2026-11-29-diminutive-ui-design-in-game-editor.md`](2026-11-29-diminutive-ui-design-in-game-editor.md): how small and how hidden the Dark Factory's chrome can be while the person stays fast, still finds what exists, and keeps track of the Night Shift. **Findings and proposals**; 10 ideas, 7 recommended; [guide](2026-11-29-diminutive-ui-design-in-game-editor.guide.md).
- [`2026-12-03-live-agent-session-shortest-edit-loop.md`](2026-12-03-live-agent-session-shortest-edit-loop.md): how should a live agent session, omp or another, be tied into the running Dark Factory so that a person who points at something and sends a note sees the change land in the shortest time and stays in control? **Findings and proposals**; 11 ideas, 11 recommended; [guide](2026-12-03-live-agent-session-shortest-edit-loop.guide.md).
- [`2026-12-04-dark-factory-editor-development-mode.md`](2026-12-04-dark-factory-editor-development-mode.md): how should the Dark Factory editor's own interface (look, panels, words, timings, defaults and assets) become data that an agent changes through `dark_factory_mcp` about a second after it is written, in a development-only build, while a release compiles the same files in? **Findings and proposals**; 7 ideas, 7 recommended; [guide](2026-12-04-dark-factory-editor-development-mode.guide.md).

## Already open, and needing a document here

Two questions the family currently answers by living with an inconsistency. Each deserves a file:

- **Do engine-free crates keep the `bevy_` prefix?** Four crates say yes (`bevy_grimoire_rng`, `_solver`, `_snip`, `bevy_oracle`), `isomesh` says no. Renaming is a breaking change to published crates and to `bevy_society`'s dependency.
- **Which `bevy_devshot` is the real one?** The workspace copy is unpublished and the standalone repository exists; crates.io reserves the name once.

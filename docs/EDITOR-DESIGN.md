# How the Dark Factory is designed

The Dark Factory's design rules, each stated as it holds once shipped, with the research behind it and the issues that make it true.

A rule that ends **Not yet true.** is adopted but not shipped; its issues say what is missing.
When an issue ships, its pull request removes that line or narrows it.

## A note lives at the thing it is about

A note shows as a pill at its anchor, with a glyph for its state, and its card opens there.
The card holds the note's text, the Night Shift's assumptions and question, Yes and No, before and after, Keep, Undo this note, and Stop while the note is held.
The card is non-modal and pinnable, F6 reaches it, and Zen mode keeps it.
The Inspector's notes list is the index of the cards: a row frames the anchor and opens its card, through the same command.
Research: [I1](research/2026-11-28-point-and-note-agentic-editor-ui.md#i1-the-note-lives-at-the-object-a-pill-a-card-and-a-per-note-stop).
Issues: [#708](https://github.com/dark-incorporated/bevy_dark_factory/issues/708).
**Not yet true.**

## A note's work is the editor's record, and it stops and undoes as one

Every write the Night Shift makes under a note carries that note's id in the operation log, and a note's operations are those lines, not a list the Night Shift reports.
Undo this note takes all of them back in one step, whatever they touched.
Stop ends the work under one note and leaves what was done for review; pausing agent writes stays the project-wide switch.
Research: [I1](research/2026-11-28-point-and-note-agentic-editor-ui.md#i1-the-note-lives-at-the-object-a-pill-a-card-and-a-per-note-stop), and [undo grouping for agent edits](research/2026-11-28-undo-grouping-for-agent-edits.md).
Issues: [#703](https://github.com/dark-incorporated/bevy_dark_factory/issues/703), [#704](https://github.com/dark-incorporated/bevy_dark_factory/issues/704), [#707](https://github.com/dark-incorporated/bevy_dark_factory/issues/707).
**Not yet true.**

## One gesture points, and each thing pointed at has a role

A note starts from the select tool, with no Note tool to arm: a modifier-click on a piece, a cell or a row that shows one, a drag for a region, Shift for more.
Each anchor is a thing to change or a thing to match, and the Night Shift never writes a thing to match.
A snip is a note's region with its picture.
A report about the editor itself stays a report and starts no Night Shift work ([fix loop](fix-loop.md)).
Research: [I2](research/2026-11-28-point-and-note-agentic-editor-ui.md#i2-one-pointer-for-notes-typed-anchors-with-a-change-or-like-role).
Issues: [#705](https://github.com/dark-incorporated/bevy_dark_factory/issues/705), [#709](https://github.com/dark-incorporated/bevy_dark_factory/issues/709), [#710](https://github.com/dark-incorporated/bevy_dark_factory/issues/710).
**Not yet true.**

## The fence is what the person pointed at, measured on the effect

While the Night Shift holds a note, every write it makes is checked against the note's Change anchors and their reach, by what the write actually changes: pieces, terrain, carves and files.
Only the person widens a note; the Night Shift asks, naming what it needs.
The Night Shift may declare at claim what it means to touch, and the card shows declared against touched.
Research: [I3](research/2026-11-28-point-and-note-agentic-editor-ui.md#i3-the-fence-is-mandatory-measured-and-widened-only-by-the-person).
Issues: [#706](https://github.com/dark-incorporated/bevy_dark_factory/issues/706), [#711](https://github.com/dark-incorporated/bevy_dark_factory/issues/711), [#713](https://github.com/dark-incorporated/bevy_dark_factory/issues/713), [#714](https://github.com/dark-incorporated/bevy_dark_factory/issues/714).
**Not yet true.**

## The Night Shift starts from a bounded brief

A claimed note comes with a brief of bounded size: each anchor in full with its last author, what is near, counts of what is far, one sentence restating the request and its roles, and a picture taken at claim.
The brief is built when the note is claimed and is never stored.
Research: [I4](research/2026-11-28-point-and-note-agentic-editor-ui.md#i4-the-editor-hands-the-night-shift-a-bounded-brief-at-claim).
Issues: [#715](https://github.com/dark-incorporated/bevy_dark_factory/issues/715).
**Not yet true.**

## Every change can be found from the thing it changed

An object's history is one query of the operation log by footprint, and the person's history strip and the Night Shift's `blueprint_read_oplog` ask the same query.
Each row names who made the change and the note that caused it, and can be undone alone.
Research: [I5](research/2026-11-28-point-and-note-agentic-editor-ui.md#i5-each-objects-own-history-for-the-person-and-the-night-shift).
Issues: [#712](https://github.com/dark-incorporated/bevy_dark_factory/issues/712), [#716](https://github.com/dark-incorporated/bevy_dark_factory/issues/716).
**Not yet true.**

## A question from the Night Shift waits for a break, and Undo is never one key away

A hand-back is asked when the person's gesture ends, not the moment the Night Shift calls for it.
It is asked in the answer block only when that block is visible, and in the modal otherwise.
`Y` never answers it: its Undo is a button, never a single key.
Research: [I1](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i1-asks-wait-for-a-break-the-hand-back-is-held-until-the-persons-gesture-ends).
Issues: [#719](https://github.com/dark-incorporated/bevy_dark_factory/issues/719), [#720](https://github.com/dark-incorporated/bevy_dark_factory/issues/720).
**Not yet true.**

## In Look, one cue speaks for the Night Shift

The look chip says what changed since the person looked, what the Night Shift asks, and what was refused while writes were paused.
It shows one of the three at a time, and at rest it is not drawn.
Research: [I3](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i3-one-night-shift-cue-in-look-the-look-chip-blank-at-rest-with-asking-and-refused) and [I7](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i7-since-you-looked-a-watermark-replaces-the-look-chips-volatile-queue).
Issues: [#723](https://github.com/dark-incorporated/bevy_dark_factory/issues/723), [#724](https://github.com/dark-incorporated/bevy_dark_factory/issues/724).
**Not yet true.**

## The Night Shift reads a bounded editor

The state says whether the Night Shift's writes are paused and how many were refused.
The operation index is compact, and parameters come from one operation's help.
The operations that fit what the person pointed at come with the note.
Research: SWE-agent (10.48550/arXiv.2405.15793), RAG-MCP (10.48550/arXiv.2505.03275) and the MCP metadata study (10.48550/arXiv.2610.14334), all in home-still.
Issues: [#721](https://github.com/dark-incorporated/bevy_dark_factory/issues/721), [#722](https://github.com/dark-incorporated/bevy_dark_factory/issues/722), [#725](https://github.com/dark-incorporated/bevy_dark_factory/issues/725).
**Not yet true.**

## The chrome is measured, not assumed

A target is 24 px, or spaced as WCAG SC 2.5.8 allows, or named in the owner's allow-list.
The art's share is reported net of what floats over it, and the floors hold at every window size.
Floating chips stay legible over bright and dark art.
Research: [I2](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i2-a-target-audit-of-the-rendered-layout-with-an-allow-list-the-owner-writes), [I4](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i4-art-share-net-of-overlays-and-one-sweep-over-window-sizes) and [I6](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i6-legibility-over-the-art-for-every-floating-chip).
Issues: [#726](https://github.com/dark-incorporated/bevy_dark_factory/issues/726), [#727](https://github.com/dark-incorporated/bevy_dark_factory/issues/727), [#728](https://github.com/dark-incorporated/bevy_dark_factory/issues/728).
**Not yet true.**

## The person's arrangement is the person's

A layout is saved by name and swapped back in one command.
A project's layout never overrides the person's.
Research: [I5](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i5-arrangements-named-layouts-with-one-swap-back-slot-and-the-persons-layout-first).
Issues: [#729](https://github.com/dark-incorporated/bevy_dark_factory/issues/729).
**Not yet true.**

## The editor's own interface is data, hot in development mode and compiled into a release

The editor's look, panels, words, timings, icons, fonts, default layouts and default keys are files in its source, and a panel is a view file whose widgets, bindings and verbs are checked before anything is drawn.
A build with the `editor_dev` feature reads those files from its source checkout and shows a saved change in about a second.
A release compiles the same files in and reads none from disk, so it draws what development drew.
A file that its reader refuses stays out, with the line and the reason, and the last good one stays on screen.
Research: [I3](research/2026-12-04-dark-factory-editor-development-mode.md#i3-development-mode-and-the-chrome-file-table-one-reader-two-byte-sources-one-cfg), [I4](research/2026-12-04-dark-factory-editor-development-mode.md#i4-views-with-bindings-and-verbs-a-panel-is-a-yaml-tree-the-wiring-is-data-the-verbs-are-rust), [I5](research/2026-12-04-dark-factory-editor-development-mode.md#i5-words-and-timings-as-data-every-drawn-string-is-a-key-every-perceptible-delay-is-a-number), [I6](research/2026-12-04-dark-factory-editor-development-mode.md#i6-the-pixel-identical-migration-held-by-a-ratchet) and [I7](research/2026-12-04-dark-factory-editor-development-mode.md#i7-defaults-assets-and-keys-as-data).
Issues: [bevy_gooey#134](https://github.com/dark-incorporated/bevy_gooey/issues/134), [bevy_gooey#135](https://github.com/dark-incorporated/bevy_gooey/issues/135), [bevy_gooey#136](https://github.com/dark-incorporated/bevy_gooey/issues/136), [#771](https://github.com/dark-incorporated/bevy_dark_factory/issues/771), [#774](https://github.com/dark-incorporated/bevy_dark_factory/issues/774), [#775](https://github.com/dark-incorporated/bevy_dark_factory/issues/775), [#776](https://github.com/dark-incorporated/bevy_dark_factory/issues/776), [#783](https://github.com/dark-incorporated/bevy_dark_factory/issues/783), [#784](https://github.com/dark-incorporated/bevy_dark_factory/issues/784), [#785](https://github.com/dark-incorporated/bevy_dark_factory/issues/785) and [#786](https://github.com/dark-incorporated/bevy_dark_factory/issues/786) to [#804](https://github.com/dark-incorporated/bevy_dark_factory/issues/804) (the migration rows, one per area of the editor).
**Not yet true.**

## A person and a game project never restyle or restructure the editor

A person's settings choose a theme, the text and interface size, the key overrides, dock layouts and arrangements.
A project's `editor.yaml` stays a settings layer.
No file in a person's configuration directory or a project's assets changes how the editor looks or how its panels are built, and the editor reads no such file.
Research: [I3](research/2026-12-04-dark-factory-editor-development-mode.md#i3-development-mode-and-the-chrome-file-table-one-reader-two-byte-sources-one-cfg).
Issues: [#771](https://github.com/dark-incorporated/bevy_dark_factory/issues/771), [#772](https://github.com/dark-incorporated/bevy_dark_factory/issues/772).
**Not yet true.**

## The editor-dev agent reads and changes the chrome through the editor_* tools, and a change shows within a second

The `editor_*` tools exist only on the editor-dev surface, and a project agent never sees them.
A tree read stays under the client's output ceiling and says what it cut, an inspect answers every source of a pick (view, file, line, rule, word and route), and a patch is read by the file kind's own reader before anything is written.
A refused patch names the next call to make, and an undo is guarded by the value the patch wrote.
Research: [I1](research/2026-12-04-dark-factory-editor-development-mode.md#i1-the-editor_-tools-a-bounded-tree-an-inspector-that-lists-every-source-a-checked-patch-with-undo) and [I3](research/2026-12-04-dark-factory-editor-development-mode.md#i3-development-mode-and-the-chrome-file-table-one-reader-two-byte-sources-one-cfg).
Issues: [#773](https://github.com/dark-incorporated/bevy_dark_factory/issues/773), [#777](https://github.com/dark-incorporated/bevy_dark_factory/issues/777), [#778](https://github.com/dark-incorporated/bevy_dark_factory/issues/778).
**Not yet true.**

## A report about the editor reaches the agent working on the editor without a typed command

A Cmd+D report records what drew the thing pointed at (view, path, file, line, rule, word and route), and the editor delivers it into the open editor-dev agent.
The editor clocks the loop from a report to the person's verdict, and a relaunch restores the workspace, camera and selection.
Research: [I2](research/2026-12-04-dark-factory-editor-development-mode.md#i2-the-report-loop-a-pick-records-what-drew-it-the-report-reaches-the-open-agent-and-the-loop-is-clocked).
Issues: [#779](https://github.com/dark-incorporated/bevy_dark_factory/issues/779), [#780](https://github.com/dark-incorporated/bevy_dark_factory/issues/780), [#781](https://github.com/dark-incorporated/bevy_dark_factory/issues/781), [#782](https://github.com/dark-incorporated/bevy_dark_factory/issues/782).
**Not yet true.**

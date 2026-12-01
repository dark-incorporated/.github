# How the Dark Factory is designed

The Dark Factory's design rules, each stated as it holds once shipped, with the research behind it and the issues that make it true.

A rule that ends **Not yet true.** is adopted but not shipped; its issues say what is missing.
When an issue ships, its pull request removes that line or narrows it. The rules adopted on 2026-11-28 to 2026-11-30 shipped in release 0.8.9 (2026-12-01), and their lines are gone; the rules adopted on 2026-12-01 are at the end.

## A note lives at the thing it is about

A note shows as a pill at its anchor, with a glyph for its state, and its card opens there.
The card holds the note's text, the Night Shift's assumptions and question, Yes and No, before and after, Keep, Undo this note, and Stop while the note is held.
The card is non-modal and pinnable, F6 reaches it, and Zen mode keeps it.
The Inspector's notes list is the index of the cards: a row frames the anchor and opens its card, through the same command.
Research: [I1](research/2026-11-28-point-and-note-agentic-editor-ui.md#i1-the-note-lives-at-the-object-a-pill-a-card-and-a-per-note-stop).
Issues: [#708](https://github.com/dark-incorporated/bevy_dark_factory/issues/708).

## A note's work is the editor's record, and it stops and undoes as one

Every write the Night Shift makes under a note carries that note's id in the operation log, and a note's operations are those lines, not a list the Night Shift reports.
Undo this note takes all of them back in one step, whatever they touched.
Stop ends the work under one note and leaves what was done for review; pausing agent writes stays the project-wide switch.
Research: [I1](research/2026-11-28-point-and-note-agentic-editor-ui.md#i1-the-note-lives-at-the-object-a-pill-a-card-and-a-per-note-stop), and [undo grouping for agent edits](research/2026-11-28-undo-grouping-for-agent-edits.md).
Issues: [#703](https://github.com/dark-incorporated/bevy_dark_factory/issues/703), [#704](https://github.com/dark-incorporated/bevy_dark_factory/issues/704), [#707](https://github.com/dark-incorporated/bevy_dark_factory/issues/707).

## One gesture points, and each thing pointed at has a role

A note starts from the select tool, with no Note tool to arm: a modifier-click on a piece, a cell or a row that shows one, a drag for a region, Shift for more.
Each anchor is a thing to change or a thing to match, and the Night Shift never writes a thing to match.
A snip is a note's region with its picture.
A report about the editor itself stays a report and starts no Night Shift work ([fix loop](fix-loop.md)).
A library (Kit) piece can be pointed at too, as a Change or a Like anchor; until [#732](https://github.com/dark-incorporated/bevy_dark_factory/issues/732) ships, a pick on a Kit row does nothing.
Research: [I2](research/2026-11-28-point-and-note-agentic-editor-ui.md#i2-one-pointer-for-notes-typed-anchors-with-a-change-or-like-role).
Issues: [#705](https://github.com/dark-incorporated/bevy_dark_factory/issues/705), [#709](https://github.com/dark-incorporated/bevy_dark_factory/issues/709), [#710](https://github.com/dark-incorporated/bevy_dark_factory/issues/710).

## The fence is what the person pointed at, measured on the effect

While the Night Shift holds a note, every write it makes is checked against the note's Change anchors and their reach, by what the write actually changes: pieces, terrain, carves and files.
Only the person widens a note; the Night Shift asks, naming what it needs.
The Night Shift may declare at claim what it means to touch, and the card shows declared against touched.
Research: [I3](research/2026-11-28-point-and-note-agentic-editor-ui.md#i3-the-fence-is-mandatory-measured-and-widened-only-by-the-person).
Issues: [#706](https://github.com/dark-incorporated/bevy_dark_factory/issues/706), [#711](https://github.com/dark-incorporated/bevy_dark_factory/issues/711), [#713](https://github.com/dark-incorporated/bevy_dark_factory/issues/713), [#714](https://github.com/dark-incorporated/bevy_dark_factory/issues/714).

## The Night Shift starts from a bounded brief

A claimed note comes with a brief of bounded size: each anchor in full with its last author, what is near, counts of what is far, one sentence restating the request and its roles, and a picture taken at claim.
The brief is built when the note is claimed and is never stored.
Research: [I4](research/2026-11-28-point-and-note-agentic-editor-ui.md#i4-the-editor-hands-the-night-shift-a-bounded-brief-at-claim).
Issues: [#715](https://github.com/dark-incorporated/bevy_dark_factory/issues/715).

## Every change can be found from the thing it changed

An object's history is one query of the operation log by footprint, and the person's history strip and the Night Shift's `blueprint_read_oplog` ask the same query.
Each row names who made the change and the note that caused it, and can be undone alone.
Research: [I5](research/2026-11-28-point-and-note-agentic-editor-ui.md#i5-each-objects-own-history-for-the-person-and-the-night-shift).
Issues: [#712](https://github.com/dark-incorporated/bevy_dark_factory/issues/712), [#716](https://github.com/dark-incorporated/bevy_dark_factory/issues/716).

## A question from the Night Shift waits for a break, and Undo is never one key away

A hand-back is asked when the person's gesture ends, not the moment the Night Shift calls for it.
It is asked in the answer block only when that block is visible, and in the modal otherwise.
`Y` never answers it: its Undo is a button, never a single key.
Research: [I1](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i1-asks-wait-for-a-break-the-hand-back-is-held-until-the-persons-gesture-ends).
Issues: [#719](https://github.com/dark-incorporated/bevy_dark_factory/issues/719), [#720](https://github.com/dark-incorporated/bevy_dark_factory/issues/720).

## In Look, one cue speaks for the Night Shift

The look chip says what changed since the person looked, what the Night Shift asks, and what was refused while writes were paused.
It shows one of the three at a time, and at rest it is not drawn.
Research: [I3](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i3-one-night-shift-cue-in-look-the-look-chip-blank-at-rest-with-asking-and-refused) and [I7](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i7-since-you-looked-a-watermark-replaces-the-look-chips-volatile-queue).
Issues: [#723](https://github.com/dark-incorporated/bevy_dark_factory/issues/723), [#724](https://github.com/dark-incorporated/bevy_dark_factory/issues/724).

## The Night Shift reads a bounded editor

The state says whether the Night Shift's writes are paused and how many were refused.
The operation index is compact, and parameters come from one operation's help.
The operations that fit what the person pointed at come with the note.
Research: SWE-agent (10.48550/arXiv.2405.15793), RAG-MCP (10.48550/arXiv.2505.03275) and the MCP metadata study (10.48550/arXiv.2610.14334), all in home-still.
Issues: [#721](https://github.com/dark-incorporated/bevy_dark_factory/issues/721), [#722](https://github.com/dark-incorporated/bevy_dark_factory/issues/722), [#725](https://github.com/dark-incorporated/bevy_dark_factory/issues/725).

## The chrome is measured, not assumed

A target is 24 px, or spaced as WCAG SC 2.5.8 allows, or named in the owner's allow-list.
The art's share is reported net of what floats over it, and the floors hold at every window size.
Floating chips stay legible over bright and dark art.
Until they ship: the window sweep names four 1024x640 cells it does not yet pay ([#733](https://github.com/dark-incorporated/bevy_dark_factory/issues/733)), and the allow-list still holds the controls the first audit found at 23 px, which the skin's 24 px control height removes ([#731](https://github.com/dark-incorporated/bevy_dark_factory/issues/731)).
Research: [I2](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i2-a-target-audit-of-the-rendered-layout-with-an-allow-list-the-owner-writes), [I4](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i4-art-share-net-of-overlays-and-one-sweep-over-window-sizes) and [I6](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i6-legibility-over-the-art-for-every-floating-chip).
Issues: [#726](https://github.com/dark-incorporated/bevy_dark_factory/issues/726), [#727](https://github.com/dark-incorporated/bevy_dark_factory/issues/727), [#728](https://github.com/dark-incorporated/bevy_dark_factory/issues/728).

## The person's arrangement is the person's

A layout is saved by name and swapped back in one command.
A project's layout never overrides the person's.
Research: [I5](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i5-arrangements-named-layouts-with-one-swap-back-slot-and-the-persons-layout-first).
Issues: [#729](https://github.com/dark-incorporated/bevy_dark_factory/issues/729).

## An undo is refused only by a change that overlaps it

Every operation declares the footprint of what it changes, and an undo is refused only when a later change's footprint overlaps the one being undone.
The refusal names every blocker, who made it and what it touched; a person's nudge of a far lamp never blocks undoing an agent's fence.
An operation that declares no footprint does not compile: there is no default that means the whole map.
Research: [I5](research/2026-11-28-undo-grouping-for-agent-edits.md#i5-footprint-derived-from-the-recorded-line).
Issues: [#737](https://github.com/dark-incorporated/bevy_dark_factory/issues/737).
**Not yet true.**

## A turn opens into its steps, and a step undoes alone

An agent's turn is one row in the history that opens to its plan steps and their operations, with the person's own edits made during the turn shown in place.
A step's status is read from the log and never written back to the plan.
Undo step takes exactly that step's changes, or shows the blockers; a jump into a turn first shows everything it would undo, the person's edits included.
Research: [I3](research/2026-11-28-undo-grouping-for-agent-edits.md#i3-open-the-turn-in-the-history-panel-and-the-hand-back-card).
Issues: [#739](https://github.com/dark-incorporated/bevy_dark_factory/issues/739), [#743](https://github.com/dark-incorporated/bevy_dark_factory/issues/743).
**Not yet true.**

## The Night Shift is told what a person took back, and asks before taking a person's edit

The state lists which of the agent's changes a person undid, and a presented hand-back leaves those off its card and names them.
The agent may not undo a person's edit without an answered ask, and an agent's `edit.undo` goes through the same rule.
Research: [I4](research/2026-11-28-undo-grouping-for-agent-edits.md#i4-standing-the-agent-sees-which-of-its-changes-a-person-took-back) and [I6](research/2026-11-28-undo-grouping-for-agent-edits.md#i6-undo_ask-the-agent-asks-before-taking-a-persons-edit).
Issues: [#738](https://github.com/dark-incorporated/bevy_dark_factory/issues/738), [#744](https://github.com/dark-incorporated/bevy_dark_factory/issues/744).
**Not yet true.**

## A card at the piece says what the verbs will move

After a short dwell on a piece, a card under the piece names it, its place in the stack and the keys of the verbs that act on it.
It is the note card's own component, anchored to the piece's box, and the Inspector's under-cursor row stays.
Research: [I8](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i8-a-dwell-card-at-the-piece-which-one-the-verbs-will-move-and-their-keys).
Issues: [#740](https://github.com/dark-incorporated/bevy_dark_factory/issues/740).
**Not yet true.**

## A transient overlay appears in the first frame after its cause

The Look cue, the jobs band's item, a note's pill and card, and the toast layer are each in the first frame after what causes them, inside a budget of 41 ms at the capture's frame rate, and a test fails when one lands late.
Research: [I9](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i9-reveal-latency-in-milliseconds-for-transient-overlays).
Issues: [#741](https://github.com/dark-incorporated/bevy_dark_factory/issues/741).
**Not yet true.**

## A view the Night Shift changed is a lease

When the Night Shift hides a surface or cuts a section, the editor records what it replaced, and the one Look cue says the view was changed.
One press puts back only the values the person has not changed since.
A hidden-surface lease ends on a workspace change and a section-cut lease with the session, and a Zen the Night Shift turned on says so.
Research: [I10](research/2026-11-29-diminutive-ui-design-in-game-editor.md#i10-a-view-the-night-shift-changed-is-a-lease).
Issues: [#742](https://github.com/dark-incorporated/bevy_dark_factory/issues/742).
**Not yet true.**

## A vague note gets candidates, and leaving it as it is is one of them

A note's question can carry up to three candidate operation lists, previewed without writing anything, with "leave as is" as candidate zero.
A pick commits that list as one undo step, and only operations that declare their footprint can be candidates.
Research: [I8](research/2026-11-28-point-and-note-agentic-editor-ui.md#i8-candidates-at-the-object-with-leave-as-is-as-candidate-zero).
Issues: [#745](https://github.com/dark-incorporated/bevy_dark_factory/issues/745).
**Not yet true.**

## A family crate's settings draw themselves

The editor's panel for a family crate draws that crate's own reflected settings types, with the ranges the crate put on them, and keeps no hand-written mirror of their fields; a field the crate adds shows with no change to the editor.
Research: none; this is the family's "configure, don't fork" rule (goal 1 of [`VISION.md`](../VISION.md)).
Issues: [bevy_elements#57](https://github.com/dark-incorporated/bevy_elements/issues/57) and [#746](https://github.com/dark-incorporated/bevy_dark_factory/issues/746).
**Not yet true.**

## The shell has three scopes, and each says what it keeps

Work shows every region.
The bands scope folds the menu bar, the chrome bar, the status band and the toolbar and leaves both docks as they were.
Look folds everything but the Art chip, the compass, the Night Shift cue, the toasts, the notes' pills and cards and a dwell card, and it names the workspace you are in with a 24 px mark that carries its chord.
Cmd+B folds the left panel and Cmd+J cycles the terminal; one list in the code and in `docs/guide/keys.md` says what each scope folds and keeps.
The bands scope is one fixed chord and one command, the same verb for an agent through `run_command`.
Research: [I6](research/2026-12-01-viewport-first-editor-shell.md#i6-a-lighter-scope-between-work-and-look-fold-the-bands) and [I4](research/2026-12-01-viewport-first-editor-shell.md#i4-look-names-the-workspace-you-are-in).
Issues: [#747](https://github.com/dark-incorporated/bevy_dark_factory/issues/747), [#749](https://github.com/dark-incorporated/bevy_dark_factory/issues/749).
**Not yet true.**

## A committed shell press lands in its own frame

A press on the Look chord or the Art chip puts the whole shell back in the frame of the press, and the Art share reads its Work number at once.
A drag on the divider, the peek under the pointer and Cmd+B keep their glide.
Research: [I3](research/2026-12-01-viewport-first-editor-shell.md#i3-the-way-back-from-look-is-one-frame).
Issues: [#748](https://github.com/dark-incorporated/bevy_dark_factory/issues/748).
**Not yet true.**

## A picture says which shell it was taken in

The editor's state names its scope, what is folded and what is drawn over the room.
Every still the editor writes for the Night Shift carries a 22 px caption with the same words, added to the file and never to the screen.
Research: [I9](research/2026-12-01-viewport-first-editor-shell.md#i9-the-shells-state-is-readable-by-the-agent-and-written-on-every-still).
Issues: [#750](https://github.com/dark-incorporated/bevy_dark_factory/issues/750).
**Not yet true.**

## What the Night Shift changed is marked where it stands, and so is what it holds

A piece the Night Shift changed that you have not looked at carries a thin mark at its foot until you edit it or look at it.
A note the Night Shift holds rings the pieces it declared it will write and names who holds it.
Neither adds to the window's layout, and the editor's state lists the marked pieces.
Research: [I1](research/2026-12-01-viewport-first-editor-shell.md#i1-a-mark-on-every-piece-the-night-shift-changed-that-you-have-not-looked-at) and [I2](research/2026-12-01-viewport-first-editor-shell.md#i2-a-ring-on-what-a-held-note-declares-it-will-write-and-who-holds-it).
Issues: [#752](https://github.com/dark-incorporated/bevy_dark_factory/issues/752), [#753](https://github.com/dark-incorporated/bevy_dark_factory/issues/753).
**Not yet true.**

## The Night Shift reads the person's attention before it moves the view

The editor's state publishes the camera, the lock, the selection and whether the person's hands are on the view.
A request to frame a piece waits two seconds after the person's hands stop and says what it deferred.
The other camera verbs stay immediate.
Research: [I5](research/2026-12-01-viewport-first-editor-shell.md#i5-the-agent-reads-the-persons-attention-before-it-moves-the-view).
Issues: [#751](https://github.com/dark-incorporated/bevy_dark_factory/issues/751).
**Not yet true.**

## A kept turn can be looked at again, and shows its before and after

An answered hand-back stays in a list, a Look on a kept turn frames the pieces it changed, and a turn whose changes were later undone reads as taken back.
The hand-back card draws the turn's two pictures side by side with a caption that says when the camera moved, and reads as its caption where no picture could be taken.
Research: [I8](research/2026-12-01-viewport-first-editor-shell.md#i8-a-kept-hand-back-can-be-looked-at-again-turn-by-turn) and [I13](research/2026-12-01-viewport-first-editor-shell.md#i13-the-hand-back-card-shows-the-turns-before-and-after).
Issues: [#759](https://github.com/dark-incorporated/bevy_dark_factory/issues/759), [#761](https://github.com/dark-incorporated/bevy_dark_factory/issues/761).
**Not yet true.**

## A refused undo shows its blocker where it stands

When an undo is refused, the message can select the piece in the way and ring it, and offer to undo that line first by an existing verb.
Research: [I12](research/2026-12-01-viewport-first-editor-shell.md#i12-a-refused-undo-names-and-rings-its-blocker).
Issues: [#760](https://github.com/dark-incorporated/bevy_dark_factory/issues/760).
**Not yet true.**

## A skin is checked before it is shown, and type is stated as an angle

A skin written as three seeds is derived, checked pair by pair, and refused by name when a pair would not read; the last skin that worked stays on screen, and the three shipped skins stay hand-written.
The editor states the angle of its smallest type, in arc minutes, at a viewing distance it names.
Research: [I11](research/2026-12-01-viewport-first-editor-shell.md#i11-a-skin-derived-from-three-seeds-and-refused-by-name) and [I14](research/2026-12-01-viewport-first-editor-shell.md#i14-the-smallest-type-is-stated-in-arc-minutes).
Issues: [#754](https://github.com/dark-incorporated/bevy_dark_factory/issues/754), [#755](https://github.com/dark-incorporated/bevy_dark_factory/issues/755).
**Not yet true.**

## The bars and the divider follow the style file live

A change to the bar height or the divider width in a style file shows in the next frame, with nothing rebuilt.
A dock's height still asks for a rebuild.
Research: [I15](research/2026-12-01-viewport-first-editor-shell.md#i15-the-bars-and-the-divider-follow-the-sheet-live).
Issues: [#756](https://github.com/dark-incorporated/bevy_dark_factory/issues/756).
**Not yet true.**

## Map and World keep the camera the person left them at

A workspace switch saves the camera of Map and World, keyed to the open map, and brings it back on return.
A first arrival frames the map once.
Research: [I7](research/2026-12-01-viewport-first-editor-shell.md#i7-map-and-world-keep-the-camera-the-person-left-them-at).
Issues: [#757](https://github.com/dark-incorporated/bevy_dark_factory/issues/757).
**Not yet true.**

## Inspect reports the art under a chip's words

View ▸ Inspect on a chip reports the patch behind its words, the luminance at the darkest and the brightest one per cent and the mean, and a verdict from the contrast of its ink against the worse of the two.
Research: [I10](research/2026-12-01-viewport-first-editor-shell.md#i10-inspect-reports-the-art-under-a-chips-words).
Issues: [#758](https://github.com/dark-incorporated/bevy_dark_factory/issues/758).
**Not yet true.**

# Tying an agent into the running editor, so a note becomes a change you can see — a guide

Explains [A live agent session in the running Dark Factory: the shortest loop from pointing at something to seeing it change](2026-12-03-live-agent-session-shortest-edit-loop.md).
Status: proposals, not yet decided; the owner recommended all eleven ideas, two of them rivals, and no issue carries them yet.

## What you are deciding

Which changes should shorten the loop from pointing at your armchair to watching it turn, and which of two rival ways of delivering your note should be built?

- **Leave things as they are.** Send starts a fresh process or nothing, and your half goes untimed.
- **Build all eleven, with one rival.** Delivery into your open terminal, or a parked wait that takes each note.
- **Build the four small ideas first.** They resolve a click, stamp the clock, restore your view and stop a lease during a question.

**Recommended: build all eleven, delivering into the open terminal, starting with the clock.**
The clock shows whether each later idea helps; delivery is where a note stops needing a second process.
How sure: delivery was measured in a small test run for this research; the rest rests on the code and on studies of other tools.
One fact would change this: a warm session's saving over a fresh start is unmeasured, and a fresh start costs only 1.2 to 2.8 seconds.

## The problem, in one scene

You are in the bedroom map, and your armchair faces away from the sofa and the pouffe.
You Option-click it, type "turn this to face into the room" and press Send.
A pill appears, and then you wait, with no way to tell whether anyone has heard.
If the project names an agent command, Send starts a new process and throws its output away.
If not, nothing starts, and the agent open in your terminal tab never hears.
Even when an agent takes the note, the only timings on record are the agent's own.

## Today's editor

The stills show today's editor; the flow is read from the code.

```mermaid
flowchart TD
    a[You Option-click the armchair and type] --> b[Enter saves a draft]
    b --> c[Send all drafts, in the Notes panel]
    c --> d{Does the project name an agent command?}
    d -->|yes| e[A new agent process starts and its output is thrown away]
    d -->|no| f[Nothing starts and the note waits]
    e --> g[An agent claims the note and works]
    f --> g
    g --> h[A card asks you to keep or undo the note]
    r1[Cmd+D: you pick and write] --> r2[Four files are saved]
    r2 --> r3[You type the fix command in an agent's tab yourself]
```

*The loop as it runs today, for a note and for a Cmd+D report; schematic.*

You Option-click the armchair, type, and press Enter, which saves a draft shown by a pill reading D.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/today-note-draft.png" alt="The bedroom close to the armchair: a small pill reading D stands at the armchair, and a card under it reads n1 draft, turn this to face into the room, above a button Widen to 1 thing; three numbered marks point at the pill, the words and the button.">

*A draft note on the armchair; still, map bedroom.*

Send hands it out and the pill turns to O.
While an agent holds the note, the card says what it will touch, and the corner names who holds it.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/today-note-held.png" alt="The bedroom with a note held: a card above the armchair reads n1 claimed, turn this to face into the room, declared to touch armchair, 1 statement, will hold the armchair faces the sofa, with Renew, Stop and Widen to 1 thing; the pill reads C, a banner top left says 2 changes since you looked with a Look button, and the corner reads omp holds a note.">

*A held note, with its declared reach; still, map bedroom.*

When the agent finishes, the card gives its assumption, what it touched and two pictures, and asks you to keep or undo the whole note.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/today-note-done.png" alt="The bedroom after the armchair turned: the card reads n1 done, gives the assumption face the sofa means the seat looks at its middle, touched 1 as declared, shows two small before and after pictures, and offers Keep and Undo this note; the pill reads R.">

*The finished note, with Keep and Undo this note; still, map bedroom.*

Cmd+D is the other way to point: it records the piece and its cell, saves four files and starts no work.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/today-report-dialog.png" alt="The Cmd+D dialog titled Report to those who make Dark Factory over the dimmed bedroom: it reads Picked placed piece armchair, cell (1, 1), has an empty field headed What is wrong, and offers Cancel and Save report.">

*The Cmd+D dialog naming the armchair and its cell; still, map bedroom.*

The terminal at the bottom holds an agent only if you start one.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/today-terminal.png" alt="The terminal pane at the bottom of the editor: its title bar reads Terminal with Agent off at the right, and one button, Start agent, stands in the middle.">

*The terminal pane with "Agent off" and one button to start; still, map bedroom.*

What goes wrong:

- A Cmd+D report reaches an agent only when you type the fix command in its tab.
- Nobody stamps your click or Send, so your half has never been timed.
- The before picture is taken at the claim, which can be minutes after Send.

Two fixes an agent timed spent their seconds on the model and the build, not on starting.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/three-waits.svg" alt="Two timed fixes, drawn to scale. A fix through the style sheet took 72.6 seconds from report to proof: the model 57.1, editor queries 10.6, the rest 4.9. A fix that needed a build took 88.0 seconds: compile 47.8, the model 33.9, restart 4.5, the rest 1.8. Dashed boxes before and after each bar mark time that was never timed: your hands before Send and your verdict after it. A third, tiny bar shows that starting a fresh agent process takes 1.2 to 2.8 seconds before its model starts, which is not where the time goes.">

*Two timed fixes and a fresh agent's start, to scale; schematic.*

## Words you need

- **Note.** What you write on a thing in the map; a pill beside it shows its life: D drafted, O sent, C held, R resolved.
- **Claim.** An agent takes a sent note for 300 seconds and declares what it will touch; the editor refuses writes outside that area.
- **Route.** How a change reaches your screen: the style sheet (about a second), project data (read four times a second), or a build and restart (about 55 seconds).
- **Warm session.** An agent already running with its context loaded, not a fresh process for one note.

## Resolve a click on the interface to its style rule

**What you would see.**
You press Cmd+D and click the Look button in the corner.
The dialog already says which style rule and file draw it, and whether a change would show in about a second or need a rebuild.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/concept-resolved-pick.png" alt="A concept of the Cmd+D dialog: it says Picked the Look button, top left, and under that a line of small grey text reads Drawn by style/editor.yaml, line 112, a change shows in about a second, above an empty What is wrong field with Cancel and Save report.">

*The Cmd+D dialog naming the rule that draws what you picked; concept, google/gemini-3-pro-image, not the editor.*

**What it costs.**
One call to the editor's own style inspector at the click, stored beside the pick; older reports read as unresolved.

**How sure.**
Evidence: *measured in studies*, two of 12 people each, and a vendor's own benchmark.
Balance: *net gain*.

<sub>Sources: research [I1](2026-12-03-live-agent-session-shortest-edit-loop.md#i1-a-pick-on-the-editors-own-interface-is-resolved-at-the-click-to-its-style-rule-file-line-and-route); code `feedback.rs:277-300`, `style_inspect.rs:98-108`, `report.rs:1504`; React Grab (`b98c0e99`), stagewise (`f98aabbc`), Unity's UI Toolkit Debugger (`3067988a`); DirectGPT 10.1145/3613904.3642462; Sikuli 10.1145/1622176.1622213; issues: none yet.</sub>

## Stamp the whole loop, from the click to the verdict

**What you would see.**
Every note carries six time marks, from your point at the armchair to your verdict, each to the millisecond.
The pill shows on the next frame, and the card can say how long each half took.
Your half of the loop gets its first number.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/marks-timeline.svg" alt="A line of six marks from your point to your verdict: you point and write, you press Send, the agent claims the note, its first change is written, the first pixels that differ, and your verdict. Below it, today every mark is stamped in whole seconds and the first changed pixels have no mark; with the idea all six are stamped to the millisecond. Brackets show your hands between the first two marks, the note waiting between Send and the claim, the agent working from the claim to the first changed pixels, and you looking from there to the verdict.">

*Six marks on one clock, today and with the idea; schematic.*

**What it costs.**
New time fields on note events and the log; older lines read as absent.
A card held back while you drag is subtracted, so the clock does not bill the agent for your hands.

**How sure.**
Evidence: *reasoned*.
Balance: *net gain*.

<sub>Sources: research [I2](2026-12-03-live-agent-session-shortest-edit-loop.md#i2-the-editor-stamps-the-whole-loop-in-the-record-from-the-click-to-the-verdict); code `ops.rs:10996-10999`, `notes.rs:300-304`, `docs/fix-loop.md:120-122`; W3C Event Timing (`da42ea88`), INP (`594b275d`); 10.1145/1124772.1124882; 10.1145/1357054.1357072; 10.1145/633292.633351; issues: none yet.</sub>

## Send a note into the agent already open in your terminal

**What you would see.**
You press Send and the note arrives in the agent already open in your terminal tab, with no new process.
In a test run for this research, an idle omp, the agent in your terminal tab, began its turn 4 to 15 milliseconds after the call; a hard mid-turn interrupt pushed the running command into the background, so the idea waits for the next step.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/concept-delivery.png" alt="A concept of the bedroom with a terminal pane docked at the bottom: its bar reads Terminal and omp connected, and its lines read note n1 delivered at the next step, reading the brief, turning the armchair; the card above the armchair reads n1 claimed and, under it, delivered to omp: next edit.">

*A note delivered into the open terminal session; concept, google/gemini-3-pro-image, not the editor.*

**What it costs.**
The editor already writes a small extension into every agent it starts; it gains a handler that asks for the next sent note.
The launch command goes, so with no agent in the tab Send only says Start agent; only omp is covered, and any other agent needs the parked wait.

**How sure.**
Evidence: *measured in studies*, but here only a small test of this research, with one model and one or two runs per case.
Balance: *trade-off*.

<sub>Sources: research [I3](2026-12-03-live-agent-session-shortest-edit-loop.md#i3-send-posts-the-note-into-the-omp-already-open-in-the-terminal-tab-through-the-extension-the-editor-already-writes); code `terminal_agent.rs:104-146`, `terminal_agent.rs:994`, `note_agent.rs:112-135`; omp's extension page (`135b2cff`), OpenCode (`12db8cf4`), the Copilot SDK (`1243147d`), Codex (`8d15fe10`); the test is in `media/2026-12-03-live-agent-session-shortest-edit-loop/experiment/`; issues: none yet.</sub>

## Correct from the finished note's own card

**What you would see.**
The finished card gains a field beside Keep and Undo this note, reading "again, with…".
You type "turn it a little less" and press Cmd+Enter.
A new note starts from the same armchair and says which note it answers.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/concept-correction.png" alt="A concept of the finished note's card with a text field under Keep and Undo this note, reading again, with... and, at its right end, Cmd+Enter sends.">

*A correction field on the finished card; concept, google/gemini-3-pro-image, not the editor.*

**What it costs.**
The note gains a field naming the one it follows, so its file takes a new version and a migration.
It needs the popover below first.

**How sure.**
Evidence: *measured in studies*, of chat sessions and one level-editor agent, not this editor.
Balance: *net gain*.

<sub>Sources: research [I4](2026-12-03-live-agent-session-shortest-edit-loop.md#i4-a-correction-goes-from-the-finished-notes-own-card); code `note_card.rs:683`, `docs/guide/data-files.md:208`; Programming by Chat 10.48550/arxiv.2604.00436; Friend, Collaborator, Student, Manager 10.1145/3290605.3300854; DirectGPT 10.1145/3613904.3642462; issues: none yet.</sub>

## Say what a note waits at and how its change will arrive

**What you would see.**
After Send the card says what the note waits behind and how its change will reach your screen: "behind your other note on the same ground", "next edit", "after this turn" or "after a rebuild".
A time appears only once the clock has timed that route.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/concept-waits.png" alt="A concept of a sent note's card: the first line reads n1 sent, turn this to face into the room, and under it a grey line reads Waits for: the next edit. Route: project data, about 1 s, above the buttons Claim and Widen to 1 thing.">

*A sent note's card naming its wait and route; concept, google/gemini-3-pro-image, not the editor.*

**What it costs.**
The editor already keeps a table of how each file reloads and a rule that makes overlapping notes wait; the sentence reads from both.
Declared files are advisory, so every estimate says "about".

**How sure.**
Evidence: *measured in studies* of progress displays in other tools, not of this card.
Balance: *net gain*.

<sub>Sources: research [I5](2026-12-03-live-agent-session-shortest-edit-loop.md#i5-the-card-says-what-the-note-waits-at-and-the-route-it-will-take-before-the-first-write); code `note_card.rs:677`, `notes.rs:1330-1346`, `reload.rs:35-41`, `reload.rs:128`; Copilot CLI (`8a2649e3`), Vite (`8b9ed702`), Unity (`d5f8d04a`); tolerable waiting time 10.1080/01449290410001669914; progress indicators 10.1145/1165385.317459; progress bars 10.1145/1294211.1294231; issues: none yet.</sub>

## Write and send at the thing

**What you would see.**
The note box becomes a text field in a popover on the armchair.
Enter still saves a draft; Cmd+Enter saves and sends, and the pill changes on the next frame.
Your pointer and eyes never leave the armchair.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/send-at-thing.svg" alt="Two rows of steps. Today there are five: Option+click the armchair, type in the side panel row, Enter saves a draft, go to the Notes panel, press Send all drafts; every step after the first is outlined in red because your eyes leave the armchair. With the idea there are three steps, all outlined in cyan because they stay at the armchair: Option+click the armchair, type in a field at the pill, Cmd+Enter saves and sends.">

*Steps from pointing to sent, today and with the idea; schematic.*

**What it costs.**
One new chord, and a field that holds keys only while open, so the camera keeps its keys.
The tests pinning Enter to save-only stand.

**How sure.**
Evidence: *measured in studies*: pointing at the object cut tasks from 117 to 56 seconds, 46 of the 61 saved outside the model (12 people).
Balance: *net gain*.

<sub>Sources: research [I6](2026-12-03-live-agent-session-shortest-edit-loop.md#i6-send-at-the-thing-a-text-field-in-the-popover-on-the-piece-and-one-chord-to-send); code `editor.rs:2092-2098`, `editor.rs:2918`, `editor.rs:7957`, `note_card.rs:114-120`, `docs/loop/iterations/2026-11-02-note-decide-217b838.md:17-21`; DirectGPT 10.1145/3613904.3642462; stagewise (`f98aabbc`), Agentation (`e5e0869e`); issues: none yet.</sub>

## Take the before picture at Send

**What you would see.**
The before picture is taken when you press Send, not when the agent claims.
The finished card shows the rectangle you pointed at, before and after, and says so if nothing in it changed.
A camera you orbited since is labelled, not refused.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/checkpoint-timeline.svg" alt="Two lanes under a time line of three events: you press Send, you orbit the view, the agent claims the note. Today the before picture is taken at the claim, so it shows the view you orbited to, with the armchair shifted to the right of its frame. With the idea the before picture is taken at Send and shows the view you pointed from, with the armchair in the middle of its frame. The after picture crops the rectangle you pointed at.">

*Where the before picture is taken, today and with the idea; schematic.*

**What it costs.**
It reverses a deliberate rule that one frame is never read twice.

**How sure.**
Evidence: *reasoned*.
Balance: *trade-off*.

<sub>Sources: research [I7](2026-12-03-live-agent-session-shortest-edit-loop.md#i7-the-click-is-the-checkpoint-and-the-proof-is-the-rectangle-the-person-pointed-at); code `turn_ledger.rs:376-394`, `ops_notes.rs:861`, `docs/EDITOR-DESIGN.md:48`; Claude Code's checkpoints (`49f31e05`) and its VS Code page (`29143b6f`); DirectGPT 10.1145/3613904.3642462; issues: none yet.</sub>

## Move the interface's words and timings into the style file

**What you would see.**
Changing a word in the interface, or how long a toast stays, is an edit to the style file and shows about a second after you save.
A missing word is an error that names it.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/words-layer.svg" alt="Two rows of boxes joined by arrows. Today a word in the interface is in compiled code, so changing it takes a build of 54.8 seconds median and an editor restart of 0.9 seconds before you see it. With the idea the word is in the style file, and the editor reads it when the file changes, about one second when it runs from a source checkout, and you see the new word. The icons stay compiled.">

*A word's two routes to your screen; schematic.*

**What it costs.**
The style file gains a versioned section for words and timings; the icons stay compiled.
It holds only from a source checkout, and toast timings need a key in the interface crate.

**How sure.**
Evidence: *reasoned*, from an engine maker's own account.
Balance: *trade-off*.

<sub>Sources: research [I8](2026-12-03-live-agent-session-shortest-edit-loop.md#i8-the-interfaces-words-and-toast-timings-become-a-style-layer-so-changing-them-needs-no-build); code `bevy_dark_factory/.omp/commands/editor-dev.md:78`, `reload.rs:443-446`, `style.rs:1-31`, `chrome.rs:4647`, `icons.rs:18`; Bitsquid, GDC 2012 (`f46536a6`); Bevy's file watcher (`b3a40e4`); issues: none yet.</sub>

## Let an agent park one wait that takes every note

**What you would see.**
An agent holds one open call that waits for a note.
Each Send answers it with the note, its brief and its before picture, and taking the note is claiming it.

```mermaid
sequenceDiagram
    actor P as You
    participant E as The Dark Factory
    participant A as The agent
    A->>E: waits for a note, up to 55 seconds
    P->>E: presses Send
    E-->>A: the note, its brief and its before picture
    Note over E,A: taking the note is claiming it
    A->>E: edits, then hands back a card
    A->>E: waits for the next note
```

*A parked wait taking a note; schematic.*

**What it costs.**
A parked agent makes a model call over its whole context about every 55 seconds, some 65 an hour, and its session is busy.
It suits any agent that can hold one call.

**How sure.**
Evidence: *reasoned*, from a web tool that does the same.
Balance: *trade-off*.

<sub>Sources: research [I9](2026-12-03-live-agent-session-shortest-edit-loop.md#i9-one-parked-wait-takes-every-sent-note-the-take-is-the-claim); Agentation (`e5e0869e`); the tool's own limits are a vendor figure, not checked for omp; issues: none yet.</sub>

## Bring back your camera and selection after a relaunch

**What you would see.**
After the editor restarts to show a Rust change, your camera and your selection of the armchair come back as they were.
The agent confirms in one call, and the fix command no longer spends a step putting your screen back.

```mermaid
flowchart TD
    a[The editor restarts] --> b[The agent's session and the map return]
    b --> c[Your camera and selection]
    c -->|today: do not return| d[The agent spends a step putting the view back]
    c -->|with the idea: return| e[The agent confirms in one call]
```

*What a relaunch carries, today and with the idea; schematic.*

**What it costs.**
A small file written at relaunch holds the workspace, selection and camera.
Held places stay unsaved, and the undo stack still starts empty.

**How sure.**
Evidence: *reasoned*.
Balance: *net gain*.

<sub>Sources: research [I10](2026-12-03-live-agent-session-shortest-edit-loop.md#i10-a-relaunch-restores-the-persons-camera-and-selection); code `relaunch.rs:94-100`, `nav.rs:82-86`, `editor.rs:487`; ACP session resume (`3dd2633`), Unity's reload (`d5f8d04a`); issues: none yet.</sub>

## Stop the lease clock while a question stands

**What you would see.**
When the agent asks you a question about your armchair note, the card reads "waiting for you since 14:02" and the lease clock stops until you answer.
Today the 300 seconds run out and the fence can lift under a question you have not seen.

<img src="media/2026-12-03-live-agent-session-shortest-edit-loop/lease-question.svg" alt="Two bars on a time scale. Today a held note's 300 second lease runs on while a question stands, so at 300 seconds the note goes back to the queue and its fence lifts before you have answered at 480 seconds. With the idea the clock stops at the question, a dashed stretch labelled waiting for you, and starts a full 300 seconds again from your answer.">

*A held note's lease, today and with the idea; schematic.*

**What it costs.**
One check where leases expire, and a restart of the clock on your answer; the note already has the events and glyph for a question.

**How sure.**
Evidence: *reasoned*.
Balance: *net gain*.

<sub>Sources: research [I11](2026-12-03-live-agent-session-shortest-edit-loop.md#i11-a-pending-question-stops-the-notes-lease-clock); code `notes.rs:1295-1306`, `notes.rs:332-338`, `note_card.rs:678-680`; MCP and ACP elicitation (`97bbd378`); issues: none yet.</sub>

## How it fits

The table gives each idea's goal in `VISION.md`, what it strains, its layer in `docs/ARCHITECTURE.md` and its issues.

| Idea | Serves (`VISION.md` goal) | Strains | Lands in (`docs/ARCHITECTURE.md` layer) | Issues |
|---|---|---|---|---|
| Resolve a click | 2, one vocabulary: the report holds what the agent's own inspector would say | older reports read as unresolved | authoring: `bevy_dark_factory` | none yet |
| Stamp the loop | 6, the record is in the repository: the clock sits in the note events and the log | new fields in two records | authoring: `blueprint_model` and `bevy_dark_factory` | none yet |
| Send into the open terminal | 2: one door in, and no typed keystrokes | omp only; the launch command goes; the claim that the editor holds no agent logic must count the extension | authoring: `bevy_dark_factory` | none yet |
| Correct from the card | 6: the second turn names the first in the record | a notes-file version and a migration | authoring: `blueprint_model` and `bevy_dark_factory` | none yet |
| Say what a note waits at | 7, nobody is asked to trust an agent's memory: the words come from the editor's own tables | an estimate is only "about" | authoring: `bevy_dark_factory` | none yet |
| Write and send at the thing | 2: one gesture is one operation | a new chord | authoring: `bevy_dark_factory` | none yet |
| Before picture at Send | 7: what you saw is held, not recalled | reverses a deliberate rule | authoring: `bevy_dark_factory` | none yet |
| Words in the style file | none of the seven names it | a layer to maintain; a source checkout only | authoring: `bevy_dark_factory`; interface: `bevy_gooey` | none yet |
| One parked wait | 2, partly: any agent that can hold one call joins without an adapter | 2 too: the wait is a verb with no key beside it; a model call every 55 seconds | authoring: `dark_factory_mcp` | none yet |
| Restore your view | none of the seven names it | camera and selection only | authoring: `bevy_dark_factory` | none yet |
| A question stops the clock | none of the seven names it | none | authoring: `blueprint_model` | none yet |

Three ideas wait on others, and two are rivals:

```mermaid
flowchart TD
    clock[Stamp the loop] --> before[Before picture at Send]
    clock --> waits[Say what a note waits at]
    delivery[Send into the open terminal] --> waits
    popover[Write and send at the thing] --> correct[Correct from the card]
    delivery -.rival of.- parked[One parked wait]
    subgraph free[Independent: build any time]
        direction TB
        pick[Resolve a click]
        words[Words in the style file]
        relaunch[Restore your view]
        lease[A question stops the clock]
    end
```

*The eleven ideas in dependency order; schematic.*

Nothing here is adopted, so no issue exists yet; adoption goes through the feature backlog.

## Alternatives and what would decide them

- **Leave things as they are.** Better only if you send few notes.
- **The open terminal or the parked wait.** Which agent you keep in the tab would decide it.
- **Type the note into the terminal.** Rejected: the goals rule out keystroke synthesis.
- **Draw the conversation in the editor, not in the tab.** Dropped: you would lose the tab you watch.
- **Resolve a click at filing, or leave it to the agent.** The model's time with and without the record would decide it.
- **Keep the before picture at the claim.** Fine if Send to claim stays under two seconds.
- **Send a correction as a fresh note.** Better if under about eight percent of notes are corrections.
- **Show only a queue position, or a Send button instead of the popover.** Smaller; the clock and how often drafts go out together would decide.
- **Leave the words compiled, or lengthen the lease.** How often fixes change only words, and how long answers take, would decide.

## Open questions and what is not yet true

- None of the eleven ideas is in the Dark Factory today; every "with the idea" above is a proposal.
- The four concept images are made by an image model from real stills; the editor does not look like that.
- What a Cmd+D click picks was seen with an injected pointer only.
- Delivery was measured with one model, a trivial prompt and one or two runs per case; the interactive screen and a build in flight were not tried.
- The clock would time the loop, not its strain: interrupted people work faster and feel more stressed.
- Eight of twenty merged ideas were not reviewed; the review agents hit a usage limit.
- For you: which agent do you keep in the terminal tab, given that delivery into it works only for omp?
- For you: you ticked both rivals; one path allows one, and the research recommends the open terminal.

## Sources

Labels are the research document's: *measured* is a number from a study or a test, *reasoned* is inference from the code and the studies, and a vendor claim is the maker's own statement.

| Finding | Number | Source | Label |
|---|---|---|---|
| Pointing at an object and writing beside it closes most of the gap between seeing and prompting (send at the thing, correction, resolved click) | tasks took 56 s against 117 s for chat, 46 s of the 61 s gap outside the model, n = 12 and 288 trials; "this whole interaction is considered as one revertible operation" | DirectGPT, [10.1145/3613904.3642462](https://doi.org/10.1145/3613904.3642462), l.175 | measured |
| Pointing at an interface element by its picture is quicker than naming it (resolved click) | a query took 4.02 s by picture against 8.58 s by keywords, with no difference in relevance, 12 people | Sikuli, [10.1145/1622176.1622213](https://doi.org/10.1145/1622176.1622213), l.175 | measured |
| An agent's additions in a level editor are often thrown away (correction) | "on average participants deleted 60% of all the agent's additions" | Friend, Collaborator, Student, Manager, [10.1145/3290605.3300854](https://doi.org/10.1145/3290605.3300854), l.215 | measured |
| Later turns of a chat session are corrections (correction) | 8.40 percent of later turns and 0.73 percent of openers, 74,998 messages | Programming by Chat, [10.48550/arxiv.2604.00436](https://doi.org/10.48550/arxiv.2604.00436); research document, RQ3 | measured |
| Where an interruption lands decides what it costs (the clock holds the card) | "interrupting tasks at random moments can cause users to take up to 30% longer to resume the tasks"; 464, 1,012 or 1,702 ms | [10.1145/1124772.1124882](https://doi.org/10.1145/1124772.1124882), l.89 | measured |
| Interrupted people work faster and pay in strain (what the clock misses) | "people compensate for interruptions by working faster, but this comes at a price"; 20.3 and 20.6 against 22.8 min, 48 people | The cost of interrupted work, [10.1145/1357054.1357072](https://doi.org/10.1145/1357054.1357072), l.1 | measured |
| A relevant message costs less, and people finish typing before they switch (the card is held during your gesture) | "interruptions that are relevant to ongoing tasks are less disruptive than those that are irrelevant"; 9 people | Instant messaging interruptions, [10.1145/633292.633351](https://doi.org/10.1145/633292.633351), l.49 | measured |
| People stop an agent mid-run (what you can see and stop) | "Participants stopped the agent's execution prematurely in 39% of the responses in which the agent performed more than 3 actions" | [10.1109/ase63991.2025.00043](https://doi.org/10.1109/ase63991.2025.00043), l.302 | measured |
| A harness accepts a message before it consumes it (the card names the wait) | "Returns once the message is queued, not when the agent finishes" | [OpenCode server](https://opencode.ai/docs/server/), l.535 | vendor document |
| A moving sign of work keeps people waiting longer (the card names the wait) | first wait 13 s without it and 37.6 s with it, 70 people; "without indications from the system that it is working, Web users are not willing to wait for more than 15 s" | Tolerable waiting time, [10.1080/01449290410001669914](https://doi.org/10.1080/01449290410001669914), l.436 | measured |
| People prefer a progress display during a wait (the card names the wait) | 86.1 percent of 48 people, p = 0.0006, waits of 10 s or 1 to 17 s | Percent-done progress indicators, [10.1145/1165385.317459](https://doi.org/10.1145/1165385.317459), l.168 | measured |
| A pause near the end makes a wait feel longer (name a rebuild before it starts) | "participants perceived progress bars with pauses as taking longer to complete"; 22 people, 5.5 s bars | Rethinking the progress bar, [10.1145/1294211.1294231](https://doi.org/10.1145/1294211.1294231), l.116 | measured |
| Rapid steering degrades a turn (delivery is gentle by default) | "Multiple rapid steering messages can degrade turn quality" | [Copilot SDK](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/steering-and-queueing), l.409 | vendor claim |
| omp's documentation says a steered message arrives "at the next agent step boundary without interrupting the current tool batch"; in the test run for this research it moved a running command to the background | 31 to 33 ms | [omp extensions](https://raw.githubusercontent.com/can1357/oh-my-pi/main/docs/extensions.md), l.391; the test under `experiment/` | vendor document; measured here |
| Steering needs the harness's cooperation (delivery is omp only) | "Steering is only available for the Zed Agent, since Zed can't detect turn boundaries for external agents" | [Zed](https://zed.dev/docs/ai/agent-panel), l.64 | vendor document |
| A parked wait loses its deliveries on a restart (the parked wait keeps them in the notes file) | "pending deliveries do not survive a restart" | [Agentation](https://www.agentation.com/mcp), l.149 | vendor claim |
| A queued message keeps the selection from when it was sent (the before picture at Send) | "it keeps the selection you had when you pressed Enter" | [Claude Code in VS Code](https://code.claude.com/docs/en/vs-code), l.515 | vendor document |
| Recompiling is the wrong route for data that can reload (words in the style file) | "can never be fast enough" | Bitsquid, [GDC 2012](https://gwern.net/doc/cs/algorithm/2012-frykholm.pdf), l.102 | vendor claim |
| Starting a fresh agent process and delivering into a running one | fresh start 1.22, 1.83, 2.78, 1.64, 1.32 s; idle delivery 4 to 15 ms; mid-turn hard interrupt 31 to 33 ms, gentle 2.81 s, after the run 14.96 s | this research's test (omp 19.4.1, Haiku 4.5; one or two runs per case) | measured here |
| Two timed fixes | 72.6 s (style sheet) and 88.0 s (build and relaunch); build 54.8 s median, restart 0.9 s median | the workbench's `iterations.tsv` and `baseline.md`; research document, "What the loop costs, measured" | measured |

No source measured a person pointing at a thing in a game editor and an agent changing it live; the studies are of chat tools, other editors, web pages, email, and agents with no person in the loop (research document, "Limits of the evidence").

Code locations, as the research document read them at `bevy_dark_factory` `f07a676b`:

- The note and its card: `note_card.rs:114-120`, `note_card.rs:677-684`; the note box, Enter and Send all drafts: `editor.rs:2092-2098`, `editor.rs:2918`, `editor.rs:7957`.
- Send and the launch: `note_agent.rs:86-135`; the extension and its token: `terminal_agent.rs:104-146`; the one typed line: `terminal_agent.rs:61`, `terminal_agent.rs:979-994`.
- The report: the pick `feedback.rs:277-300`; the four files `report.rs:1504`; the style inspector `style_inspect.rs:98-108`.
- Time stamps: `ops.rs:10996-10999`, `notes.rs:300-304`; the claim and its lease: `notes.rs:931`, `notes.rs:1295-1306`, `notes.rs:1330-1346`; the question events and glyph: `notes.rs:332-338`; the before picture at claim: `turn_ledger.rs:376-394`; the proof: `ops_notes.rs:861`.
- Reload: `reload.rs:35-41`, `reload.rs:128`, `reload.rs:443-446`; the style layers `style.rs:1-31`; the interface's words `chrome.rs:4647`; icons `icons.rs:18`.
- Relaunch: `relaunch.rs:94-100`; held places `nav.rs:82-86`; the undo stack `editor.rs:487`, `editor.rs:1612`.
- Documents: `docs/guide/agents.md:37-41`, `docs/guide/agents.md:287`; `docs/mcp-tools.md:130`; `docs/PROJECT.md:13`, `docs/PROJECT.md:76`, `docs/PROJECT.md:80`, `docs/PROJECT.md:119`; `docs/EDITOR-DESIGN.md:32`, `docs/EDITOR-DESIGN.md:48`; `docs/fix-loop.md:59`, `docs/fix-loop.md:120-122`.

The stills were captured from `bevy_dark_factory` `f07a676b6b30174256cfbfa77b8fff652b05a394` on `mac_air`, map bedroom, on 2026-12-03, through its own tool for stills, with a scratch project and home and an injected pointer.
The four concept images were made by `google/gemini-3-pro-image` from those stills, two of them from close crops of a still (`sources/today-note-done-crop.png`, `sources/today-note-sent-crop.png`); a fifth, for writing at the thing, was dropped because the model's small hint text came out illegible.

# Point at anything, leave a note: an agentic-first Dark Factory editor

Written 2026-11-28 at .github commit 93af930c28cf66a8a9f06abd19177955e9a435e5. **Status: findings and proposals, not a decision.** Adopted through /dark-inc-feature-backlog.
Tier: default.
Seed: none.
home-still synthesis: store `syntheses`, `b2fe01dd-how-should-the-dark-factory-let-a-person-point-at-anything-o`.
Guide: [2026-11-28-point-and-note-agentic-editor-ui.guide.md](2026-11-28-point-and-note-agentic-editor-ui.guide.md).

## The question

How should the Dark Factory let a person point at anything on screen (a UI node, a placed mesh, a terrain region, a volume, a light), leave a note, and have the Night Shift do that note on that thing, while the editor's chrome recedes and the loop between person and agent stays fast?

- RQ1 Reference: how do people refer to a thing for a machine to act on (point, select, draw, speak, gaze), and which reference forms resolve reliably?
- RQ2 Receding chrome: when an agent holds the tools, what must stay visible for a person to stay in control, discover what is possible and grow expertise?
- RQ3 Iteration speed: which preview, variant, refinement and correction loops make point-and-instruct editing fast, and how does the agent's answer stay anchored at the object?
- RQ4 Grounding: what must the agent receive with a pointed note (ids, geometry, a picture, neighbourhood, history) to act correctly on scenes, terrain and UI?
- RQ5 Control: how do anchored agent edits stay attributable, reviewable and reversible at the object, without a separate panel?

The reference application is Mixar (github.com/Mixar-AI/mixar-app), read at commit `c9a40a0`.
Mixar is GPL-3.0: this document borrows its ideas and none of its code.

## Sources

| Source | Kind | Where from | Confidence | Relevance |
|---|---|---|---|---|
| DirectGPT (Masson et al. 2024) | paper, CHI | `10.1145_3613904.3642462` | read | RQ1, RQ3, RQ5: pointing gives the noun and scope; notes shrink to verbs; one undo per pointed act. |
| Interaction-Augmented Instruction (Shen et al. 2026) | paper, CHI | `10.1145_3772318.3790505` | read | RQ1, RQ4: taxonomy of 66 systems; the model consumes text plus pointer result plus artifact context. |
| Choice over control (Dang et al. 2023) | paper, CHI | `10.1145_3544548.3580969` | read | RQ2, RQ3: recognition beats recall; typed instructions break flow; notes are about 2.5 words. |
| AI-Instruments (Riche et al. 2025) | paper, CHI | `10.1145_3706598.3714259` | read | RQ1, RQ2, RQ4: prompts reified into reusable instruments; rough stroke resolved to a mask. |
| Agency plus automation (Heer 2019) | paper, PNAS | `10.1073_pnas.1807184115` | read | RQ2, RQ5: shared editable representation; suggestions only after a selection. |
| GenPara (Choi et al. 2025) | paper, CHI | `10.1145_3706598.3713502` | read | RQ3, RQ5: three variants at a clicked part; fewer prompts, longer sessions; version tree. |
| GazePointAR (Lee et al. 2024) | paper, CHI | `10.1145_3613904.3642230` | read | RQ1, RQ4: deictic words plus gaze; one-referent limit; users want to see the resolved target. |
| Multimodal 3D scene editing in VR (Chen et al. 2025) | paper, IEEE VR | `10.1109_vr59515.2025.00045` | read | RQ1, RQ5: speech scopes by property, ray selects; words overrode one selection. |
| Code Shaping (Yen et al. 2025) | paper, CHI | `10.1145_3706598.3713822` | read | RQ1, RQ3: ink is ambiguous; feedforward before commit raised commits 32.4%. |
| Generative and malleable UIs (Cao et al. 2025) | paper, CHI | `10.1145_3706598.3713285` | read | RQ2, RQ5: root-only UI, detail as a popup where the person points; prompt history entries. |
| Mixed-initiative principles (Horvitz 1999) | paper, CHI | `10.1145_302979.303030` | read | RQ3, RQ5: act, ask or wait by expected value; do less when unsure. |
| Novice to expert transitions (Cockburn et al. 2014) | survey, ACM CSUR | `10.1145_2659796` | read | RQ2: hiding commands costs discovery and expert growth; calm hints and rehearsal help. |
| Removing the HUD (Iacovides et al. 2015) | paper, CHI PLAY | `10.1145_2793107.2793120` | read | RQ2: experts more immersed without non-diegetic UI; novices not clearly affected. |
| Proactive AI field study (Kuo et al. 2026) | paper, IUI | `10.1145_3742413.3789148` | read | RQ3, RQ5: offers at boundaries engaged 52%; after a declined edit dismissed 62%. |
| LLMR (De La Torre et al. 2024) | paper, CHI | `10.1145_3613904.3642579` | read | RQ4, RQ3: filtered scene slice; about a minute per prompt; no visual check. |
| BlenderAlchemy (Huang et al. 2024) | preprint | `10.48550_arxiv.2404.17672` | read | RQ3, RQ4: render-and-judge variants; keep the pre-edit state as a candidate. |
| GenAI UI survey (Luera et al. 2024) | survey, preprint | `10.48550_arXiv.2410.22370` | read | RQ1, RQ2: selection plus text is the dominant hybrid; contextual vs peripheral layouts. |
| Morai Maker (Guzdial et al. 2019) | paper, CHI | `10.1145_3290605.3300854` | read | RQ3, RQ5: camera follows each AI change; 60% of AI additions deleted; remove-last-turn. |
| Branching in CAD (Cheng et al. 2023) | paper, CSCW | `10.1145_3610220` | read | RQ3, RQ5: users want per-part branches, readable history and pruning. |
| LAVE (Wang et al. 2024) | paper, IUI | `10.1145_3640543.3645143` | read | RQ4, RQ5: plan then step approval; manual twin per agent action; fails on undescribed properties. |
| Mixar app source | code, GPL-3.0 | github.com/Mixar-AI/mixar-app @ `c9a40a0`; captures `05dcb05a89cbca823d86025053673a31`, `58e437af7c012bfd08186e472d14cd50`, `dbced51dfa8b238de6387e9b200510ea`, `b0d5d469d2760882096c80ff8b3b8bcd` | read | RQ1-RQ5: client-side mark resolution, turn undo, per-object history, viewport lock, Zen mode. |
| Cursor Design Mode | product docs | https://cursor.com/docs/agent/design-mode, capture `0e7bdf894db86255419f3bbed4136bf9` | read | RQ1, RQ4: click an element, box at the element, batched pins, selector plus styles plus crop. |
| Lovable preview toolbar | product docs | https://docs.lovable.dev/features/visual-edit, capture `558dd0a53a496e48169dfdd8054735ee` | read | RQ1, RQ2: select an element and describe the change; style panel dropped. |
| v0 Design Mode | product docs | https://v0.app/docs/design-mode, capture `85750f6fe25d75aeb35c3d360c088e90` | read | RQ5: edits pending until Apply; before/after toggle. |
| Figma Make | product docs | https://help.figma.com/hc/en-us/articles/42009840449175-Edit-a-Figma-Make-file, capture `6c6a332e7b02c36a41b148283634d418` | read | RQ1, RQ3: select, draw or annotate; stacked annotations submit as one prompt. |
| Replit element selector, Visual Editor | product docs | https://docs.replit.com/design/elements.md, https://docs.replit.com/design/visual-editor.md | read | RQ2, RQ3: deterministic edits bypass the agent; inapplicable sections hidden. |
| Roblox Studio Assistant | product docs | https://create.roblox.com/docs/assistant/guide, capture `e9cd9371601c85d810ebbcd14e08ba2e` | read | RQ4, RQ5: selection plus viewport capture; Plan then Build gate. |
| Unity AI Assistant | product docs | Unity `com.unity.ai.assistant` 2.22 manual, captures `b6ad103b1fcc34353b7dc3b0271da538`, `a2bb17301cf169b6700699cfa5be426f` | read | RQ5: a checkpoint per prompt; annotated screenshots. |
| Unreal MCP (UE 5.9, experimental) | product docs | https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor, capture `f8867583ce093e2d878aadccc621d356` | read | RQ4, RQ2: four meta-tools with describe-on-demand instead of hundreds of tools. |
| Spline AI Agent | product docs | https://docs.spline.design/spline-ai/ai-agent, capture `33a17b91942f23a411d1e30515d57dbf` | read | RQ5: agent edits on the ordinary undo stack. |
| tldraw agent starter kit | product docs, code | https://tldraw.dev/starter-kits/agent, capture `ef9a85ec3343fbaaa6db268c84b21469` | read | RQ4: focused, blurry and peripheral shapes plus bounds sent to the model. |
| Blender MCP | code, README | https://github.com/ahujasid/blender-mcp, capture `71b2e5a18f2098447538543ee3421754` | read | RQ4: compact scene summary plus a rendered look. |
| Photoshop Generative Fill | product docs | https://helpx.adobe.com/photoshop/desktop/create-open-import-images/create-images/edit-images-with-generative-fill.html, capture `7d33071efc3d4375ba4597c216d540a4` | read | RQ3: box at the selection; variations to pick from. |
| Apple HIG, Generative AI | guideline | https://developer.apple.com/design/human-interface-guidelines/generative-ai, capture `e1b400557a3b5ad7701bffbba46ee170` | read | RQ5: edit, undo and retry near generated content. |
| Prior synthesis: multi-step Night Shift changes | home-still synthesis | `2621d961-when-the-night-shift-makes-a-multi-step-change-to-a-blueprin` | reported | RQ5: undo grouping for agent turns; this document builds on it. |
| nsgo issue #1011 | captured web page | `73efe81613fb7121d7163bc743d74ce1` | reported | RQ1: a recall hit on pointing at UI for an agent; not read closely. |
| ExposeHK (Malacria et al. 2013) | paper, CHI | `10.1145_2470654.2470735` | unread | RQ2: holding a modifier shows every shortcut; already cited by the editor's P4. |

The two prior-art searchers read and captured 58 pages to the `web` store; the pages an idea relies on are listed under that idea in "Ideas", with their URLs and `doc_id`s, and all of them are read.

Acquired, not yet read (fetched through SciDB on 2026-11-28 and queued for conversion; the default tier's cap of 20 close reads was reached):

- Put-that-there (Bolt 1980), `10.1145/800250.807503`: the origin of pointing plus speech; reported here through DirectGPT's references.
- Ten myths of multimodal interaction (Oviatt 1999), `10.1145/319382.319398`: reported through the corpus recall only.
- Direct manipulation vs interface agents (Shneiderman and Maes 1997), `10.1145/267505.267514`: reported through DirectGPT's references.
- Subjunctive interfaces (Lunzer and Hornbæk 2008), `10.1145/1314683.1314685`: parallel alternatives in one interface; relevant to the variants idea (I8).

In the corpus, found by recall, not read (budget): do players prefer integrated UIs (`10.26503_dl.v2011i1.514`), WorldCraft (`10.48550_arXiv.2502.15601`), SceneCraft (`10.48550_arXiv.2403.01248`), 3D-GPT (`10.48550_arxiv.2310.12945`), GameTULearn (`10.34190_ecgbl.20.2.5316`), "The way we notice" (`10.48550_arxiv.2602.22436`), Tanagra (`10.1145_1822348.1822376`), co-creative requirements (`10.1145_3472538.3472573`), heuristics for AI asset tools (`10.1080_10447318.2026.2632170`), RL Brush (`10.48550_arxiv.2008.02778`), EDD (`10.1145_3235765.3235815`).

Could not obtain:

- PixelTone (Laput et al. 2013), `10.1145/2470654.2481301`: `acquire` found no open PDF (ACM returned 403), and the SciDB fetch timed out after 900 s.

## What the sources say

Labels: **measured** (a number from a study or benchmark), **reasoned** (argued, designed or demonstrated without a measurement).

### RQ1 Reference

- Pointing supplies the noun and the scope, and the words shrink to the verb (measured).
  DirectGPT says "the prompt needs only to describe the verb whereas the physical action unambiguously specifies the noun" (`10.1145_3613904.3642462`, line 141).
  Against a chat replica (n=12), tasks took 56 s instead of 1 min 57 s, with 1.90 instead of 3.67 prompts and 5.83 instead of 19.98 words per prompt; 84% of prompts used a direct mechanism.
- Text and pointing do different jobs, and pointing alone should not start generation (reasoned, a taxonomy of 66 systems): "Text Prompt (T) supplies high-level, abstract goals; Interaction (I) supplies precise, referential constraints and grounding" (`10.1145_3772318.3790505`, line 530).
- Pointing pays most where words are a poor handle (measured).
  DirectGPT's gains were largest on images and SVG and smallest on code.
  In VR scene editing, the carpet, whose target could only be seen, was left to last: "in Task 1, 9 out of 12 participants (P1, P4-P9, P11, P12) chose to edit the carpet last" (`10.1109_vr59515.2025.00045`, line 216).
- Words are good at scope by property and the pointer at fine selection (measured, n=12): "users frequently used verbal commands for high-level tasks but relied on controller input to finetune certain selections" (`10.1109_vr59515.2025.00045`, line 377).
- Words can also widen the scope past the pointer (measured, one incident): "I selected a particular book and asked it to change book to purple, but the system changed all the books." (`10.1109_vr59515.2025.00045`, line 178).
- Marks are ambiguous (measured, n=18): "arrows were used inconsistently, sometimes indicating context [P1] and other times denoting targets of changes [P4]" (`10.1145_3706598.3713822`, line 194), and "Of all sketches, 23.2% required iterations due to model interpretation errors." (line 220).
- A single referent per request breaks comparisons (measured): "GazePointAR only supports one pronoun per query" (`10.1145_3613904.3642230`, line 256); DirectGPT handles several referents by dragging objects onto words of the prompt (reasoned).
- Notes are short (measured, n=129): instructions averaged 2.52 words, mostly keywords (`10.1145_3544548.3580969`).
- Every product read separates pointing from typing (reasoned, product docs).
  Cursor, Replit, Photoshop and v0 open the box at the object; Lovable, Spline, Roblox and Unity keep a side chat that carries the selection.
- No source and no product addresses terrain regions, volumes or UI nodes of an editor as note targets; Mixar resolves only 3D viewport marks with a ground-plane fallback.

### RQ2 Receding chrome

- Hiding commands costs discovery and long-term growth rather than first-use speed (reasoned from reviewed lab studies): "the corollary of making novice functionality visible is that expert functions are often suppressed, thus reducing the likelihood that they will be discovered" (`10.1145_2659796`, line 181).
- The accepted remedies are calm hints and rehearsal (measured in the reviewed lab studies): "Subtler presentation schemes (such as “calm notification”) that show faster methods without demanding attention may be more acceptable to users." (`10.1145_2659796`, line 356).
- Removing a game's non-diegetic HUD did not hurt engagement, and experts were more immersed without it (measured, n=24, interaction p=.051): "The HUD may initially provide important information to players, but can later act as a barrier to deeper levels of involvement when the player has gained sufficient expertise to continue without it." (`10.1145_2793107.2793120`, line 294).
- Suggestions before the person points are ignored (measured, n not reported): "many users expressed a desire to maintain control and roundly ignored suggestions presented before interaction with the table grid" (`10.1073_pnas.1807184115`, line 50).
- Recognition beats recall (measured, n=129): "Users might find it easier to recognize a presented suggestion as suitable (or not), compared to coming up with an instruction and typing it in" (`10.1145_3544548.3580969`, line 882); three suggestions were accepted at 0.74 against 0.55 for one.
- Typing instructions costs a context switch (measured, open comments): "switching from diegetic writing to non-diegetic instructing forces writers to shift from thinking about their narrative or argument to thinking about instructions to the system" (`10.1145_3544548.3580969`, line 884).
- Show the root and open detail where the person points (reasoned, n=8): "We choose the popup as a default form of revealing the details for in-situ inspection." (`10.1145_3706598.3713285`, line 229).
- Reuse can replace chrome (reasoned): DirectGPT turns each finished prompt into a tool with an empty noun slot, and AI-Instruments proposes "the reification of user intent, rather than commands" (`10.1145_3706598.3714259`, line 195).
- Some people are simply faster typing (measured, qualitative): "It's faster to get exactly what I want with prompting" (`10.1145_3706598.3714259`, line 362), so a typed note stays.
- Products (reasoned): Mixar's Zen mode keeps Move, Rotate and Scale, shows a selection bar only while something is selected, and folds the agent into a pill; Lovable dropped its style panel in favour of select-and-describe; Cursor shrinks its button after five uses; Unreal MCP offers four meta-tools instead of hundreds.
- No source measures an authoring tool with its chrome removed.

### RQ3 Iteration speed

- Offer a few variants and keep the pre-edit state as one of them (measured).
  BlenderAlchemy keeps the current best state as a candidate, and removing that reversion made results diverge (CLIP 28.2 to 25.8); "in 71% of comparisons, human users also prefer BlenderAlchemy outputs selected by our visual evaluator" (`10.48550_arxiv.2404.17672`, line 179).
  GenPara's three variants at a clicked part cut prompts from 8 to 2, "Although the design process took longer with GenPara" (`10.1145_3706598.3713502`, line 771): 720 s became 1504 s.
- Show what was understood before acting (measured, n=6 in the final stage): "participants pressed the "Commit" button 32.4% more frequently in the third stage compared to that in the second" (`10.1145_3706598.3713822`, line 370), after always-on feedforward of the inferred action and the affected code.
- People repair by adding marks, not by switching modes (measured): "In most cases, participants attempted to repair errors by redrawing sketches." (`10.1145_3706598.3713822`, line 222).
- Keep the person's eye on the change (reasoned): "The camera scrolls to follow each addition, so that the user is aware of any changes to the level." (`10.1145_3290605.3300854`, line 118); participants still deleted 60% of the AI's additions (measured).
- Volunteer help only at boundaries (measured, field study): "interventions at workflow boundaries (e.g., post-commit) achieved 52% engagement rates, while mid-task interventions (e.g., on declined edit) were dismissed 62% of the time" (`10.1145_3742413.3789148`, line 1).
- Latency (measured): interactive aids under about 300 ms (Heer); LLMR "takes a little over a minute" per prompt (`10.1145_3613904.3642579`, line 693); BlenderAlchemy "the cost stands at just under $3 per material" (`10.48550_arxiv.2404.17672`, line 728).
- No source measures time to an accepted result end to end; GenPara shows fewer prompts can mean longer sessions.

### RQ4 Grounding

- Mark the target in a context the model sees, with stable ids, and splice the answer back (reasoned): "our system automatically adds unique ids to each SVG element" (`10.1145_3613904.3642462`, line 191).
- Send a filtered slice, not the whole scene (measured on an automated benchmark): LLMR's Scene Analyzer exists because a scene hierarchy was about 7k tokens; "The output is a filtered, relevant summary of the scene, which is then used for conditioning subsequent modules like the Builder." (`10.1145_3613904.3642579`, line 343).
- Without pointing, finding objects by name is fragile (reasoned): "the framework manipulates objects by finding the game objects with the exact name, which is not always reliable" (`10.1145_3613904.3642579`, line 752).
- The agent fails on properties it is not told (measured, n=8): "This often occurred when users input commands about elements not captured in the system-generated visual narrations, such as brightness or motion." (`10.1145_3640543.3645143`, line 279).
- Look at the result (measured): BlenderAlchemy without vision scored CLIP 25.7 against 28.2 with it; "we add the visual state of the program being edited at every timestep" (`10.48550_arxiv.2404.17672`, line 101).
- Resolve the pointing on the client when the person commits (reasoned, code): Mixar raycasts an anchor, samples a 24×24 grid inside the mark for per-object coverage and a `partial` flag, writes a vertex group for partial hits, falls back to a ground footprint, sends a prose restatement beside the JSON, never sheds the resolved block, and sends the clean frame to the model and the annotated frame to the person (`c9a40a0`).
- Products (reasoned): Cursor sends a selector, computed styles, the component stack and a crop; tldraw sends focused, blurry and peripheral shapes with bounds; Blender MCP pairs a compact scene summary with a rendered look.
- No source measures the neighbourhood size that suits terrain, volumes or UI nodes.

### RQ5 Control at the object

- One undo per pointed act (reasoned): "this whole interaction is considered as one revertible operation" (`10.1145_3613904.3642462`, line 175).
- One control removes the agent's last turn (reasoned): "we replaced the “Options” button with a “Remove” button that would remove all the AI's additions from the last turn" (`10.1145_3290605.3300854`, line 277).
- Checking a chat agent's change is hard (measured, interviews): "verifying that it actually only did the thing that you wanted it to do, it's a bunch of text... basically impossible" (`10.1145_3613904.3642462`, line 298).
- People want history per part, not per project (measured, 719 forum posts): "Current tools only support branching of an entire project file, but CAD users expressed the need to branch just a subset of the project" (`10.1145_3610220`, line 349).
- Instruments lose history (measured, qualitative): "Old edits get lost when new edited are prompted" (`10.1145_3706598.3714259`, line 366).
- Keep a manual twin and the final say (measured, n=8): "all participants appreciated the ability to have the final say in any editing decision using LAVE" (`10.1145_3640543.3645143`, line 287).
- Do less when unsure (reasoned): "Autonomous actions should be taken only when an agent believes that they will have greater expected value than inaction for the user" (`10.1145_302979.303030`, line 108).
- The agent never writes the person's words (reasoned): "Interactions cannot evoke GenAI to generate by themselves (no I → G): they are not generators but mediators of specificity" (`10.1145_3772318.3790505`, line 184).
- Highlight what will change, not only what was mentioned (reasoned): "the pulsing feedback matches the elements mentioned in the prompt, which, for complex queries, might differ from the ones that will be modified once the command is executed" (`10.1145_3613904.3642462`, line 336).
- Products (reasoned): Mixar groups each agent turn into one undo step, keeps checkpoints with a revert card, exposes `operations_for_object` to its agent, and locks the viewport's edit keys with a halo during a turn; Unity checkpoints every prompt; v0 and Figma Make hold edits until Apply; Spline uses the ordinary undo stack.

## The Dark Factory today

Read at bevy_dark_factory origin/main `63ab4f72`.

- One way to change anything: a typed operation in one registry with `schema()`, a pure `plan()` (the preview), `commit()` and an undo strategy (`docs/PROJECT.md` §3); 144 operations, 137 in a default build, and 32 MCP tools.
- Tests hold the doors equal: `operations_have_two_front_ends` and `every_operation_has_a_row_in_the_agent_guide` (`docs/PROJECT.md` §7).
- One undo history: the Night Shift's change joins the person's, and Cmd+Z takes back the newest change in effect, whoever made it (`docs/PROJECT.md` §4).
- Every change is followed by the view: the camera eases onto it, touched pieces are ringed, and the status line names the actor (`docs/mcp-tools.md`, "Show your work").
- Point-and-note already exists three times, apart:
  - **Notes**: a person marks cells or placed pieces, writes text and presses Send; an agent claims the note on a lease, works inside a fence of the note area plus one cell, may `note_ask`, then `note_resolve` with operations, assumptions and before/after captures; the person keeps the note or asks for its work undone (`crates/blueprint_model/src/notes.rs`; `docs/mcp-tools.md`, "Working a note").
    A note's `Target` is only `Placement(id)` or `Cell(i32,i32)` (`notes.rs`).
    A note is made in the armed Note tool or by picking a piece, including from the piece's right-click menu (`crates/bevy_dark_factory/src/editor.rs:2165` `note_pick_piece`, `:2205`).
  - **Snips**: Cmd+\ drags a rectangle and takes a one-line note, written under `target/loop/captures/snips/`, not logged and not undoable (`docs/guide/agents.md`).
  - **Feedback reports**: Cmd+Shift+D points at anything on screen (a UI element with its role path and text, an area, the screen, a scene point with its map, cell and placement), Shift+click adds picks, Tab steps the stack, and pairwise relations are computed; they change nothing and start no work (`crates/blueprint_model/src/feedback.rs`; `docs/guide/agents.md`).
- The chrome: ten workspaces with their own dock layouts, a menu bar, workspace strip, toolbar, docks, status band and activity bar (`docs/ui/vision.md` §3-4); principles P1 (one command, many doors), P4 (novice to expert, citing Cockburn 2014), P9 (agent work visible, dismissible, correctable, explained) (`docs/ui/vision.md` §2).
- Hand-back: `blueprint_present` shows a Keep / Undo-all card; View ▸ Pause agent writes refuses every agent write (`docs/mcp-tools.md`).
- What the critic found when it checked the ideas' premises against origin/main (each premise a lens stated and the code contradicts is corrected here):
  - The fence is opt-in and narrow.
    It runs only when an apply call carries the optional `agent` field (`crates/bevy_dark_factory/src/ops_brp.rs:64-68, 2511-2530`), covers 16 operations, all placement, stamp, fill, layout and run (`ops_notes.rs:1152` `FENCED`), and measures only the map's placements, stamps and runs (`ops_notes.rs:1175` `measure`).
    Terrain, volume carves, style pages, rules and library operations are not fenced.
  - The fence does nothing when the agent holds no note, so a person's Release returns the note to Open and lifts the fence rather than stopping the agent (`ops_notes.rs:1271` `fence_refusal`; `crates/blueprint_model/src/notes.rs` `release`).
    Only View ▸ Pause agent writes stops an agent (`night_shift.rs`, `AgentPause`).
  - An oplog `Entry` has no target, note id, turn stamp or agent name; `session` is the editor process, shared by the person's keys and the agent's door (`ops.rs:117-169`).
  - A note's `Resolved.ops` is the list the agent reports at `note_resolve`; the editor does not compute it (`ops_notes.rs`, `TalkParams`).
  - `note_undo_work` undoes only placement and stamp row changes and refuses the rest, and it does not group its steps, so Cmd+Z after a note's work is one step per operation; the hand-back card's Undo all walks any operation and `group_turn` makes it one step (`ops_notes.rs:954` `NoteUndoWork`; `present.rs:929-990`; `editor.rs:413`).
    One undo per note is therefore not true today.
  - The editor already takes its own before and after pictures of each agent turn (`turn_ledger.rs`), runs the project's after-edit checks through the decision model on every agent operation (`after_edit.rs`), and has an unfilled `out_of_area` engine check (`turn_ledger.rs:1172`); snips and reports are attached to the turn record while collecting (`turn_ledger.rs:867-922`).
  - `blueprint_state note=<id>` returns the note's text and reach, every piece within reach (unbounded), the entire palette, the camera pose and every earlier note (`ops_notes.rs:1083`).
  - `Operation::plan()` returns untyped JSON (`ops.rs:877`); the typed place an operation shows is `shows()` (`ops.rs:236-304`).
  - One read of a 50,000-line oplog is 24.8 MB and a 431 ms frame (`oplog_view.rs`, header comment).
  - A volume carve has no id: carves are addressed by list index and their order matters (`crates/blueprint_model/src/volume.rs`).
    A light is a placement with a `bevy_lights` family, not an entity of its own (`ops_light.rs:1-8`).
  - A feedback `Element` pick carries a run-local entity and a role path without sibling indices, and nothing resolves a path back to a node (`crates/blueprint_model/src/feedback.rs:279`); `pairs()` compares surface-pixel rectangles (`feedback.rs:187`).
  - The NOTES list is a section of the Inspector in the right dock (`editor.rs:4049-4052`), while `docs/ui/vision.md:87` draws notes in the bottom dock.
    Zen mode folds that dock (`shell_view.rs:96`), so a note waiting on the person is unseen in Zen.
  - The note box has no widget of its own, and Tab in it toggles `auto` (`editor.rs:2131-2148`).
  - The editor already borrows from Mixar under a procedure pinned at `39b9d27`, with turn checkpoints shipped as `group_turn` (`docs/loop/borrowing-from-mixar.md`); this research read Mixar at `c9a40a0`.

## Ideas

Fifteen raw ideas from four lenses (the Night Shift's interface; human authoring; provenance, undo and the operation log; verification and seeing) were merged into ten, A to J.
A critic checked each against origin/main, and two prior-art searchers checked each against engines and editors and against agentic tools and MCP servers.
Two were dropped (below), eight survive, ranked by the sum of five scores from 1 to 5: Evidence, Novelty (the lower of the two searchers' scores), Vision fit, Leverage, Cost (5 is cheapest).
Evidence breaks a tie; I1 and I2 tie on both, and I1 ranks first because it is the one the critic would build first and it needs no new anchor kinds.

| Rank | Idea | Evidence | Novelty | Vision fit | Leverage | Cost | Sum |
|---|---|---|---|---|---|---|---|
| I1 | The note lives at the object | 4 | 3 | 5 | 5 | 2 | 19 |
| I2 | One pointer for notes, typed anchors | 4 | 4 | 4 | 5 | 2 | 19 |
| I3 | A mandatory, measured fence | 4 | 3 | 5 | 4 | 2 | 18 |
| I4 | A bounded brief at claim | 4 | 3 | 4 | 3 | 3 | 17 |
| I5 | Each object's own history | 3 | 3 | 4 | 3 | 3 | 16 |
| I6 | Operations by target kind for the Night Shift | 3 | 3 | 3 | 2 | 4 | 15 |
| I7 | Warn when work reached outside the scope | 2 | 4 | 4 | 2 | 3 | 15 |
| I8 | Candidates at the object | 4 | 3 | 3 | 3 | 1 | 14 |

Two changes come before any of them, because the critic found that one undo per note is not true today (see "The Dark Factory today").
Both are already recommended in [undo grouping for agent edits](2026-11-28-undo-grouping-for-agent-edits.md), and neither has an issue yet:

- **P0, from its I2 (one atomic undo of a set of ids, used by every walker):** a note's undo is the hand-back walk (`undo_logged` over the note's operations, grouped by `group_turn`), and the placement-only body of `note_undo_work` is deleted.
- **P1, from its I1 (stamp the turn on every oplog line):** every agent `Entry` also carries the id of the note the agent holds, set by the dispatch from the held note and never from the optional `agent` argument.

### I1. The note lives at the object: a pill, a card and a per-note Stop

**Recommended (owner, 2026-11-28).** Owner's annotation: none (checkpoint D unanswered, owner away; the draft selection stands).

**Problem.** A note's question, its Yes and No, Keep, Undo and before/after pictures sit in the NOTES section of the Inspector (`editor.rs:4049-4052`), and the sign at the object is a gizmo rectangle that does nothing (`editor.rs` `draw_notes`).
Zen mode folds that dock (`shell_view.rs:96`), so a Night Shift waiting on a question is unseen exactly when the chrome has receded.
Stop is either the project-wide Pause agent writes or the per-note Release, and Release lifts the fence instead of stopping the agent (critic, `ops_notes.rs:1271`).
Choosing between two pieces of chrome to answer an agent breaks flow (`10.1145_3544548.3580969`), and checking a chat agent's work was "basically impossible" for DirectGPT's interviewees (`10.1145_3613904.3642462`).

**Mechanism and source.** JELLY shows the root and opens detail as a popup where the person points (`10.1145_3706598.3713285`).
Horvitz: act, ask or wait by expected value, and end cleanly (`10.1145_302979.303030`).
Apple's HIG puts edit, undo and retry next to generated content (capture `e1b400557a3b5ad7701bffbba46ee170`).
Mixar locks the viewport's edit keys and breathes a halo around the object while its agent works (`c9a40a0`, behaviour only).

**Sketch.**

- The note's sign becomes a pill at its anchor with a glyph per state: draft, sent, held (breathing), asking, done.
- Clicking the pill opens a card at the anchor: the text, the agent's assumptions, its question with Yes and No, before and after, Keep and Undo this note, and Stop while the note is held.
- The card is non-modal and pinnable, reachable by keyboard (F6 cycles to it), and it is not a toast (`docs/ui/vision.md` P2, P8, P11); it is built on the world-anchored label pattern the editor already has (`compose::place_labels`, `balloon.rs`).
- Stop is a new per-note state that the dispatch consults by the held note (P1): the next agent write under that note is refused with one sentence, and the note becomes Resolved with "stopped by the person" and the operations so far, so Keep and Undo apply to the partial work.
- Undo this note is P0's walk, one Cmd+Z step.
- Release stays as the agent's hand-back; the person's button is Stop.
- Pause agent writes stays as the project-wide switch.
- The Inspector's NOTES rows stay as the index; a row's click frames the anchor and opens its card.
- Both doors call the same operations through the lease-button dispatch (`editor.rs:7035`), so there is one path per action.
- Zen mode keeps pills and cards.

**Why new.** Pinned threads where an agent replies exist on the web (Agentation, Vercel Toolbar), and Figma pins human comments at the object; none ends an agent's work at the object with a Stop that leaves a reviewable partial record, and no engine does it.

**Prior art.** [Figma comments](https://help.figma.com/hc/en-us/articles/360041547593-View-and-manage-comments) (capture `8f4d199e3fe9dd203c382eb8646d6616`); [Agentation MCP](https://github.com/benjitaylor/agentation/blob/main/mcp/README.md) (`73abcb39c08db38b89147a598bee5ef1`); [Vercel Toolbar MCP](https://vercel.com/docs/agent-resources/vercel-mcp/tools/toolbar) (`4bf9135521fcc6ea334e2488b6192206`); [Summer Engine Design Mode](https://docs.summerengine.com/ai-tools/design-mode) (`057bdc5c2b5f0cb5c4bb972990b42958`); [Roblox DevForum request for per-prompt revert](https://devforum.roblox.com/t/script-revert-support-for-mcp-and-assistant-edits/4545404) (`b4e2cf2a01ba3001bbb7e82592fa476c`).

**Test.** Headless, Inspector folded: after `note_claim` and `note_ask`, a card holding the question exists inside the note anchor's screen rectangle, and its Yes writes a `note_answer` line.
A Night Shift three operations into a five-operation note is stopped: its fourth write is refused naming the note, the note is Resolved with exactly the three stamped operations, one Undo this note restores the map byte for byte, and `note_list` no longer offers the note.

**Critic.** Keep, with changes, and the highest value of the ten: needs an anchored popup with P2 care, Stop enforced by the held note, Release kept for the agent, and one door per action.

**Scores.** Evidence 4, Novelty 3, Vision fit 5, Leverage 5, Cost 2.

### I2. One pointer for notes: typed anchors with a Change or Like role

**Recommended (owner, 2026-11-28).** Owner's annotation: none (checkpoint D unanswered, owner away; the draft selection stands).

**Problem.** A note can name only a placed piece or a cell (`notes.rs` `Target`), so terrain, a region, a style area and anything that is not a piece cannot carry a note.
A person who points at two things ("make this match that") cannot say which is to change and which is the model: GazePointAR broke on a second referent (`10.1145_3613904.3642230`), and the same arrow meant context or target in Code Shaping, where 23.2% of sketches needed rework (`10.1145_3706598.3713822`).
Pointing for an agent today goes through three gestures: the armed Note tool, Cmd+\ snips and Cmd+Shift+D reports.

**Mechanism and source.** DirectGPT: the pointing act gives the noun and the words shrink to the verb, with several referents per prompt (`10.1145_3613904.3642462`).
Interaction-Augmented Instruction: interaction carries the referential constraint and never generates by itself (`10.1145_3772318.3790505`).
Mixar resolves a mark on the client when the person commits (`c9a40a0`, behaviour only).

**Sketch.**

- `Target` becomes `Anchor { subject, role }` with `subject` = `Placement(id) | Cell | Region { world rect } | StyleArea(id)` and `role` = `Change | Like`; `NOTES_VERSION` is bumped and older notes migrate (`Notes::parse`).
- The armed Note tool, its toolbar button and its key are deleted: with the select tool, a modifier-held click opens the note box at the pick with a Change anchor, Shift adds anchors, and clicking an anchor's chip flips Change and Like.
- A drag makes a Region anchor; a Cmd+\ snip is that gesture with a picture attached, and snip-as-note (`snip.rs`) is deleted.
- A pick on a UI row that shows a project thing (an Outliner, Inspector or Kit row) resolves to that thing.
- A pick on the editor's own chrome stays a Cmd+D or Cmd+Shift+D report, which starts no work.
- A scene stack (piece over terrain) is stepped with a key other than Tab, because Tab in the note box toggles `auto`.
- The fence refuses a write to a Like anchor.
- Volume carves and the editor's UI nodes are not anchors until carves get stable ids and node paths resolve; lights are placements already.

**Why new.** Multi-select into an agent prompt is standard (Unity Attach, Spline chips, Stagewise, Cursor, Summer Engine Design Mode), but no product gives an anchor a role, and none takes a terrain region or a style area as a note's subject.

**Prior art.** [Unity Assistant Attach](https://docs.unity3d.com/Packages/com.unity.ai.assistant@1.0/manual/unity-object-query.html) (`6a06ae442effc802b49da1c1bad7cc6b`); [Unity Annotate](https://docs.unity3d.com/Packages/com.unity.ai.assistant@2.10/manual/automate/annotation.html) (`de6c9f27b2994aca602a524f21f9102b`); [Summer Engine Design Mode](https://docs.summerengine.com/ai-tools/design-mode) (`057bdc5c2b5f0cb5c4bb972990b42958`); [Stagewise DOM context selector](https://docs.stagewise.io/reference/dom-context-selector) (`ff907cf667247bf8872df283f247d0bb`); [Figma Make annotations](https://www.figma.com/blog/properties-panel-and-annotations-now-in-figma-make/) (`f2a6d4f3b2b8c4126e2214a9479c2b2e`); Blender's active versus selected object (Wayback capture `f35e4ac9a7106dfaacf655f18023cc97`).

**Test.** A note with Change on p1 and Like on p2: an agent `placement_move` on p2 is refused naming the Like anchor, the same call on p1 lands, and a Region anchor drawn by drag survives save and reload.

**Critic.** Keep, with changes: drop the Light, UI-element and `pairs()` parts, defer carve anchors until carves have ids, name every deleted gesture, and avoid Tab.

**Scores.** Evidence 4, Novelty 4, Vision fit 4, Leverage 5, Cost 2.

### I3. The fence is mandatory, measured and widened only by the person

**Recommended (owner, 2026-11-28).** Owner's annotation: none (checkpoint D unanswered, owner away; the draft selection stands).

**Problem.** Words widen scope past the pointer: one book pointed at, "change book to purple", and every book changed (`10.1109_vr59515.2025.00045`).
The fence that should stop this is opt-in, covers 16 placement operations, ignores terrain, carves, style pages and files, and is lifted by Release (critic, `ops_brp.rs:2511-2530`, `ops_notes.rs:1152-1175`).
Nothing shows the person what the Night Shift means to touch before it writes.

**Mechanism and source.** Code Shaping's always-on feedforward of the inferred action and the affected code raised commits by 32.4% (`10.1145_3706598.3713822`).
DirectGPT's host splices the result so an edit outside the target cannot land, and it warns that highlighting what was mentioned is not highlighting what will change (`10.1145_3613904.3642462`).
Horvitz: narrow the action when unsure, ask when it pays (`10.1145_302979.303030`).

**Sketch.**

- The fence applies to every agent write while a note is held, derived from the held note (P1), not from the optional `agent` field, which is deleted.
- The fence measures the effect by trial commit, extending `measure()` from placements, stamps and runs to terrain cells, volume carves and the files an operation writes; it does not annotate 144 schemas.
- Its scope is the note's Change anchors plus the reach the claim order already uses (`Note::reach_rect`), so the margin stays for ordering and has one meaning.
- `note_claim` takes an optional declared write set; the card draws it before the first write, and after resolve it shows declared against measured.
- A write outside the scope is refused with the count and names of the extra things, and the card offers "Widen to N things"; only the person's Allow, a `note_widen` operation with a card door, adds them as anchors.
- The person-placed-piece rule of `docs/mcp-tools.md` becomes a case of this fence.
- Idea J (declarative statements the editor judges before and after) is folded in here: the declared write set can carry up to three declarative statements, and `after_edit.rs` judges them as one more source of turn questions (`turn_questions.rs`); there is no second judge and no `note_understand` operation.

**Why new.** Fences by capability exist (Unity's permission levels, Unreal 5.9's Ask, Read, Edit, Auto and Full, Claude Code's deny, ask and allow rules), and Copilot Workspace let a person edit a file plan before Implement; none derives the fence from what the person pointed at, enforces it on the measured effect, or asks to widen it.

**Prior art.** [Unreal Engine 5.9 release notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-release-notes?lang=en-US) (`d340d388fbec3218f26d3d29671a728e`); [Unity Assistant preferences](https://docs.unity3d.com/Packages/com.unity.ai.assistant@2.15/manual/reference/preference.html) (`5355709d03ccdd15e19e359393189ec0`); [Unity Ask, Plan and Agent modes](https://unity.com/blog/unity-ai-assistant-ask-plan-agent-mode-explained) (`9b87d37eccb7aa6284d3c3e697c8ac35`); [Copilot Workspace](https://github.com/githubnext/copilot-workspace-user-manual/blob/main/overview.md) (`9de978679b6fe5f002fac5c50b6b3536`); [Claude Code permissions](https://code.claude.com/docs/en/permissions) (`7b0e64d4853401e8aa50ae1332a13b98`).

**Test.** Five books, a note on book 3 "change book to purple": the Night Shift's write to book 4 is refused naming it, with the map, terrain and oplog byte-identical; after the person's Allow the same write lands; a carve under a held note that cuts outside its scope is refused, which it is not today.

**Critic.** Keep, with changes: make the fence mandatory and measured, keep the margin for claim order, put the declaration on `note_claim` instead of a new operation, and fold J's statements into the after-edit runner.

**Scores.** Evidence 4, Novelty 3, Vision fit 5, Leverage 4, Cost 2.

### I4. The editor hands the Night Shift a bounded brief at claim

**Recommended (owner, 2026-11-28).** Owner's annotation: none (checkpoint D unanswered, owner away; the draft selection stands).

**Problem.** `blueprint_state note=<id>` returns every piece within reach, the whole palette and every earlier note, with no size bound, and it does not say what the pointed thing is, who last touched it or what it looks like (critic, `ops_notes.rs:1083`).
Agents fail on properties their context does not describe (`10.1145_3640543.3645143`), and finding objects by name is fragile (`10.1145_3613904.3642579`).

**Mechanism and source.** LLMR sends a filtered slice of the scene rather than the whole hierarchy (`10.1145_3613904.3642579`).
BlenderAlchemy without the rendered state lost quality (CLIP 25.7 against 28.2) (`10.48550_arxiv.2404.17672`).
Mixar sends a prose restatement beside the resolved block and never sheds the block (`c9a40a0`, behaviour only); tldraw sends focused, blurry and peripheral shapes (capture `ef9a85ec3343fbaaa6db268c84b21469`).

**Sketch.**

- `blueprint_state note=<id>` returns a brief built when the note is claimed, never stored at Send, so the file format does not change.
- The brief has `focus` (each anchor in full: piece, transform, look, last author from P1's stamps), `near` (id, piece and distance within reach, capped), `far` (counts per kind), `sentence` (one restatement of the anchors and their roles), and the turn ledger's before picture (`turn_ledger.rs`), taken at claim.
- `focus` and `sentence` are never shed; the palette is replaced by the kinds near the anchors.
- The old bundle shape goes in the same change; there is one read path.

**Why new.** Pre-resolved context is common on the web (Cursor, Stagewise, Agentation, React Grab) and Unity assembles project context at send; none is bounded per anchor with last author and a picture for a 3D scene.

**Prior art.** [Cursor Design Mode](https://cursor.com/docs/agent/design-mode) (`0e7bdf894db86255419f3bbed4136bf9`); [Agentation](https://github.com/benjitaylor/agentation) (`03977b262ecf493c7830629c26fffb9f`); [React Grab](https://github.com/aidenybai/react-grab) (`130cb564f9ada83ec3f278ce80231320`); [Unity Ask, Plan and Agent modes](https://unity.com/blog/unity-ai-assistant-ask-plan-agent-mode-explained) (`9b87d37eccb7aa6284d3c3e697c8ac35`).

**Test.** A 2,000-placement map with a note on one wall: the brief is at most 8 KB, `focus` names the wall and its last author, and a scripted Night Shift editing that wall reaches its first apply without calling `blueprint_list_pieces` or reading the oplog.

**Critic.** Keep, with changes: build at claim, bound it, reuse the ledger's picture, and depend on I5's index for history.

**Scores.** Evidence 4, Novelty 3, Vision fit 4, Leverage 3, Cost 3.

### I5. Each object's own history, for the person and the Night Shift

**Recommended (owner, 2026-11-28).** Owner's annotation: none (checkpoint D unanswered, owner away; the draft selection stands).

**Problem.** Nobody can ask what happened to one thing: `blueprint_read_oplog` is a flat list, and an `Entry` names no target, note or turn (critic, `ops.rs:117-169`).
CAD users ask to branch and review history per part rather than per file (`10.1145_3610220`), and AI-Instruments users lost earlier edits (`10.1145_3706598.3714259`).

**Mechanism and source.** Mixar tags each recorded operation with the objects it affected and gives its agent a per-object query (`c9a40a0`, behaviour only).
Metapad's `get_element_history` returns an actor-tagged per-element journal over MCP (capture `b164d07f99ddf3e9155ad71c1c18f962`).
Undo grouping's I5 derives a footprint from the recorded line.

**Sketch.**

- The editor keeps one in-memory footprint index of the oplog, invalidated by the file's stamp, because a read is O(file) (431 ms at 50,000 lines).
- `blueprint_read_oplog` gains `object` (a placement id, a cell or a region) and returns the lines whose footprint touches it, with source, note id (P1) and the note's text.
- Selecting an object shows a strip of at most seven rows: actor, one-line result, the note that caused it, and Undo for that row through P0's walk.
- The Agent workspace's recent-changes list becomes the same query with no filter, so there is one list.

**Why new.** Per-object history ships at version or parametric grain (Figma Compare changes, Maya construction history, Unity and Unreal version control) and Metapad offers an actor-tagged query; none joins each row to the note that caused it at a 3D object with a per-row undo.

**Prior art.** [Figma Compare changes](https://help.figma.com/hc/en-us/articles/15023193382935-Compare-changes-in-Dev-Mode) (`0109c0e70c96363cd966efc6fc828c96`); [Maya construction history](https://download.autodesk.com/global/docs/maya2014/en_us/files/Transforming_objects_Edit_completed_commands_construction_history.htm) (`43befa870e62a28ce284436156ec9218`); [Metapad get_element_history](https://www.metapad.ai/en/docs/api-reference/get-element-history) (`b164d07f99ddf3e9155ad71c1c18f962`); [Promptrail](https://thisalihassan.github.io/promptrail/) (`d0f969d2be7c2687e8b8f205717669c5`).

**Test.** A note on A that touches A and B leaves C's strip empty; A's strip and `blueprint_read_oplog {object: A}` return the same ids; a later nudge by the person appears in both, tagged as the person's.

**Critic.** Keep, with changes: needs the stamp (P1) and a cached index.

**Scores.** Evidence 3, Novelty 3, Vision fit 4, Leverage 3, Cost 3.

### I6. Operations by target kind for the Night Shift

Not recommended.

**Problem.** 144 operations; the unfiltered `blueprint_list_operations` is tens of kilobytes, and the guide's own example spends three list calls and a refusal finding one operation (`docs/mcp-tools.md`).
With the chrome receded, the Night Shift needs the verbs that apply to what was pointed at.

**Mechanism and source.** Unreal MCP's four meta-tools with describe-on-demand (product docs); Cockburn on discovery cost (`10.1145_2659796`).

**Sketch.** `blueprint_list_operations` gains a `kind` parameter (placement, cell, region, style area) that returns the operations whose `shows()` or measured footprint accepts that kind, in the registry's stable order (P5); I4's brief carries that list.
The decaying person-side hints and usage ranking of the raw idea are dropped (P5).

**Why new.** Context menus by selection are standard (Houdini's Tab menu, Photoshop Elements' Contextual Task Bar); sharing that list with the agent is not.

**Prior art.** [Houdini Tab menu](https://www.sidefx.com/docs/houdini/basics/tabmenu.html) (`8372cb29965a5734f4c99e59ec2c9696`); [Photoshop Elements Contextual Task Bar](https://helpx.adobe.com/photoshop-elements/desktop/workspace-and-environment/contextual-task-bar.html) (`217ee42693582158c811110a7003099c`); [Unreal MCP](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?lang=en-US) (`f8867583ce093e2d878aadccc621d356`).

**Test.** For a region, the list contains terrain operations and excludes `placement_add`'s siblings that need an id; the same list appears in the brief.

**Critic.** Keep the agent half only; the schema annotation the lens proposed does not exist on operation schemas.

**Scores.** Evidence 3, Novelty 3, Vision fit 3, Leverage 2, Cost 4.

### I7. Warn at the card when work reached outside the pointed scope

Not recommended.

**Problem.** The person must trust the Night Shift's summary that nothing else changed; `resolve_record` checks only that two capture strings exist (critic, `notes.rs`), and a carve removes whatever solid stands in its path (`docs/mcp-tools.md`).

**Mechanism and source.** DirectGPT's host decides what may land (`10.1145_3613904.3642462`); BlenderAlchemy renders and judges each step (`10.48550_arxiv.2404.17672`).

**Sketch.** At resolve, the editor lists the note-stamped agent changes whose measured footprint (I3) lies outside the scope, fills the existing `out_of_area` check (`turn_ledger.rs:1172`), and shows a warning on the card with "Undo that part"; it does not refuse the resolve and does not hash whole state, which would count the person's own edits.

**Why new.** Screenshot diffs exist (UI Verify, agnt, Unreal's Screenshot Comparison) with the agent or CI as judge; none reports, at acceptance, changes outside what was pointed at.

**Prior art.** [UI Verify](https://uiverify.ai/blog/claude-code-visual-testing) (`73f8f3e2b445555be0e4b071e5781fdc`); [agnt visual regression](https://dev.standardbeagle.com/agnt/guides/visual-regression-testing-ai) (`ecb724d72679895bdf4bb64de7475f2c`); [Unreal Screenshot Comparison](https://dev.epicgames.com/documentation/en-us/unreal-engine/screenshot-comparison-tool-in-unreal-engine) (`a169469a7e5853a5c2d01ef17a13acff`).

**Test.** A note scoped to a gallery whose carve cuts a dais outside the scope resolves with the dais listed under `out_of_area`, and "Undo that part" restores the dais alone.

**Critic.** Keep as a card warning on I3's mechanism; mostly redundant once I3's fence covers carves.

**Scores.** Evidence 2, Novelty 4, Vision fit 4, Leverage 2, Cost 3.

### I8. Candidates at the object, with leave-as-is as candidate zero

Not recommended.

**Problem.** A vague note gets one guess, and the recourse is to undo it and write another; people choose more easily than they instruct (0.74 acceptance with three suggestions against 0.55 with one, `10.1145_3544548.3580969`).

**Mechanism and source.** BlenderAlchemy keeps the pre-edit state as a candidate, and without it results diverged (`10.48550_arxiv.2404.17672`); GenPara's three variants at a clicked part cut prompts from 8 to 2 but doubled session time (`10.1145_3706598.3713502`).

**Sketch.** `note_ask` gains up to three `candidates`, each an operation list, plus candidate zero "leave as is"; the editor previews each without writing, and a pick commits that list as one undo step.
Applying and undoing chains to compare them was rejected: it fights the append-only oplog and its undo guard, and pollutes the shared undo history.

**Why new.** Variations ship as artifacts (Unity Generators, Houdini Wedge, Figma's variation generator, Onlook); none as previewable operation lists with an explicit leave-as-is.

**Prior art.** [Houdini Wedge](https://www.sidefx.com/docs/houdini/nodes/top/wedge.html) (`601d009ef17fcc9b65edbd2b949e395f`); [Unity material generator](https://unity.com/blog/unity-ai-material-generator) (`9f8054281c0976f7bb611d125fbda076`); [Figma variation generator](https://www.figma.com/solutions/variation-generator/) (`85d3d03b00517d060521ae5dfff04e61`); [Onlook](https://github.com/onlook-dev/onlook) (`53c9cfc459730775b617e37746ab1d62`).

**Test.** Three candidates on one wall: map and oplog are byte-identical until a pick, picking the second leaves exactly its operations, and one Cmd+Z restores the wall.

**Critic.** Defer: depends on I1, a typed preview and P0; only operations with a pure `plan()` can be candidates.

**Scores.** Evidence 4, Novelty 3, Vision fit 3, Leverage 3, Cost 1.

## Dropped ideas

- **G. A kept note becomes a verb that replays its operations on a new object**: infeasible as stated, because recorded parameters carry absolute coordinates and ids minted at commit, so replay on another object needs a relative solver; it overlaps the existing composition and stamp operations, and ranking chips by use breaks P5 (critic).
- **J. The editor judges the result against the note**: not a separate idea; the after-edit runner and turn questions already judge each agent turn (`after_edit.rs`, `turn_questions.rs`), so its declarative statements are folded into I3.

## Guidance this contradicts

Read at bevy_dark_factory origin/main `63ab4f72`, `.github` origin/main `93af930`, and `dark-incorporated.github.io` main `1588ac4`.
Nothing here was edited; `/dark-inc-feature-backlog` fixes guidance when ideas are adopted.

- `bevy_dark_factory/docs/ui/vision.md:22` — P2 "Regions do not overlap" — I1 puts a card over the viewport at the object; P2 needs a rule for anchored, non-modal cards.
- `bevy_dark_factory/docs/ui/vision.md:87` — notes in the bottom dock — the code has them in the Inspector, and I1 makes the card at the object the door with the dock row as the index.
- `bevy_dark_factory/docs/ui/vision.md:112` — the Map workspace lists a notes panel — same as above.
- `bevy_dark_factory/docs/loop/borrowing-from-mixar.md:46` — "Anything the person sees is shown on an existing surface" (status, confirm modal, dock panel) — I1 adds a surface at the object; this research also read Mixar at `c9a40a0`, not the pin `39b9d27`.
- `bevy_dark_factory/crates/dark_factory_mcp/src/guide.md:124` (generated into `docs/mcp-tools.md:130`) — the fence applies to an apply "with `agent` set" and is "the note's area plus one cell" — I3 makes it apply to every write under a held note and measure carves, terrain and files.
- `bevy_dark_factory/crates/dark_factory_mcp/src/guide.md:7` (generated into `docs/mcp-tools.md`) — reports and snips are channels apart from notes — I2 folds snips into a note's Region anchor; reports stay apart.
- `bevy_dark_factory/docs/guide/agents.md:219-223` and `:290` — a snip is a separate region with a one-line note, read with `blueprint_list_snips` — I2 makes it a note anchor.
- `bevy_dark_factory/docs/guide/building-maps.md:184-191` — "Snip a region for an agent" — same.
- `bevy_dark_factory/docs/guide/keys.md:55` — Cmd+\ snips an area — same.
- `bevy_dark_factory/docs/guide/keys.md:110` — Zen mode hides everything but the viewport — I1 keeps note pills and cards in Zen.
- `bevy_dark_factory/docs/guide/data-files.md:233-239` — snip images under `target/loop/captures/snips/` — the picture becomes part of a note.
- `bevy_dark_factory/README.md:76` and `crates/bevy_dark_factory/README.md:7,9` — the hero picture shows the snip-then-agent flow — it becomes the note-at-the-object flow.
- `bevy_dark_factory/.omp/commands/build-loop.md:66-67` — `dark_factory_snip` moves to `bevy_fairy` — unaffected for the crop crate; the snip-as-note gesture it serves goes.
- `bevy_dark_factory/docs/loop/focus.md` — no hit on these terms; nothing for the owner.
- `dark-incorporated.github.io/src/crates/bevy_dark_factory/index.md:3,11,30` — uses the retired names and ends its demo on a snip — the names are stale already, and the demo is the flow I2 replaces.
- `dark-incorporated.github.io/src/crates/bevy_dark_factory/guide/agents.md:206-210`, `building-maps.md:185-192`, `keys.md:53,99`, `data-files.md:226-232` — copies of the bevy_dark_factory guide synced by the site (`src/crates/bevy_dark_factory/.synced.json`) — fixed by the next sync once the source changes.
- `.github/docs/fix-loop.md:12,59` — a report points at anything and starts the fix loop — consistent: I2 keeps reports as the developer channel that starts no Night Shift work.

## Alternatives and what would decide them

- **Notes at the object (I1) or a better dock panel.** The sources favour the object (JELLY, DirectGPT, Code Shaping on switching surfaces), but no study measured an at-object agent card in a 3D editor; a timed task of answer, stop and review with the Inspector folded against unfolded would decide it.
- **Roles on anchors (I2) or roles inferred from words.** DirectGPT and the VR study show words override pointing, and GazePointAR and Code Shaping show inference fails on two referents; counting how often real notes carry two referents (from `maps/*.notes.yaml` and the turn ledger) would say whether the role is worth its chip.
- **A fence measured by trial commit (I3) or declared per operation.** Trial commit needs scratch copies of terrain and volume files, and declaring needs 144 schemas annotated; timing a scratch copy of the largest terrain file decides it.
- **The brief at claim (I4) or stored at Send.** Stored is auditable but stale by claim; a measure of how long notes wait between Send and claim decides how stale.
- **Variants as previewed operation lists (I8) or applied chains.** The critic rejected applied chains on the undo guard; previews are limited to operations with a pure `plan()`, and a count of those operations decides how far I8 reaches.
- **The decision model for the judgement folded into I3.** It is over-confident and needs declarative wording; refitting its temperature on this project's labels, which the ledger already collects, would decide whether its verdict can lead the card.

## Method and limits

- Tier: default (at most 15 acquisitions, 10 to 20 close reads, one citation-graph hop, four lenses, three to five recommended).
- Checkpoints A (questions), B (sources), C (synthesis) and D (ideas) were not asked: the owner was away and asked for best judgement, so each checkpoint unanswered (owner away), draft stands.
- Corpus: 15 `recall` queries over the academic, abstracts, web and syntheses stores; 8 `discover` queries, each to every provider and to OpenAlex alone (169 works listed, mostly from OpenAlex and CrossRef); one citation-graph hop from DirectGPT (100 citing works, 91 references), whose citations call was rate-limited once and succeeded on retry.
- Failures: CORE needs an API key; Semantic Scholar was rate-limited; five of the 15 `acquire` calls found no open PDF (ACM returned 403); four of those five came through SciDB, and its fetch of PixelTone timed out after 900 s; `cite` refused one LLMR sentence because of a symbol, so only its first clause is quoted; the Kagi search provider was down, so web searches went through a synthesizing provider and every claim was confirmed on its primary page; Blender's manual returned 403 and was read through the Wayback Machine; the Fortnite (UEFN) docs returned 403 and the Maya Channel Box page failed to fetch, so neither is used.
- Acquisitions: 10 through `acquire`, all converted and read; 4 more through SciDB, queued for conversion and not read.
- Close reads: 20 papers, each with a note whose quotes passed `cite`; the stop reason is the tier's cap of 20.
- Code: Mixar at `c9a40a0`, read for behaviour only (GPL-3.0; nothing copied), while the repo's borrowing procedure pins `39b9d27`; bevy_dark_factory at origin/main `63ab4f72` through `git show`, leaving the loop's clone untouched.
- Web: 13 products surveyed before the lenses, and 58 pages captured by the two prior-art searchers; a few first-survey pages were read but not captured (Cursor's blog, Replit's two design pages, Google's Generative UI post).
- The critic read the code each idea cites; its corrections are in "The Dark Factory today".
- Limits: no source measures an authoring tool with its chrome removed, an at-object agent card in a 3D editor, or note targets beyond meshes; Novelty is judged from searches on 2026-11-28 and can be wrong where a product's docs lag its build.

## Decision (2026-11-28)

- Checkpoint 1 of `/dark-inc-feature-backlog` (which ideas to adopt): checkpoint unanswered (owner away), draft stands.
- Checkpoint 2 (the issue drafts): checkpoint unanswered (owner away), draft stands.
- Adopted, all in `bevy_dark_factory`:
  - I1, the note at the object: [#703](https://github.com/dark-incorporated/bevy_dark_factory/issues/703) (stamp the held note on every agent line), [#704](https://github.com/dark-incorporated/bevy_dark_factory/issues/704) (undo a note in one step), [#707](https://github.com/dark-incorporated/bevy_dark_factory/issues/707) (Stop per note), [#708](https://github.com/dark-incorporated/bevy_dark_factory/issues/708) (pill and card at the anchor).
  - I2, typed anchors: [#705](https://github.com/dark-incorporated/bevy_dark_factory/issues/705) (anchors with a Change or Like role), [#709](https://github.com/dark-incorporated/bevy_dark_factory/issues/709) (point from the select tool), [#710](https://github.com/dark-incorporated/bevy_dark_factory/issues/710) (a snip becomes a region anchor).
  - I3, the fence: [#706](https://github.com/dark-incorporated/bevy_dark_factory/issues/706) (fence by the held note), [#711](https://github.com/dark-incorporated/bevy_dark_factory/issues/711) (measure terrain, carves and files), [#713](https://github.com/dark-incorporated/bevy_dark_factory/issues/713) (the person widens), [#714](https://github.com/dark-incorporated/bevy_dark_factory/issues/714) (declared against touched).
  - I4, the brief: [#715](https://github.com/dark-incorporated/bevy_dark_factory/issues/715).
  - I5, per-object history: [#712](https://github.com/dark-incorporated/bevy_dark_factory/issues/712) (the oplog by object), [#716](https://github.com/dark-incorporated/bevy_dark_factory/issues/716) (the history strip).
- Not adopted: I6, I7 and I8, which this document did not recommend; no reason from the owner, who was away.
- Prerequisites P0 and P1 come from [undo grouping for agent edits](2026-11-28-undo-grouping-for-agent-edits.md) and are filed here as dark-incorporated/bevy_dark_factory#704 and dark-incorporated/bevy_dark_factory#703; that document has no Decision section and no issues of its own.
- No equivalent issue was open; these closed `bevy_dark_factory` issues built the features the new ones extend and are named for the owner: dark-incorporated/bevy_dark_factory#92, dark-incorporated/bevy_dark_factory#93, dark-incorporated/bevy_dark_factory#135, dark-incorporated/bevy_dark_factory#173, dark-incorporated/bevy_dark_factory#207, dark-incorporated/bevy_dark_factory#269, dark-incorporated/bevy_dark_factory#442, dark-incorporated/bevy_dark_factory#460, dark-incorporated/bevy_dark_factory#461, dark-incorporated/bevy_dark_factory#530 and dark-incorporated/bevy_dark_factory#667.
- The rules these issues make true: [`EDITOR-DESIGN.md`](../EDITOR-DESIGN.md).

## Decision (2026-12-01)

- Checkpoint 1 of `/dark-inc-feature-backlog` (which ideas to adopt): the owner adopted I8, candidates at the object with leave-as-is as candidate zero, in the decision form of the session that planned the UX series, although this document had not recommended it. I7 is not adopted (owner, 2026-12-01; no reason given). I6 had been adopted on 2026-11-30 as [#725](https://github.com/dark-incorporated/bevy_dark_factory/issues/725), and I8's own caveat stands: only operations whose footprint is declared can be candidates.
- Adopted, in `bevy_dark_factory`: I8 as [#745](https://github.com/dark-incorporated/bevy_dark_factory/issues/745), which waits for [#737](https://github.com/dark-incorporated/bevy_dark_factory/issues/737) (every operation declares its footprint).
- The owner decided [#732](https://github.com/dark-incorporated/bevy_dark_factory/issues/732), which #709 left open: a note's anchor may name a library (Kit) piece, through `Subject::LibraryPiece`.
- The rules these issues make true: [`EDITOR-DESIGN.md`](../EDITOR-DESIGN.md).

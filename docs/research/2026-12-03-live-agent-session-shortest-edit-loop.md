# A live agent session in the running Dark Factory: the shortest loop from pointing at something to seeing it change

Written 2026-12-03 at .github commit d543639; nine papers the owner supplied were read and added on 2026-12-04. **Status: findings and proposals, not a decision.** Adopted through /dark-inc-feature-backlog.

Tier: exhaustive (six lenses).
Seed: none; the subject came from the owner's brief and is not in `ideas.md`.
Synthesis: home-still `syntheses` doc_id `3d21b8a2-how-should-a-live-agent-session-omp-or-another-be-tied-into`; the nine papers added on 2026-12-04 are in the addendum `1e66546e-addendum-nine-response-time-progress-and-interruption-papers`.
Guide: [2026-12-03-live-agent-session-shortest-edit-loop.guide.md](2026-12-03-live-agent-session-shortest-edit-loop.guide.md)
Revisits [the point-and-note editor UI](2026-11-28-point-and-note-agentic-editor-ui.md), [diminutive UI design](2026-11-29-diminutive-ui-design-in-game-editor.md) and [undo grouping for agent edits](2026-11-28-undo-grouping-for-agent-edits.md); none of them is edited.

The owner's brief, verbatim: "I want to design a system where the Oh My Pie [omp] or some other agent harness is tied into a live session of the Dark Editor. And kind of like the debug command that I have [Cmd+D], I can click on things and I can send notes to the agent and let it change things to my liking. The idea here is to make the absolute shortest feedback loop between the human seeing something in the game editor and an agent making that change and updating it so that the human can see it."

## The question

How should a live agent harness (omp or another) be tied into a running Dark Factory, so that a person who points at something and sends a note, as the Cmd+D report lets them point and write, sees the change land on screen in the shortest time, and stays in control while it happens?

The research questions:

- **RQ1. The clock.** Where does a pointed-note loop spend its time from the click to the changed pixels, and which waits keep a person's attention on the thing instead of breaking it?
- **RQ2. The hand-off.** How should a note reach a warm, already-running agent session instead of a fresh process (pushed in, pulled by the agent, or typed into its terminal), and what do omp, Claude Code, Zed's Agent Client Protocol and MCP allow, mid-turn included?
- **RQ3. The brief.** What should the editor resolve at the click (the picked node's style rule and file, the picture, the neighbours) so the agent starts at the edit and not at a search, and how much model time does that save?
- **RQ4. The route.** Which routes make a change visible fastest (live style sheet, project data, script reload, hot patch, relaunch with session restore), and how should the editor choose one and show its progress?
- **RQ5. Steering.** While the agent works, what must the person be able to see, queue (a second note), interrupt and undo without leaving the thing, and without the agent taking their keys or their view?
- **RQ6. Prior art.** How do editors and browser tools that send a click and a note to an agent do this, and what did they measure?

## Sources

77 papers were read (28 were already in the home-still corpus, 40 were acquired this run and 9 were supplied by the owner on 2026-12-04, after the first draft) and 129 web and code pages have notes (104 read, 25 reported from a captured page whose text was checked only in part).
`Confidence` is `read` when the passages used were read and cited, and `reported` when a note rests on a captured page read in part.
Papers are named by first author and year, web pages by their title.

| Source | Kind | Where from | Confidence | Relevance |
|---|---|---|---|---|
| Abad et al. 2018: Two Sides of the Same Coin: Software Developers' Perceptions of Task Switching… | paper | doi:10.1145/3210459.3214170 (`10.1145_3210459.3214170`) | read | RQ1, RQ5: Shows what matters is whether people leave their problem state to wait, not raw latency. |
| Alaboudi and LaToza 2021: Edit - Run Behavior in Programming and Debugging | paper | doi:10.1109/vl/hcc51201.2021.9576170 (`10.1109_vl_hcc51201.2021.9576170`) | read | RQ1, RQ4: Shows developers edit and run every one to three minutes, so 55-second builds are normal. |
| Amershi et al. 2019: Guidelines for Human-AI Interaction | paper | doi:10.1145/3290605.3300233 (`10.1145_3290605.3300233`) | read | RQ5, RQ6: Offers human-AI guidelines for auditing the note loop, covering control, feedback and error recovery. |
| Anjum et al. 2026: ProMCP: Profiling Token Flows and Latency Costs in Model Context Protocol–Based… | paper | doi:10.18653/v1/2026.findings-acl.1967 (`10.18653_v1_2026.findings-acl.1967`) | read | RQ1, RQ2: Profiles token flows and latency costs in MCP-based agents, pricing what an MCP hand-off adds to the clock. |
| Balyan and Sharma 2026: Benchmarking the responsiveness of LLM-based agentic systems under controlled… | paper | doi:10.1038/s41598-026-72720-7 (`10.1038_s41598-026-72720-7`) | read | RQ1, RQ5: Shows mid-task notes reset agent plans at a cost independent of edit size. |
| Barbaste et al. 2026: Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents -- A… | paper | doi:10.48550/arxiv.2609.00006 (`10.48550_arxiv.2609.00006`) | read | RQ2: Production harnesses take input pushed through protocols such as ACP, and distinguish steering from follow-up messages. |
| Beaudouin-Lafon 2000: Instrumental interaction | paper | doi:10.1145/332040.332473 (`10.1145_332040.332473`) | read | RQ2, RQ4, RQ5, RQ6: Shows a pointed note should sit beside the picked object and be acknowledged immediately. |
| Bolt 1980: “Put-that-there”: Voice and gesture at the graphics interface | paper | doi:10.1145/800250.807503 (`10.1145_800250.807503`) | read | RQ5, RQ6: Shows that pointing fixes the object while speech fixes the operation, so the editor should resolve the pick. |
| Bruno et al. 2026: Writing Bug Reports for Software Repair Agents: What Information Matters Most? | paper | doi:10.48550/arxiv.2607.09553 (`10.48550_arxiv.2607.09553`) | read | RQ3: Shows a note's brief should lead with the requested change and exact location. |
| Bui 2026: Building Effective AI Coding Agents for the Terminal: Scaffolding, Harness… | paper | doi:10.48550/arxiv.2603.05344 (`10.48550_arxiv.2603.05344`) | read | RQ2: Shows an in-process queue is the best hand-off, though the editor must own a channel. |
| Chen et al. 2025: LocAgent: Graph-Guided LLM Agents for Code Localization | paper | doi:10.48550/arxiv.2503.09089 (`10.48550_arxiv.2503.09089`) | read | RQ3: Shows a pre-built code graph makes localisation a few cheap calls, so the click should hand over resolved structure. |
| Chen et al. 2026: Code with Me or for Me? How Increasing AI Automation Transforms Developer… | paper | doi:10.1145/3772318.3790850 (`10.1145_3772318.3790850`) | read | RQ1, RQ5: Shows per-turn oversight of an agent takes about 12.5 minutes, and hidden agent actions frustrate users. |
| Chen et al. 2026: Comparing Human Oversight Strategies for Computer-Use Agents | paper | doi:10.48550/arxiv.2604.04918 (`10.48550_arxiv.2604.04918`) | read | RQ1, RQ5: Approval prompts on every action catch few errors, so resolving the change before the agent runs works better. |
| Chen et al. 2026: MUSE: An Interactive Meta-Agent for Understanding and Steering LLM-powered Data… | paper | doi:10.1145/3830398.3830529 (`10.1145_3830398.3830529`) | read | RQ1, RQ5: Shows a meta-agent pattern giving live step visibility and mid-turn steering of a running agent. |
| Chen et al. 2026: Worth the Wait? How Response Time and Streaming Shape Judgments of Generative… | paper | doi:10.48550/arxiv.2611.33050 (`10.48550_arxiv.2611.33050`) | read | RQ1, RQ5: Shows streaming versus instant display involves trade-offs, so measure arrival speed and perceived progress separately. |
| Choi et al. 2025: GenPara: Enhancing the 3D Design Editing Process by Inferring Users' Regions of… | paper | doi:10.1145/3706598.3713502 (`10.1145_3706598.3713502`) | read | RQ3, RQ5: Shows picks can carry intent without description, but fewer prompts doubled session time, so measure pixels not prompts. |
| Cornejo et al. 2024: A family of experiments about how developers perceive delayed system response… | paper | doi:10.1007/s11219-024-09660-w (`10.1007_s11219-024-09660-w`) | read | RQ1, RQ4: Shows tolerable delay varies by operation, so one-second reloads need no progress indicator. |
| Cutrell et al. 2001: Effects of instant messaging interruptions on computing tasks | paper | doi:10.1145/633292.633351 (`10.1145_633292.633351`) | read | RQ1, RQ5: Shows relevant messages cost less to read and resume from, and people finish typing before they switch, so a hand-back waits for the gesture. |
| Dabrowski and Munson 2011: 40 Years of searching for the best computer system response time | paper | doi:10.1016/j.intcom.2011.05.008 (`10.1016_j.intcom.2011.05.008`) | read | RQ1, RQ4: Reviews forty years of studies and splits control tasks, which need an immediate response, from conversational ones, where feedback mitigates a wait. |
| Dhanorkar et al. 2026: Human oversight of agentic systems in practice: Examining the oversight work… | paper | doi:10.1145/3805689.3812402 (`10.1145_3805689.3812402`) | read | RQ1, RQ5: Shows people will not watch continuously, so they need a reviewable plan up front and correction without restarting. |
| Doherty and Sorenson 2015: Keeping users in the flow: Mapping system responsiveness with user experience | paper | doi:10.1016/j.promfg.2015.07.436 (`10.1016_j.promfg.2015.07.436`) | read | RQ1, RQ4: Proposes response-time bands in which waits of 10 s to 5 min lose attention and need progress feedback; a framework without data. |
| Fan et al. 2026: An Empirical Study of Harness Design for Coding Agents | paper | doi:10.48550/arxiv.2609.20804 (`10.48550_arxiv.2609.20804`) | read | RQ1, RQ3: Reports planning cuts cost for strong models, and agents rarely fetch optional context, so push it. |
| Ferdowsi et al. 2023: Validating AI-Generated Code with Live Programming | paper | doi:10.1145/3613904.3642495 (`10.1145_3613904.3642495`) | read | RQ2, RQ4, RQ5: Shows live feedback changes how people inspect and judge results rather than how quickly they finish. |
| Grounded Copilot: How Programmers Interact with Code-Generating Models (Barke, James, Polikarpova… | paper | doi:10.1145/3586030 (`10.1145_3586030`) | read | RQ1, RQ5: Shows pointed requests are acceleration needing quiet application, while open remarks are exploration, and interruptions cost flow. |
| Guzdial et al. 2019: Friend, Collaborator, Student, Manager: How Design of an AI-Driven Game Level… | paper | doi:10.1145/3290605.3300854 (`10.1145_3290605.3300854`) | read | RQ1, RQ5, RQ6: Shows how people experienced an AI working alongside them in a level editor, with cautions about control. |
| Harrison et al. 2007: Rethinking the progress bar | paper | doi:10.1145/1294211.1294231 (`10.1145_1294211.1294231`) | read | RQ4: Shows pauses near the end make a wait feel longer and accelerating progress feels faster, so slow, variable stages go first. |
| Heer 2019: Agency plus automation: Designing artificial intelligence into interactive… | paper | doi:10.1073/pnas.1807184115 (`10.1073_pnas.1807184115`) | read | RQ3, RQ5: Shows suggestions seeded from the current focus get used, so picks should resolve context. |
| Horvitz 1999: Principles of mixed-initiative user interfaces | paper | doi:10.1145/302979.303030 (`10.1145_302979.303030`) | read | RQ2, RQ5: Gives a threshold rule for acting or asking first, weighing intent, value and attention cost. |
| Hua et al. 2024: Interactive Speculative Planning: Enhance Agent Efficiency through Co-design of… | paper | doi:10.48550/arxiv.2410.00079 (`10.48550_arxiv.2410.00079`) | read | RQ1: Reports speculation cutting agent latency by roughly 19 to 42 percent, though a build-checked edit transfers imperfectly. |
| Huang et al. 2025: Professional Software Developers Don't Vibe, They Control: AI Agent Use for… | paper | doi:10.48550/arxiv.2512.14012 (`10.48550_arxiv.2512.14012`) | read | RQ1, RQ5: Shows experienced developers steer agents with plans and small chunks, and overreach beyond the picked thing is costly. |
| Hurter et al. 2011: Active progress bars: facilitating the switch to temporary activities | paper | doi:10.1145/1979742.1979883 (`10.1145_1979742.1979883`) | read | RQ4, RQ5: Gives a 36-second waiting threshold and shows most people want automatic return to their prior view. |
| Iqbal and Bailey 2006: Leveraging characteristics of task structure to predict the cost of interruption | paper | doi:10.1145/1124772.1124882 (`10.1145_1124772.1124882`) | read | RQ1, RQ5: Shows forced task switches cost about one second of resumption, less at subtask boundaries. |
| Jiahong 2026: The Empire, Long Divided, Must Unite: Architectural Convergence in Three LLM… | paper | doi:10.48550/arxiv.2608.23953 (`10.48550_arxiv.2608.23953`) | read | RQ2: Shows agent loops are small with middleware seams, so queued notes arrive at tool boundaries. |
| Kadalge 2026: FLOW: Functions as Live Overlays, Without Restart. An Architecture for… | paper | doi:10.5281/zenodo.24411134 (`10.5281_zenodo.24411134`) | read | RQ2, RQ4, RQ5: Describes a preprint on changing running code as live overlays without restart. |
| Kovrigin et al. 2024: On The Importance of Reasoning for Context Retrieval in Repository-Level Code… | paper | doi:10.48550/arxiv.2406.04464 (`10.48550_arxiv.2406.04464`) | read | RQ1, RQ3, RQ4: Argues that reasoning-driven context retrieval matters, supporting a pick that hands the agent its context already resolved. |
| Kumar et al. 2025: Why AI Agents Still Need You: Findings from Developer-Agent Collaborations in… | paper | doi:10.1109/ase63991.2025.00043 (`10.1109_ase63991.2025.00043`) | read | RQ5: Shows people interrupt long or irreversible turns, so tool calls should be visible and risky steps pause. |
| Lehmann et al. 2025: Collaborative Document Editing with Multiple Users and AI Agents | paper | doi:10.1145/3772318.3790648 (`10.1145_3772318.3790648`) | read | RQ2, RQ5, RQ6: Describes a pull-style design with notes as comments and agent output as proposals. |
| Li et al. 2026: ContextBench: A Benchmark for Context Retrieval in Coding Agents | paper | doi:10.48550/arxiv.2602.05892 (`10.48550_arxiv.2602.05892`) | read | RQ3: Shows agents retrieve little of the relevant code, so the brief should carry precise location and neighbours, not length. |
| Liang et al. 2023: A Large-Scale Survey on the Usability of AI Programming Assistants: Successes… | paper | doi:10.48550/arXiv.2303.17125 (`10.48550_arxiv.2303.17125`) | read | RQ2, RQ3, RQ5: Reports users cannot tell which input produced output and want more control. |
| Liu et al. 2023: CoQuest: Exploring Research Question Co-Creation with an LLM-based Agent | paper | doi:10.48550/arxiv.2310.06155 (`10.48550_arxiv.2310.06155`) | read | RQ1, RQ4: Shows a long model wait need not be dead time if people can read, annotate and queue meanwhile. |
| Liu et al. 2026: Dive into Claude Code: The Design Space of Today's and Future AI Agent Systems | paper | doi:10.48550/arXiv.2604.14228 (`10.48550_arxiv.2604.14228`) | read | RQ2: Pushing notes into a live session needs the editor to be the parent process, with hooks as control points. |
| Maglio and Campbell 2000: Tradeoffs in displaying peripheral information | paper | doi:10.1145/332040.332438 (`10.1145_332040.332438`) | read | RQ4, RQ5: Shows continuously animating agent status costs 26-43% of concurrent task throughput, while event-driven status changes cost less. |
| Mark et al. 2008: The cost of interrupted work: more speed and stress | paper | doi:10.1145/1357054.1357072 (`10.1145_1357054.1357072`) | read | RQ1, RQ5: Shows interrupted people work faster at the price of stress and effort, so a clock alone misses the cost. |
| Masson et al. 2023: DirectGPT: A Direct Manipulation Interface to Interact with Large Language… | paper | doi:10.1145/3613904.3642462 (`10.1145_3613904.3642462`) | read | RQ3, RQ5: Shows pre-resolved picks saved about 46 seconds, and that previewing targets, stopping and scoped undo worked well. |
| Miller 1968: Response time in man-computer conversational transactions | paper | doi:10.1145/1476589.1476628 (`10.1145_1476589.1476628`) | read | RQ1, RQ4: Shows feedback budgets vary by action type, from two seconds to tens of seconds. |
| Mozannar et al. 2025: Magentic-UI: Towards Human-in-the-loop Agentic Systems | paper | doi:10.48550/arXiv.2507.22358 (`10.48550_arxiv.2507.22358`) | read | RQ2, RQ5, RQ6: Shows leave-and-return agent sessions need status cues, sparing approvals and visible control handover. |
| Myers 1985: The importance of percent-done progress indicators for computer-human interfaces | paper | doi:10.1145/1165385.317459 (`10.1145_1165385.317459`) | read | RQ4: Shows people prefer a progress indicator during waits, while constant and variable waits were not rated differently. |
| Nah 2004: A study on tolerable waiting time: how long are Web users willing to wait? | paper | doi:10.1080/01449290410001669914 (`10.1080_01449290410001669914`) | read | RQ1, RQ4: Shows a moving sign of work nearly tripled how long people waited the first time, and without it no one waited past 15 s later. |
| Ning et al. 2026: Code as Agent Harness | paper | doi:10.48550/arxiv.2605.18747 (`10.48550_arxiv.2605.18747`) | read | RQ2: Approvals should be treated as durable state on a two-way channel, with interrupt, checkpoint, delegate and defer controls. |
| Pu et al. 2025: Assistance or Disruption? Exploring and Evaluating the Design and Trade-offs of… | paper | doi:10.1145/3706598.3713357 (`10.1145_3706598.3713357`) | read | RQ1, RQ5: Shows an agent should mark where it works, highlight what it touched, and interrupt only at task boundaries. |
| Rein et al. 2018: Exploratory and Live, Programming and Coding: A Literature Study Comparing… | paper | doi:10.22152/programming-journal.org/2019/3/1 (`10.22152_programming-journal.org_2019_3_1`) | read | RQ1, RQ4, RQ6: Separates live programming into evolving, creating and causing effects, guiding the choice of reload route. |
| Riche et al. 2025: AI-Instruments: Embodying Prompts as Instruments to Abstract &amp; Reflect… | paper | doi:10.1145/3706598.3714259 (`10.1145_3706598.3714259`) | read | RQ3, RQ5, RQ6: Shows turning a pointed note into a reusable named instrument is welcomed, though it adds interaction cost. |
| Rombaut 2026: Inside the Scaffold: A Source-Code Taxonomy of Coding Agent Architectures | paper | doi:10.48550/arxiv.2604.03515 (`10.48550_arxiv.2604.03515`) | read | RQ2: Mature coding-agent scaffolds mostly cannot take a note mid-turn, so editors must queue it or attach to event-bus loops. |
| Shen et al. 2025: Interaction-Augmented Instruction: Modeling the Synergy of Prompts and… | paper | doi:10.1145/3772318.3790505 (`10.1145_3772318.3790505`) | read | RQ3, RQ6: Shows the agent should receive selection, artefact context and typed note merged, since the note alone under-specifies. |
| Shneiderman 1983: Direct Manipulation: A Step Beyond Programming Languages | paper | doi:10.1109/mc.1983.1654471 (`10.1109_mc.1983.1654471`) | read | RQ3, RQ5, RQ6: Defines direct manipulation as visible objects, click actions, and incremental, reversible steps. |
| Shneiderman and Maes 1997: Direct manipulation vs. interface agents | paper | doi:10.1145/267505.267514 (`10.1145_267505.267514`) | read | RQ5, RQ6: Shows the person's layer must stay predictable, reversible and responsive, setting the editor's acceptance test. |
| Tan and Nov 2026: Counting the Wait: Effects of Temporal Feedback on Downstream Task Performance… | paper | doi:10.1145/3772318.3790475 (`10.1145_3772318.3790475`) | read | RQ1, RQ4, RQ5: Shows countdowns worsen how a wait feels compared with elapsed time, without changing actual throughput. |
| Tan et al. 2026: The Impact of Response Latency and Task Type on Human-LLM Interaction and… | paper | doi:10.1145/3772318.3790716 (`10.1145_3772318.3790716`) | read | RQ1, RQ4: Shows a one-second reload goes unnoticed while a 57-second model wait needs explicit framing. |
| Tang et al. 2026: Programming by Chat: A Large-Scale Behavioral Analysis of 11,579 Real-World… | paper | doi:10.48550/arXiv.2604.00436 (`10.48550_arxiv.2604.00436`) | read | RQ1, RQ3, RQ5: Shows real sessions are short follow-ups needing the current object, supporting a pre-resolved pick. |
| Tanimoto 2013: A perspective on the evolution of live programming | paper | doi:10.1109/live.2013.6617346 (`10.1109_live.2013.6617346`) | read | RQ4, RQ6: Grades liveness by whether the program keeps running through an edit, and adds levels at which the environment acts on its own. |
| Tesone et al. 2020: Preserving instance state during refactorings in live environments | paper | doi:10.1016/j.future.2020.04.010 (`10.1016_j.future.2020.04.010`) | read | RQ4, RQ5: Shows style reloads are safe, schema changes need migration, and failed structural edits roll back. |
| The Magic of Slow-to-Fast and Constant: Evaluating Time Perception of Progress Bars (Wang, Kang… | paper | doi:10.48550/arxiv.2211.13909 (`10.48550_arxiv.2211.13909`) | read | RQ1, RQ4: Shows decelerating progress bars make waits feel about 13% longer than constant ones. |
| Wang et al. 2024: OpenHands: An Open Platform for AI Software Developers as Generalist Agents | paper | doi:10.48550/arXiv.2407.16741 (`10.48550_arxiv.2407.16741`) | read | RQ2, RQ5: Describes one shared log of actions and observations, making notes appends and undo anchored. |
| Wei et al. 2026: LikeThis! Empowering App Users to Submit UI Improvement Suggestions Instead of… | paper | doi:10.1145/3744916.3787834 (`10.1145_3744916.3787834`) | read | RQ3, RQ4, RQ6: Shows turning a pointed complaint into a proposed change makes reports more actionable. |
| Wu et al. 2025: Are Large Reasoning Models Interruptible? | paper | doi:10.48550/arxiv.2510.11713 (`10.48550_arxiv.2510.11713`) | read | RQ1, RQ5: Shows interrupting a reasoning model costs time and quality, so queue the next note rather than abort mid-turn. |
| Wu et al. 2026: SWE-Together: Evaluating Coding Agents in Interactive User Sessions | paper | doi:10.48550/arxiv.2606.29957 (`10.48550_arxiv.2606.29957`) | read | RQ2, RQ5: Measures steering once per completed agent turn, supporting a turn-gated queue that never wakes the model. |
| Xia et al. 2024: Agentless: Demystifying LLM-based Software Engineering Agents | paper | doi:10.48550/arxiv.2407.01489 (`10.48550_arxiv.2407.01489`) | read | RQ3: Shows that once the file is known a skeleton beats the whole file, so the brief should be compact. |
| Xie et al. 2024: OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer… | paper | doi:10.48550/arxiv.2404.07972 (`10.48550_arxiv.2404.07972`) | read | RQ1, RQ4: Shows perceive-click-screenshot agents are slow and fragile, with success collapsing past about three minutes, so a poor route. |
| Xie et al. 2024: WaitGPT: Monitoring and Steering Conversational LLM Agent in Data Analysis with… | paper | doi:10.1145/3654777.3676374 (`10.1145_3654777.3676374`) | read | RQ1, RQ5: Shows long model waits need a growing, inspectable view of applied operations, not a spinner or prose. |
| Yakushev et al. 2026: LLMs are General Asynchronous Agents | paper | doi:10.48550/arxiv.2609.35427 (`10.48550_arxiv.2609.35427`) | read | RQ1, RQ2: Shows writing notes into a memory block the agent reads avoids a new turn. |
| Yan et al. 2026: From Watching to Steering: Enabling Human-Coding Agent Collaboration through… | paper | doi:10.48550/arxiv.2611.04466 (`10.48550_arxiv.2611.04466`) | read | RQ1, RQ5: Shows live per-step traces speed fault finding, and forking keeps validated progress during intervention. |
| Yang et al. 2024: SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering | paper | doi:10.48550/arXiv.2405.15793 (`10.48550_arxiv.2405.15793`) | read | RQ3: Shows giving agents the right place in a compact window beats whole files. |
| Yeh et al. 2009: Sikuli: using GUI screenshots for search and automation | paper | doi:10.1145/1622176.1622213 (`10.1145_1622176.1622213`) | read | RQ3, RQ6: Shows pointing at an interface element by its picture is quicker than naming it, and that matching by pixels fails on themes and hidden elements. |
| Zhai et al. 2026: Revisable by Design: A Theory of Streaming LLM Agent Execution | paper | doi:10.48550/arxiv.2604.23283 (`10.48550_arxiv.2604.23283`) | read | RQ2, RQ5: Shows a second note mid-task costs a conflict scan and discarded steps, favouring reversible actions. |
| Zhang et al. 2024: AutoCodeRover: Autonomous Program Improvement | paper | doi:10.1145/3650212.3680384 (`10.1145_3650212.3680384`) | read | RQ3, RQ4: Shows how localising the target before editing cuts the tokens and steps an agent needs. |
| Ziegler et al. 2026: Direct Manipulation and Natural Language Programming, Together at Last? | paper | doi:10.1145/3839487 (`10.1145_3839487`) | read | RQ3: Shows pairing direct manipulation with language works best when the brief is a structured edit in the editor's operations. |
| Zou et al. 2026: When Users Change Their Mind: Evaluating Interruptible Agents in Long-Horizon… | paper | doi:10.48550/arxiv.2604.00892 (`10.48550_arxiv.2604.00892`) | read | RQ1, RQ5: Shows a mid-task user note costs actions and tokens, so treat it as information plus a check. |
| ACP RFD: v2 Prompt Lifecycle (prompts during active work, cancel) | specification | `6f3710b9` https://agentclientprotocol.com/rfds/v2/prompt | read | RQ2, RQ5: Shows ACP v2 never loses a second note, but it may wait until the next turn. |
| ACP v2 prompt lifecycle: prompt ends at insertion, mid-turn prompts queued | repository | `c76c8884` https://raw.githubusercontent.com/agentclientprotocol/agent-client-protocol/main/docs/protocol/v2/prompt-lifecycle.mdx | reported | RQ2, RQ3: Shows a prompt call can return once the note is inserted, queueing instantly. |
| AG-UI 1.0: Interrupts and Resume (no mid-run channel) | documentation | `a5cf6882` https://docs.ag-ui.com/spec/1.0/basic/patterns/interrupt-resume | read | RQ2, RQ5: Shows stored interrupts survive restarts, but mid-turn notes cannot enter, favouring one warm process. |
| AG-UI 1.0: Run Input | documentation | `6d6430e7` https://docs.ag-ui.com/spec/1.0/basic/run-input | read | RQ3, RQ5: Shows AG-UI resends the whole conversation each request, suiting only replayable threads. |
| AG-UI 1.0: Runs and Steps, cancelled runs | documentation | `19c86723` https://docs.ag-ui.com/spec/1.0/events/lifecycle | read | RQ5: Supplies run, step and cancelled-run terms for a hand-back card showing what happened when work stops. |
| Agent Client Protocol (ACP) – HN thread | forum thread | `5e73f675` https://news.ycombinator.com/item?id=45074147 | reported | RQ2, RQ5: Shows the editor drives the agent and must resolve unsaved-buffer desync itself. |
| Agent Client Protocol - Protocol overview | specification | `f9899f34` https://agentclientprotocol.com/protocol/overview | read | RQ2, RQ5: Shows a common protocol spoken by omp, Gemini CLI and Zed for attaching agents. |
| Agent Client Protocol v1: Elicitation (agent asks the user) | specification | `97bbd378` https://agentclientprotocol.com/protocol/v1/elicitation | read | RQ5: Shows agents can pause and ask users questions inside the editor. |
| Agent Client Protocol v1: Prompt Turn (session/cancel) | specification | `4b1f28d3` https://agentclientprotocol.com/protocol/v1/prompt-turn | reported | RQ5: Defines Stop as one cancel notification, with later input kept and late updates arriving. |
| Agent Client Protocol v1: Session Setup (session/new, session/load, MCP servers) | specification | `3dd2633f` https://agentclientprotocol.com/protocol/v1/session-setup | read | RQ2, RQ4: Shows session resume keeps the agent's model context across an editor relaunch. |
| Agent Client Protocol v1: Transports (stdio, custom, HTTP RFD) | specification | `94faa1c0` https://agentclientprotocol.com/protocol/v1/transports | read | RQ2: Shows ACP has the editor own the agent process, compared with omp RPC and today's terminal typing. |
| Agent Client Protocol: Prompt Lifecycle (v2) | specification | `1ac58127` https://agentclientprotocol.com/protocol/v2/prompt-lifecycle | read | RQ2, RQ5: Shows editors pushing notes into live agents with ordered, acknowledged insertion. |
| Agent Client Protocol: Request Cancellation (v1) | specification | `bd95dc85` https://agentclientprotocol.com/protocol/v1/cancellation | read | RQ2, RQ5: Shows that stopping an agent needs an acknowledged request, final state and checkpoint. |
| Agentation MCP server: annotations to agents | web page | `e5e0869e` https://www.agentation.com/mcp | read | RQ2, RQ3, RQ5: Shows an out-of-band annotation store letting notes reach running agents untyped. |
| ahujasid/blender-mcp README (Blender MCP addon socket bridge) | repository | `71b2e5a1` https://raw.githubusercontent.com/ahujasid/blender-mcp/main/README.md | reported | RQ2, RQ4, RQ5: Shows an app-owned socket server serving several clients, with a main-thread handoff and a guarded viewport pick. |
| Aider scripting / Python API | documentation | `7c7520f6` https://aider.chat/docs/scripting.html | read | RQ2: Shows Aider as a boundary case where starting a fresh process per note is the only option. |
| Anthropic: Fast mode (2.5x output tokens/s, not TTFT) | documentation | `d0875172` https://platform.claude.com/docs/en/build-with-claude/fast-mode | read | RQ1, RQ4: Shows caching cuts time to first token, while fast mode only speeds streaming. |
| Anthropic: Parallel tool use (batching read-only calls lowers latency) | documentation | `da79ee38` https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use | read | RQ1, RQ3: Shows that batching read-only calls saves round trips, so resolving context at click cuts latency. |
| Anthropic: Prompt caching (TTL, write cost, pre-warming TTFT) | documentation | `9a3bbc4f` https://platform.claude.com/docs/en/build-with-claude/prompt-caching | read | RQ1, RQ2: Shows pre-warming leaves only the note as new text, while mid-session tool changes force costly re-prefill. |
| Anthropic: Prompt caching launch (100k-token prompt TTFT 11.5s -> 2.4s) | web page | `8716c9bb` https://www.anthropic.com/news/prompt-caching | read | RQ1, RQ3: Shows prompt caching cut time to first token on a 100k-token prompt from 11.5s to 2.4s. |
| Anthropic: Tool search tool (deferred tool loading, 55k tokens -> 85% less) | documentation | `1bf8a15b` https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool | read | RQ1, RQ3: Shows loading every tool definition inflates turns, so keep edit tools loaded. |
| Apple HIG: Progress indicators | documentation | `0e66b0f7` https://developer.apple.com/design/human-interface-guidelines/progress-indicators | read | RQ4, RQ5: Shows long agent turns should start indeterminate, then become determinate, with cancel costs stated. |
| Bevy 0.17: Hot patching systems in a running app (subsecond + dx) | documentation | `ecc56da0` https://bevy.org/news/bevy-0-17/ | read | RQ1, RQ4: Shows that Rust system code can be patched in a running app in about a second, with limits. |
| Bevy Cargo features: hotpatching, dynamic_linking, file_watcher | repository | `b3a40e41` https://raw.githubusercontent.com/bevyengine/bevy/main/docs/cargo_features.md | read | RQ4: Defines Bevy's three change routes with differing latencies, which the editor should name. |
| Bevy example: hotpatching_systems.rs (dx serve --hot-patch) | repository | `9d5a0696` https://raw.githubusercontent.com/bevyengine/bevy/main/examples/ecs/hotpatching_systems.rs | read | RQ3, RQ4: Shows hotpatching applies non-system code changes in about one second, with visible proof. |
| Bevy: Setup - Enable Fast Compiles (dynamic_linking, lld, mold) | documentation | `35e5cb25` https://bevy.org/learn/quick-start/getting-started/setup/ | read | RQ1, RQ4: Shows build tuning might reach tens of seconds, so it is only a fallback. |
| bevy_brp_mcp README (MCP server over Bevy Remote Protocol) | repository | `1c8fffb5` https://raw.githubusercontent.com/natepiano/bevy_brp_mcp/main/README.md | read | RQ2, RQ4: Shows an existing MCP server already drives a running app, needing no transport. |
| bevy_remote — Bevy Remote Protocol crate docs (0.20.1) | documentation | `d8d88fee` https://docs.rs/bevy_remote/latest/bevy_remote/ | read | RQ2, RQ4: Shows the editor serves the protocol without server push, so note delivery sits above. |
| bevy_simple_subsecond_system: hotpatch Bevy systems at runtime | repository | `b9a18e80` https://github.com/janhohenheim/bevy_simple_subsecond_system | read | RQ4, RQ5: Reports that body-only changes hotpatch quickly, while other changes need a restart. |
| Chrome DevTools MCP (2025) – HN thread | forum thread | `3514366b` https://news.ycombinator.com/item?id=47390817 | reported | RQ2, RQ3: Reports practitioners prefer attaching to running sessions, and brief size drives cost. |
| chrome-devtools-mcp: tool reference | repository | `e19f3b60` https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/tool-reference.md | read | RQ2, RQ3: Shows a pull-style tool set where the agent asks for stable element handles through round trips. |
| Claude Agent SDK: Send messages to a running agent (streaming input, interrupt) | documentation | `bcc2654b` https://platform.claude.com/docs/en/agent-sdk/streaming-vs-single-mode | read | RQ2, RQ5: Shows the Agent SDK supports streaming input and interrupts, setting the steering baseline. |
| Claude Code hooks reference | documentation | `999110e1` https://code.claude.com/docs/en/hooks.md | read | RQ2, RQ5: Gives hooks as a realistic way to attach to an existing Claude Code tab. |
| Claude Code: Checkpointing | documentation | `49f31e05` https://code.claude.com/docs/en/checkpointing | read | RQ4, RQ5: Defines undo points at the prompt, with separate data and conversation restore. |
| Claude Code: How prompt caching works (what invalidates a cache mid-session) | documentation | `8921f2a7` https://code.claude.com/docs/en/prompt-caching | read | RQ2: Shows which mid-session changes break the prompt cache and that a resumed session is warm only within its TTL. |
| Claude Code: Interactive mode | documentation | `8ff9ad9b` https://code.claude.com/docs/en/interactive-mode | read | RQ2, RQ5: Shows Claude Code's split between queueing, sending now and interrupting, plus a take-back rule for unsent input. |
| claude-code-acp README (ACP adapter for Claude Code) | repository | `5827f526` https://raw.githubusercontent.com/zed-industries/claude-code-acp/main/README.md | reported | RQ2, RQ5: Shows queued notes and mid-turn steering are protocol features, and cancel keeps notes. |
| click-to-component: Option+Click a component to open its source | repository | `1a0218b9` https://github.com/ericclemmons/click-to-component | read | RQ3, RQ6: Resolves a pick cheaply to file, line and column for the agent. |
| Cline: Checkpoints | documentation | `9af77057` https://docs.cline.bot/features/checkpoints | read | RQ4, RQ5: Shows checkpointing and review at each agent step gives the undo granularity people want. |
| Codex App Server | documentation | `8d15fe10` https://developers.openai.com/codex/app-server.md | read | RQ2, RQ5: Shows the Codex App Server as the closest architectural match for driving an agent from an editor. |
| Codex App Server: JSON-RPC threads, turns, turn/interrupt | documentation | `b86fe736` https://learn.chatgpt.com/docs/app-server | read | RQ2, RQ5: Shows Codex, omp and ACP converge on start, steer, interrupt and resume verbs. |
| Coding-Solo/godot-mcp README (Godot MCP server) | repository | `70ec396b` https://raw.githubusercontent.com/Coding-Solo/godot-mcp/main/README.md | reported | RQ4, RQ6: Shows each edit spawning a fresh engine process costs a full boot. |
| Connect to the Roblox Studio MCP server / Roblox Creator Docs | documentation | `e67d90c1` https://create.roblox.com/docs/studio/mcp | read | RQ2, RQ4, RQ5: Shows an editor integration that names the target session on every call and prefers screenshots over video. |
| Cursor Help: Agent mode | web page | `74285a0b` https://cursor.com/help/ai-features/agent | read | RQ3, RQ5: Shows an editor selection arriving in the prompt as a ready-made reference, with no latency figures given. |
| Cursor's new visual editor: Right idea, wrong implementation – Nordcraft Blog | blog or article | `06543d12` https://blog.nordcraft.com/cursors-new-visual-editor-right-idea-wrong-implementation | reported | RQ4: Shows deterministic editor changes should skip the model and take the fastest route. |
| Cursor: Agent overview | documentation | `120a3c44` https://cursor.com/docs/agent/overview | read | RQ2, RQ5: Separates queueing, steering and immediate sending, each with different timing guarantees. |
| Cursor: Editing files at 1000 tokens/s (speculative edits, 13x) | blog or article | `96df206e` https://cursor.com/blog/instant-apply | read | RQ4: Shows splitting planning from edit-merging makes the plan the main wait. |
| Cutting the Pipe: Achieving Sub-Second Iteration Times (GDC 2012 slides, Niklas Frykholm) | web page | `f46536a6` https://gwern.net/doc/cs/algorithm/2012-frykholm.pdf | read | RQ1, RQ4: Shows live editors reach sub-second iteration by reloading resources, with slow restart fallback. |
| Dan Luu: Computer latency — what we measured, what we missed | blog or article | `ef6b87e0` https://danluu.com/input-lag/ | read | RQ1, RQ4: Shows that real input-to-screen latency has a floor near 50 ms, so sub-150 ms changes feel instant. |
| Design Mode - Cursor Docs | documentation | `0e7bdf89` https://cursor.com/docs/agent/design-mode | read | RQ3, RQ5, RQ6: Shows a click can send a small payload and cropped picture. |
| Design mode - v0 Docs | documentation | `85750f6f` https://v0.app/docs/design-mode | read | RQ4, RQ5: Shows v0 previewing style edits locally at once while only the durable edit goes to the model. |
| Designing the User Experience of Game Development Tools (Lightbown, 2015; CRC Press) | web page | `lightbow`  | read | RQ1, RQ4, RQ5: Gives one and ten second feedback thresholds and evidence that removing commit steps helps. |
| Devin Desktop Previews (formerly Windsurf Previews) | documentation | `96969407` https://docs.windsurf.com/windsurf/previews | read | RQ2, RQ5: Shows a pick landing in a warm session's input box, visibly accumulating editable context. |
| Dioxus 0.7: Rust hot-patching with Subsecond (release post) | blog or article | `77a98ee6` https://dioxuslabs.com/blog/release-070/ | read | RQ1, RQ4, RQ5: Shows Rust hot-patching that applies only at program-chosen anchor points and prints per-stage build timings. |
| Don't Break the Cache: prompt caching for long-horizon agentic tasks (TTFT 13-31%) | paper (web copy) | `9562918a` https://arxiv.org/html/2601.06007v2 | read | RQ1, RQ2: Reports prompt caching trims first-token latency modestly, working best with tool results uncached. |
| Enter Play mode without domain reload - Unity Manual (6000.6) | documentation | `d5f8d04a` https://docs.unity3d.com/Manual/DomainReloading.html | read | RQ2, RQ4: Shows that skipping rebuilds is fast but breaks the app when state reset is incomplete. |
| Event Timing API (W3C Working Draft, 13 November 2026) | specification | `da42ea88` https://www.w3.org/TR/event-timing/ | read | RQ1, RQ4: Defines a three-part timing vocabulary for instrumenting the loop and choosing routes by cost. |
| Everyone's building async agents, but almost no one can define them – HN thread | forum thread | `2de703b9` https://news.ycombinator.com/item?id=46948533 | reported | RQ5: Gives steering vocabulary and warns that showing agents a queue makes them rush. |
| Figma MCP server: tools and prompts | documentation | `14da1544` https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/ | read | RQ3: Figma's server resolves a pick to node id, outline, tokens, a cropped image and a code mapping. |
| Figma MCP server: Write to canvas (use_figma) | documentation | `399a27d8` https://developers.figma.com/docs/figma-mcp-server/write-to-canvas/ | read | RQ3, RQ4, RQ5: Shows linking a selection starts the agent at the edit, with undo. |
| Flutter: Hot reload | documentation | `e6e8667d` https://docs.flutter.dev/tools/hot-reload | read | RQ1, RQ4, RQ5: Shows one-second hot reload keeping state and retaining old code when edits fail. |
| fxhoudinimcp — MCP server for SideFX Houdini (README) | repository | `fbf05b74` https://github.com/healkeiser/fxhoudinimcp | read | RQ1, RQ4, RQ5: Shows a 50 ms per-call cost makes call count drive latency. |
| Gemini CLI ACP mode | repository | `dc12ad35` https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/cli/acp-mode.md | read | RQ2: Shows Gemini CLI attaches via ACP mode, with no documented push into started sessions. |
| GitHub Docs: Canceling operations and rolling back changes in Copilot CLI | repository | `423bbde5` https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/roll-back-changes | read | RQ5: Shows Copilot CLI separates soft and hard stops and never overwrites later human edits. |
| GitHub Docs: Copilot SDK — Steering and queueing (mode: immediate vs enqueue) | repository | `1243147d` https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/steering-and-queueing | read | RQ2, RQ5: Offers immediate or enqueue modes, moving missed notes to the next queue. |
| GitHub Docs: Managing agent sessions (text) | repository | `82d69b23` https://docs.github.com/en/copilot/how-tos/use-copilot-agents/coding-agent/track-copilot-sessions | read | RQ1, RQ5: Shows that making the session the durable object keeps clients thin, with steering delivered at tool-call boundaries. |
| GitHub Docs: Steering agents in Copilot CLI | repository | `8a2649e3` https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/steer-agents | read | RQ2, RQ5: Shows Copilot CLI defaults to steering rather than queueing, the reverse of Claude Code's terminal. |
| GitHub: Copilot next edit suggestions custom model (latency, cached tokens) | web page | `d1830b10` https://github.blog/ai-and-ml/github-copilot/evolving-github-copilots-next-edit-suggestions-through-custom-model-training/ | read | RQ1, RQ4: Shows in-editor suggestions reach sub-second latency using small cached context and short responses. |
| Godot Free open-source MCP server + addon (Godot forum thread) | forum thread | `ddab0fb1` https://forum.godotengine.org/t/godot-free-open-source-mcp-server-addon/133890 | reported | RQ2, RQ5: Warns that in-process attachment can corrupt data, so session health must be visible. |
| Godot MCP Native README (in-editor HTTP/stdio MCP server, 155 tools) | repository | `dd1bbdea` https://github.com/yurineko73/Godot-MCP-Native | read | RQ2, RQ4, RQ5: Shows an in-editor server needs no bridge, and the agent cannot move selection. |
| Godot MCP Toolkit architecture (editor/runtime split, transport) | repository | `9cbcabe6` https://github.com/NPGameDev/godot-mcp-toolkit/blob/main/docs/architecture/README.md | read | RQ2, RQ5: Defines reads, queued writes and scene-scoped writes to handle clicks during agent mutations. |
| Godot MCP Toolkit README (editor plugin + npm bridge) | repository | `4652003d` https://github.com/NPGameDev/godot-mcp-toolkit | read | RQ2, RQ4, RQ5: Godot's editor-owned socket shares one undo stack, queues mutations with notifications and keeps an audit log. |
| HN thread 44811567 | forum thread | `683c46ca` https://news.ycombinator.com/item?id=44811567 | reported | RQ2, RQ5: Reports developers value pushed selection and review before apply, but human-edit races remain unsolved. |
| HN thread 46801543 | forum thread | `098ddb39` https://news.ycombinator.com/item?id=46801543 | reported | RQ1, RQ4: Reports an engine with an in-process agent loop halving task time, so where orchestration runs affects latency. |
| HN thread 47936312 | forum thread | `8b68d357` https://news.ycombinator.com/item?id=47936312 | reported | RQ5: Shows users dislike focus-stealing agents and accept slower loops to avoid them. |
| https://web.dev/articles/inp | documentation | `594b275d` https://web.dev/articles/inp | read | RQ1, RQ4: Reports acknowledgement should arrive within about 200 ms, since silent Send causes duplicate runs. |
| ISO 9241-110:2020 preview (interaction principles, incl. Table 1) | specification | `ed8d72e2` https://cdn.standards.iteh.ai/samples/75258/83c8cf072187487686645aad04eff40e/ISO-9241-110-2020.pdf | read | RQ2, RQ5: Gives a standards-based requirement that users can interrupt, control pace and see processing status. |
| IvanMurzak Unity-MCP README (AI Game Developer) | repository | `fe97cb3f` https://github.com/IvanMurzak/Unity-MCP | read | RQ2, RQ4, RQ6: Shows a plugin dialling out to the agent, where fewer composable tools cut calls. |
| Laws of UX: Doherty Threshold | web page | `39d2a668` https://lawsofux.com/doherty-threshold/ | read | RQ1, RQ4: Gives a 400 ms budget, so Send work must fit or show progress. |
| Learnable Programming (Bret Victor, worrydream.com) | web page | `4229f5c7` https://worrydream.com/LearnableProgramming/ | read | RQ3, RQ5: Argues a pick needs meaning and visible resolution, not just speed, for correction. |
| Material Design 3: Progress indicators guidelines | web page | `927a4449` https://m3.material.io/components/progress-indicators/guidelines | read | RQ1, RQ4: Shows Material guidance on wait feedback, with nothing under 200 ms and step progress beyond 5 s. |
| MayaMCP README (Maya commandPort MCP server) | repository | `c8c9781e` https://github.com/PatrickPalmer/MayaMCP | read | RQ2, RQ5: Shows that reusing an existing port is cheapest, though it costs an approval click. |
| MCP 2025-06-18 transports: Streamable HTTP, Mcp-Session-Id header | repository | `36da5b8a` https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/docs/specification/2025-06-18/basic/transports.mdx | reported | RQ2, RQ6: Shows session ids and 404s let clients reattach after relaunches. |
| MCP 2026-07-28: Cancellation (notifications/cancelled, stream close) | specification | `94c0f130` https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation | read | RQ5: Shows MCP cancellation stops only a single tool call, so stopping a turn must go through the session protocol. |
| MCP 2026-07-28: Multi Round-Trip Requests | specification | `39e0293c` https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr | read | RQ2, RQ5: Warns that agent questions through the editor's MCP server may not work simply. |
| MCP 2026-07-28: Progress | specification | `623f07a2` https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress | read | RQ4, RQ5: Shows MCP progress covers long tool calls, while turn progress needs the session protocol. |
| MCP 2026-07-28: Streamable HTTP transport | specification | `6e1c66cf` https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http | read | RQ2, RQ5: MCP's streamable HTTP transport makes it a poor channel for pushing a note into a running agent session. |
| MCP for Blender (blender-mcp) README | repository | `d593f340` https://github.com/ahujasid/blender-mcp | read | RQ2, RQ4, RQ5: Shows an app-owned listener, a turn recorder and a main-thread queue. |
| MCP-over-ACP RFD: serve editor tools on the ACP connection, no second endpoint | repository | `5eac49f9` https://raw.githubusercontent.com/agentclientprotocol/agent-client-protocol/main/docs/rfds/mcp-over-acp.mdx | reported | RQ2: Shows serving editor tools over ACP removes address discovery but needs a durable queue. |
| mold: a modern linker (benchmarks) | repository | `675bafe5` https://github.com/rui314/mold | read | RQ1, RQ4: Shows a faster linker saves under a second of a 54.8 s build. |
| Morph: Fast Apply docs (10,500 tok/s merge, 500-line file 8 s) | documentation | `e1587204` https://docs.morphllm.com/sdk/components/fast-apply | reported | RQ4: Shows merge-style apply takes under a second versus eight for rewrites, so model time dominates. |
| NN/g: Progress Indicators Make a Slow System Less Insufferable | blog or article | `c2986c69` https://www.nngroup.com/articles/progress-indicators/ | read | RQ1, RQ4, RQ5: Shows that sub-second waits need no indicator, but longer ones need labels, estimates and stop. |
| NN/g: Response times — the 3 important limits | blog or article | `614484d1` https://www.nngroup.com/articles/response-times-3-important-limits/ | read | RQ1, RQ4: Reports users lose attention after about 10 seconds, making 72.6 s an attention failure. |
| omp Collab: live session sharing | repository | `f1b85c5d` https://raw.githubusercontent.com/can1357/oh-my-pi/main/docs/collab.md | read | RQ2, RQ4, RQ5: Shows a session registry listing which agent sessions exist and are free. |
| omp Extensions | repository | `135b2cff` https://raw.githubusercontent.com/can1357/oh-my-pi/main/docs/extensions.md | read | RQ2, RQ5: Lets an extension steer the existing terminal session without a headless child. |
| omp RPC mode: prompt, steer, follow_up, abort, approvals (protocolVersion 1) | documentation | `29799b9e` https://omp.sh/docs/rpc | read | RQ2, RQ5: Shows RPC mode already supports steering, follow-ups, abort and questions. |
| omp RPC Protocol Reference | repository | `8cd1d422` https://raw.githubusercontent.com/can1357/oh-my-pi/main/docs/rpc.md | read | RQ2, RQ5: Shows omp's RPC mode supports prompt injection, steering, queueing, abort and typed events without any terminal typing. |
| Onlook README (local-first visual editor for code) | repository | `d64dbf37` https://raw.githubusercontent.com/onlook-dev/onlook/main/README.md | reported | RQ3, RQ5: Shows a pick can yield a size-capped locator payload, with steerable mid-turn input. |
| OpenAI Codex CLI reference (queue, steering, resume) | documentation | `1ecdbf2f` https://developers.openai.com/codex/cli/reference | read | RQ2, RQ5: Shows a second process can message a named agent session given its ID. |
| OpenAI: Predicted Outputs (speculative code rewrite latency) | documentation | `cbcbcc5e` https://platform.openai.com/docs/guides/predicted-outputs | read | RQ4: Shows predicted outputs speed up code rewrites, though the text is cut off. |
| OpenAI: Prompt caching (1024-token minimum, TTFT gains) | documentation | `b7033ea3` https://platform.openai.com/docs/guides/prompt-caching | read | RQ1, RQ2: Reports vendor caching promises no latency, so measure it, and warm sessions cost less. |
| OpenCode server | documentation | `b63143aa` https://opencode.ai/docs/server/ | read | RQ2, RQ4, RQ5: Shows a plain HTTP and SSE server lets editors attach to warm sessions. |
| OpenCode Server docs: TUI is a client to one HTTP server; /event SSE; /tui endpoints | repository | `12db8cf4` https://raw.githubusercontent.com/sst/opencode/main/services/site/src/docs/v1/content/server.mdx | reported | RQ2, RQ5, RQ6: Runs one HTTP server with event streaming, per-note steering and composer prefilling. |
| React Grab README | repository | `130cb564` https://github.com/aidenybai/react-grab | read | RQ2, RQ3: React Grab resolves a pick to component plus file, line and column, delivered by clipboard or exported primitives. |
| React Grab: benchmarks | web page | `b98c0e99` https://react-grab.com/benchmarks | read | RQ3: Reports file-and-line picks save 14 to 24 seconds, unless inaccurate pickers cause retries. |
| Rune spike: standalone Rust hot-patching with Subsecond (latency table) | repository | `ef537945` https://github.com/anomalyco/rune/blob/dev/research/08-spike-hot-patch.md | read | RQ1, RQ4: Measures sub-second Rust hot patching, lacking state migration and limited to tip-crate functions. |
| Runtime Compiled C++ for Rapid AI Development (Binks, Jack, Wilson; Game AI Pro, ch. 15) | web page | `gameaipr`  | read | RQ4, RQ5: Shows a compiled change landing in about 1.4 seconds when the rebuild is scoped to the changed file. |
| rustc_codegen_cranelift: Cranelift codegen backend for rust | repository | `933d543b` https://github.com/rust-lang/rustc_codegen_cranelift | read | RQ1, RQ4: Shows the Cranelift backend cuts codegen time by about 30% but remains unstable on macOS with Bevy. |
| Show HN: Onlook – visual-first Cursor for designers – HN thread | forum thread | `9d3b44f0` https://news.ycombinator.com/item?id=44127653 | reported | RQ4, RQ5: Shows users expect click-edit-see to work, so route progress should be visible. |
| Show HN: Stagewise (YC S25) – HN thread | forum thread | `d9f96d7b` https://news.ycombinator.com/item?id=44798553 | reported | RQ2, RQ3: Shows click-to-brief hand-off is an accepted pattern, but the thread says nothing on warm sessions versus fresh processes. |
| Stagewise DOM context selector | documentation | `ff907cf6` https://docs.stagewise.io/reference/dom-context-selector | read | RQ3, RQ6: Shows picked elements resolved to selector, styles and geometry, still leaving source searching. |
| stagewise README (agentic IDE: browser toolbar selection to agent) | repository | `f98aabbc` https://raw.githubusercontent.com/stagewise-io/stagewise/main/README.md | reported | RQ3, RQ4: Shows selections saved as named artefacts with screenshots, sending only changed paths. |
| Streaming vs single mode - Claude Agent SDK | documentation | `021de4a5` https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode | read | RQ2, RQ5: Shows push-in needs a long-lived streaming parent, not a live terminal. |
| Subsecond: hot-reloading library for Rust (README) | repository | `2f0acf72` https://raw.githubusercontent.com/DioxusLabs/dioxus/main/packages/subsecond/README.md | read | RQ4, RQ5: Shows hot patching can rewind state, so anchors belong at turn boundaries. |
| Transcript of "Inventing on Principle" (ezyang blog) | blog or article | `ac9e5ab3` http://blog.ezyang.com/2012/02/transcript-of-inventing-on-principleb/ | read | RQ1, RQ5: Shows measured drills miss the immediate-feedback benchmark by two orders of magnitude. |
| Understanding SC 2.2.1: Timing Adjustable (WCAG 2.2) | specification | `d603c35f` https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html | read | RQ1, RQ5: Shows that unrequested changes should be stoppable, extendable and announced, never closing without action. |
| Unity: Configurable Enter Play Mode (1.5-2.5 s empty, 10-25 s grown, 80-90% reload) | forum thread | `825e1f5a` https://discussions.unity.com/t/configurable-enter-play-mode/763599 | read | RQ1, RQ4, RQ5: Shows most restart time goes on state teardown and rebuild, and skipping the reset broke plugins. |
| Unity: Enter Play mode without domain reload (6000.6) | documentation | `5cbbea3c` https://docs.unity.com/en-us/engine/6000.6/manual/programming-environment/code-reload-serialization/code-reload/code-reloading-editor/domain-reloading.md | read | RQ4, RQ5: Shows Unity skips domain reload for speed, a precedent for fast in-process routes. |
| Unity: MCP Server — connect Claude Code, Cursor and other agents | blog or article | `99d6dcdd` https://unity.com/blog/unity-ai-mcp-how-to-get-started | reported | RQ2, RQ5: Shows approving a client once avoids re-prompting, with an optional relay between agent and editor. |
| Unreal MCP in Unreal Editor (Unreal Engine 5.9 documentation) | documentation | `44c69d5c` https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-mcp-in-unreal-editor | read | RQ2, RQ4, RQ5: Shows Unreal's local agent listener gives instance identity and progress heartbeats on long calls. |
| US20240403568A1 - System and method of providing context-aware authoring assistance - Google Patents | web page | `54f35b8c` https://patents.google.com/patent/US20240403568A1/en | reported | RQ3: Describes resolving picked-thing and person context before the model runs, merged into one brief. |
| US20250077794A1 - Image-to-text large language models (LLM) - Google Patents | web page | `90da6c95` https://patents.google.com/patent/US20250077794A1/en | reported | RQ3, RQ6: Shows a patent pairing a picked image with model-readable features and a side-by-side preview before sending. |
| US20250298586A1 - Integrated design environment in-line generative AI code editor - Google Patents | web page | `323b05dc` https://patents.google.com/patent/US20250298586A1/en | reported | RQ2, RQ3, RQ6: Shows a crowded patent field where the tool writes the prompt. |
| Vite: HMR API | documentation | `8b9ed702` https://vite.dev/guide/api-hmr | read | RQ4, RQ5: Shows Vite modules declare what updates they accept, with a dispose step and a full-reload fallback. |
| web.dev: Measure performance with the RAIL model | documentation | `e0dac1b8` https://web.dev/articles/rail | read | RQ1, RQ4: Shows a click should be acknowledged within 100 ms and longer work needs visible, interruptible progress feedback. |
| web.dev: Optimize long tasks (50 ms yielding) | documentation | `0586637c` https://web.dev/articles/optimize-long-tasks | read | RQ1, RQ4: Shows editor work needs slicing to about 50 ms, yielding to input. |
| Windows/Fluent: Progress controls | documentation | `60d36016` https://learn.microsoft.com/en-us/windows/apps/design/controls/progress-controls | read | RQ4, RQ5: Gives guidance favouring a non-modal bar beside the object, with no indicator for background work. |
| Windsurf/Devin: Cascade (legacy) — queued messages, named checkpoints, reverts | documentation | `1bd5f618` https://docs.windsurf.com/windsurf/cascade/cascade | read | RQ5: Shows a capped run pausing for Continue, and irreversible reverts as anti-pattern. |
| Zed: Agent Panel | documentation | `3b1f98c7` https://zed.dev/docs/ai/agent-panel | read | RQ2, RQ5: Shows foreign-agent editors only queue or hard stop, while following preserves control. |

### Acquired, not yet read

- OrcaLoca: An LLM Agent Framework for Software Issue Localization (`doi:10.48550/arxiv.2502.00350`, `10.48550_arxiv.2502.00350`): converted; arrived after the reading batches closed, not read.
- AgentClick: A Skill-Based Human-in-the-Loop Review Layer for Terminal AI Agents (`doi:10.1145/3786335.3813232`, `10.1145_3786335.3813232`): converted; arrived after the reading batches closed, not read.
- Sketch-n-Sketch: Output-Directed Programming for SVG (`doi:10.1145/3332165.3347925`, `10.1145_3332165.3347925`): converted; arrived after the reading batches closed, not read.
- GesPrompt: Leveraging Co-Speech Gestures to Augment LLM-Based Interaction in Virtual Reality (`doi:10.1145/3715336.3735769`, `10.1145_3715336.3735769`): converted; arrived after the reading batches closed, not read.
- Bidirectional evaluation with direct manipulation (`doi:10.1145/3276497`, `10.1145_3276497`): stored; conversion had not finished when the reading closed.
- Intent Tagging: Exploring Micro-Prompting Interactions for Supporting Granular Human-GenAI Co-Creation Workflows (`doi:10.1145/3706598.3713861`, `10.1145_3706598.3713861`): converted; arrived after the reading batches closed, not read.
- Carbon Design System: Loading pattern (`a30addd4` https://carbondesignsystem.com/patterns/loading-pattern/): captured whole; not read (the scout that found it ran out of reading budget).
- Apple HIG: Loading (`03d54bee` https://developer.apple.com/design/human-interface-guidelines/loading): captured whole; not read (the scout that found it ran out of reading budget).
- MDN: Perceived performance (`eff180fe` https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Performance/Perceived_performance): captured whole; not read (the scout that found it ran out of reading budget).
- Windsurf/Devin: Cascade (legacy) — queued messages, named checkpoints, reverts (`1bd5f618` https://docs.windsurf.com/windsurf/cascade/cascade): captured whole; not read (the scout that found it ran out of reading budget).
- HN thread 46975583 (`d0b71701` https://news.ycombinator.com/item?id=46975583): captured whole; not read (the scout that found it ran out of reading budget).
- HN thread 48548381 (`5a8cbfb9` https://news.ycombinator.com/item?id=48548381): captured whole; not read (the scout that found it ran out of reading budget).
- Gemini CLI headless mode reference (`ab8bc04f` https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/cli/headless.md): captured whole; not read (the scout that found it ran out of reading budget).
- Codex App Server protocol (README) (`ab843418` https://raw.githubusercontent.com/openai/codex/main/codex-rs/app-server/README.md): captured whole; not read (the scout that found it ran out of reading budget).
- Agentation: visual feedback for agents (`a34e1efd` https://www.agentation.com/): captured whole; not read (the scout that found it ran out of reading budget).

### Could not obtain

The owner said paywalled items are not to be chased, so none was pursued by another route.
On 2026-12-04 the owner supplied nine of the twenty-one (Cutrell et al. 2001, Dabrowski and Munson 2011, Doherty and Sorenson 2015, Harrison et al. 2007, Mark et al. 2008, Myers 1985, Nah 2004, Tanimoto 2013 and Yeh et al. 2009); they were read and are in the table above.
The owner decided the other twelve will not be pursued.

- How fast is fast enough? a study of the effects of latency in direct-touch pointing tasks (`doi:10.1145/2470654.2481317`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- Faster progress bars: manipulating perceived duration with visual augmentations (`doi:10.1145/1753326.1753556`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- Liveness in the Age of Agents: Are We Back to Compile-and-Run Cycles? (`doi:10.1145/3801119.3801131`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- Response time and display rate in human performance with computers (`doi:10.1145/2514.2517`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- How live coding affects developers' coding behavior (`doi:10.1109/vlhcc.2014.6883013`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- Towards Liveness in Game Development (`doi:10.1109/cig.2019.8848092`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- Live in the Loop: Rapid Run-time Feedback for Prompts (`doi:10.1145/3772318.3791731`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- Stylette: Styling the Web with Natural Language (`doi:10.1145/3491102.3501931`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- Direct Manipulation Interfaces (`doi:10.1207/s15327051hci0104_2`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- PixelTone: a multimodal interface for image editing (`doi:10.1145/2470654.2481301`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- The Design Space of LLM-Based AI Coding Assistants: An Analysis of 90 Systems in Academia and Industry (`doi:10.1109/vl-hcc65237.2025.00041`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.
- How Much Faster is Fast Enough? (`doi:10.1145/2702123.2702300`): no PDF could be downloaded; Unpaywall, PubMed Central, Semantic Scholar, Europe PMC and CORE offered no open copy.

## What the sources say

Every claim carries one of three labels.
**Measured** means a study or this run measured it, with its n and condition.
**Reasoned** means an inference from sources or from code, not measured.
**Vendor claim** means a maker's own statement or benchmark.
A number keeps the label of its weakest link.
Sources are named by system or authors and year; the `doc_id` in backticks is the home-still id (the first eight characters for a web page).

### RQ1. The clock: from the click to changed pixels

- **The loop is three waits and only one is instrumented** (measured, two drills).
  The three are the editor's acknowledgement, the agent starting, and the model's turn until pixels change.
  The drills took 72.6 s on the style route (model 57.1 s, editor queries 10.6 s) and 88.0 s on the relaunch route (compile 47.8 s, restart 4.5 s, model 33.9 s).
  Both were an agent alone, so the person's half is unmeasured.
  No source times click to changed pixels for a pointed note in any editor (a finding of the search, not a measurement).
- **Acknowledgement and completion are separate budgets** (vendor claim).
  Web guidance splits an interaction into input delay, processing and the next paint (`da42ea88`, `594b275d`), and gives roughly 100 to 200 ms as instant, 1 s as flow and 10 s as the limit of attention (Nielsen, `614484d1`); past that a person needs a step indicator and a signposted way out.
  Unacknowledged input is repeated, and a silent failure reads as broken (`594b275d`).
- **How a wait is shown costs more than its length** (measured).
  A moving peripheral display cost 26 to 43 percent of concurrent editing and an event-driven one 26 percent (Maglio and Campbell 2000, n = 40, `10.1145_332040.332438`): "display motion rather than update feedback dominates performance".
  The same text shown at once instead of streamed lost 25.8 points of decisive votes, and extra waiting bought no credit but cost follow-ups, with the loss concentrated above a median wait of about 55 s (Worth the Wait 2026, 1,005 decisive votes, `10.48550_arxiv.2611.33050`).
- **A visible sign of work buys time, up to a point** (measured, n = 70).
  Without a sign of work, people gave up on a page that never loaded after 13 s on average the first time (median 9 s) and 3.3 s by the third; with a moving bar that gave no estimate they waited 37.6 s (median 22.6 s), then 6.7 s (Nah 2004, `10.1080_01449290410001669914`).
  On the later tries nobody without the bar waited past 15 s: "without indications from the system that it is working, Web users are not willing to wait for more than 15 s".
  It is 2004 web retrieval by students, so it says that a note's turn needs a visible sign of work, not how long a person will wait on an agent (reasoned).
- **The kind of task sets the budget** (reasoned, a review and a framework).
  A review of forty years of studies splits control tasks, for which "immediate response times are necessary", from conversational ones, where "some delays may be necessary to maintain the optimal pacing of the on-going conversation", and reports that "if some type of feedback is provided as the user waits for the system to respond, most of the effects described above can be mitigated" (Dabrowski and Munson 2011, `10.1016_j.intcom.2011.05.008`).
  An industry framework puts waits of 10 s to 5 min in a band where people disengage and switch tasks and progress feedback is necessary: "Flow is broken when there is an interruption to the user's interaction with a technology, such as when there is a system delay that is unacceptable to the user" (Doherty and Sorenson 2015, `10.1016_j.promfg.2015.07.436`).
  For the editor: the camera, a pick and typing a note are control tasks, a note's turn is a conversation, and both drills fall in the band where a person leaves the thing.
- **An interruption costs what its position costs** (measured).
  Resumption took 464, 1,012 and 1,702 ms by where the interruption landed (Iqbal and Bailey 2006, n = 134, `10.1145_1124772.1124882`), and "interrupting tasks at random moments can cause users to take up to 30% longer to resume the tasks".
- **Interruption shows as strain, not time** (measured, n = 48).
  People interrupted every two minutes finished an email task in 20.3 and 20.6 min against 22.8 min without interruption, with no loss of quality, and reported more stress, frustration, time pressure and effort: "people compensate for interruptions by working faster, but this comes at a price" (Mark et al. 2008, `10.1145_1357054.1357072`).
  So a clock on the loop would miss what agent hand-backs cost a person who keeps working (reasoned).
- **A relevant interruption costs less, and people finish typing first** (measured, n = 9).
  Irrelevant instant messages took longer to read and to resume from, and people were slower to switch to a message that arrived while they typed: "interruptions that are relevant to ongoing tasks are less disruptive than those that are irrelevant" (Cutrell et al. 2001, `10.1145_633292.633351`).
- **Showing the work halves "what did it do", and lowers awareness** (measured, n = 18).
  Interpretation fell from 34.5 to 18.7 s with a visible caret and a fading highlight, while reported awareness fell from 6.56 to 4.17 out of 7 (Codellaborator 2025, `10.1145_3706598.3713357`).
- **A note is a follow-up** (measured, 74,998 messages).
  The median session is three messages, and an alignment correction is 8.40 percent of later turns against 0.73 percent of openers (Programming by Chat 2026, `10.48550_arxiv.2604.00436`).
  Real sessions need 1.38 to 2.17 corrective messages per trial across seven models, and user corrections correlate at -0.92 with pass@1 (SWE-Together 2026, 109 tasks, `10.48550_arxiv.2606.29957`).
- **Faster is not uniformly better** (measured).
  Outputs that began at 2 s were rated less thoughtful (5.76 against 6.09 and 6.11) and less useful (6.19 against 6.44) than those at 9 or 20 s, and 26.6 percent noticed the 2 s delay against 81.5 percent at 20 s (Tan et al. 2026, n = 240).
  GenPara cut prompts from 8 to 2 and lengthened sessions from 719.88 to 1,504.20 s with better outcomes (n = 16, `10.1145_3706598.3713502`).
- **What an agent saves is attention, not the clock** (measured, 20 students).
  A person's time was 12.5 min with an agent against 25.1 min with a copilot on correct tasks (p = 0.01), with total elapsed time comparable (Code with Me or for Me 2026, `10.1145_3772318.3790850`).
  Developers followed an agent's run live for 84 percent of prompts and stopped it in 39 percent of responses with more than three tool actions against 9 percent with three or fewer (19 developers, 33 issues, `10.1109_ase63991.2025.00043`).
- **A fresh process is not the cold half** (measured in this run).
  A fresh `omp -p` for a trivial prompt took 1.22 to 2.78 s wall (five runs, Haiku 4.5), with and without skill, rule and language-server discovery.
  The two drills were an agent already running, so the start-up of a fresh process is not inside their 57.1 s and 33.9 s.
  What a warm session saves over a fresh one is the orientation the fresh one repeats (guide, state and brief calls) and the lost conversation; that is unmeasured.

*Still unanswered:* click to changed pixels for a note into a warm session; what a second note costs mid-turn; what the person's verdict costs.

### RQ2. The hand-off: how a note reaches a warm session

- **Warm injection is a property of the harness** (vendor claim, plus one measurement below).
  omp (its RPC mode and its extensions), Codex's app-server (`turn/steer`, `turn/interrupt`), OpenCode's server, the Copilot SDK and the Agent Client Protocol (ACP) take a message into a live session; Aider, `omp -p` and `gemini -p` take one message per process (`8cd1d422`, `135b2cff`, `8d15fe10`, `b63143aa`, `1243147d`, `c76c8884`, `7c7520f6`).
  A source-code study of eleven harnesses found mid-turn entry only in Pi (`steer()` and `followUp()`), Hermes ("mid-turn user steering is spliced into the last tool result behind an anti-injection marker") and OpenCode (the log is the queue); Claude Code and Codex expose blocking hooks without a documented mid-turn user message (measured by reading source, `10.48550_arxiv.2609.00006`).
- **Delivery lands at a boundary, and the boundary is the contract** (vendor claim).
  The Copilot SDK injects an immediate message before the next model request within the current turn, and "Multiple rapid steering messages can degrade turn quality" (`1243147d`).
  A missed steer is demoted to the front of the queue, not lost.
  Acknowledgement is not completion: OpenCode's prompt call "Returns once the message is queued, not when the agent finishes" (`b63143aa`), and ACP v2 ends the prompt at insertion, with "Agents **MUST NOT** reject a prompt only because foreground work is active" (`c76c8884`).
- **Who owns the turn loop decides what steering is possible** (vendor claim).
  Zed: "Steering is only available for the Zed Agent, since Zed can't detect turn boundaries for external agents" (`3b1f98c7`); the claude-code-acp adapter adds `_session/steering` so the harness can say where a turn can be entered (`5827f526`).
  A harness in the person's own tab can be watched through hooks, and a command hook that exits 2 wakes an idle Claude Code session with a system reminder (documented in `999110e1`, not tried).
- **MCP carries editor-to-agent push only on a stream the harness opens** (reasoned from the 2026-07-28 specification, `7345b33e`, `d615a018`).
  A stdio server may not write requests, and may write notifications only for a request in flight or an active `subscriptions/listen`; whether omp subscribes is not stated in anything read.
  Engines converge on one shape: the application owns the listener, the agent is a client, and one mutation runs at a time on the application thread (Unreal "runs tool calls one at a time on the game thread", `44c69d5c`).
- **Measured in this run: an omp extension can push a note into a warm session** (measured, omp 19.4.1, Haiku 4.5; `local://experiment-omp-delivery.md`, summarised in the method section).
  Idle, a note starts a turn 4 to 15 ms after the call and the answer is complete 0.9 s later.
  Mid-turn, `steer` is in the transcript 31 to 33 ms later but moves the running command to the background; `aside` lands when the current command ends; `followUp` lands after the whole run (15 s in the test).
  The call returns at once and says nothing about consumption; the extension sees consumption as a `message_start` event.
- **Pull is the other shape** (vendor claim).
  Agentation hands a click to a running agent by a blocking `agentation_watch_annotations` call with a 10 s window, and "pending deliveries do not survive a restart" (`e5e0869e`).

*Still unanswered:* the arrival time of a steer in a long-context session and in the interactive screen; whether a person can attach to a session they started first and who wins when both write; whether pushability survives a relaunch.

### RQ3. The brief: what a pick should resolve

- **Pointing fixes the referent and words fix the operation** (measured).
  In DirectGPT the pick is the command's noun: tasks took 56 s against 117 s for chat, 46 s of the gap outside the model, and 68 percent of prompts were localised to a selection (n = 12, 288 trials, `10.1145_3613904.3642462`); the authors state that "this whole interaction is considered as one revertible operation".
  Resolving a pointed complaint into three concrete suggestions raised developers' actionability from 58.8 to 70.6 percent (LikeThis! 2026, `10.1145_3744916.3787834`).
- **Resolution to a source location is the lever** (vendor claim).
  A vendor benchmark of 331 element-to-file tasks gave 20.7 s with a picker carrying source data, 30.7 to 31.5 s with component-and-stack pickers, 41.8 to 42.8 s with selector-only pickers, and 45.1 s with no tool; accuracy did not rise with the form of resolution (React Grab, `b98c0e99`).
- **A compact, skeletal brief beats a dump** (measured).
  A skeleton beat the whole file, 58.33 against 53.67 percent (Agentless, `10.48550_arxiv.2407.01489`); a 30-line viewer beat the whole file, 14.3 against 12.7 percent, and the shape of the interface moved SWE-agent from 11 to 18 percent (`10.48550_arxiv.2405.15793`).
  Reasoning level, not context size, drives retrieval precision (r above 0.7 against 0.08, `10.48550_arxiv.2406.04464`).
- **Payloads are bounded and show back** (vendor claim): Onlook caps a turn at 20 KB and ten selections of locators (`d64dbf37`), Figma 48,000 bytes a call (`399a27d8`), Cursor sends one cropped picture plus fixed fields (`0e7bdf89`).
- **Whether to route a precise edit through a model is contested** (reasoned).
  "you not only have to wait for the LLM to apply those changes, you also have to deal with the indeterminism" (Nordcraft, `06543d12`), against Cursor, Onlook and stagewise, which route through it.

*Still unanswered:* what a resolved pick saves when the file is already exact, as in the Dark Factory; whether the picture helps a style-rule edit.

### RQ4. The route: which change reaches the screen fastest

- **Routes span about fifty times** (measured for the editor, vendor claim for the rest).
  Project data is re-read every 0.25 s; the style sheet reloads about a second after a save (stated, not timed, and only from a source checkout); a function-body hot patch took 989 ms median in a spike (`ef537945`), 978 ms in Flutter (`e6e8667d`) and 1.4 s in RCC++; a Rust rebuild is 54.8 s plus a 0.9 s restart.
  On the fastest route the model is the clock: 57.1 of 72.6 s.
- **A running process takes a change only for a class declared in advance** (vendor claim).
  Vite replaces an opted-in boundary (`8b9ed702`), Subsecond re-enters only at anchors (`2f0acf7`), Bevy 0.17 patches system bodies and restarts on a signature change (`ecc56da0`), Unity's play-mode iteration is 80 to 90 percent teardown and skipping it crashed plugins that needed the reset (`825e1f5a`).
  Hot patching of the editor's own library crate reached the screen 0 of 4 times (measured, `hotpatch-spike.md`).
- **A deterministic edit need not go through the model at all** (reasoned): the only way under 10 s on the style route is for the editor to apply the edit itself.
- **Show the route as the kind of wait it is** (vendor claim): an acknowledgement at the next paint, then named steps that turn from indeterminate to determinate (`e0dac1b8`); a countdown raised frustration (Counting the Wait, N = 425), and an active progress bar broke even at about 36 s, with 70 percent wanting an automatic return.
- **A progress display is preferred, and its shape sets how long a wait feels** (measured).
  48 people preferred a query system with a percent-done indicator during 10 s or 1 to 17 s waits (86.1 percent liked it, p = 0.0006) and rated constant and variable waits no differently (p = 0.2046); Myers explains: "When people do not know how long the wait will be, it is impossible for them to schedule a different task of the appropriate duration, or even to relax effectively" (Myers 1985, `10.1145_1165385.317459`).
  Among 22 people judging 5.5 s bars, "participants perceived progress bars with pauses as taking longer to complete", above all near the end, and "accelerating progress was strongly favored" (Harrison et al. 2007, `10.1145_1294211.1294231`); the authors put slow or variable stages first.
  For a note (reasoned): the model's turn is the variable stage and comes first, and a rebuild after it is a long late stage, which the card should name before it starts.
- **Liveness is graded by whether the program keeps running** (reasoned): "In level 4, the computer wouldn't wait but would keep running the program, modifying the behavior as specified by the programmer as soon as changes were made" (Tanimoto 2013, `10.1109_live.2013.6617346`).
  The style route is that, for looks; the relaunch route is an edit, build and run cycle; Tanimoto's higher levels give the environment "one kind of agency", which an agent in the loop supplies at the person's request rather than by prediction.
- **Agent tool calls are rarely the cost** (measured): in custom MCP clients 56 to 72 percent of tokens and 60 to 67 percent of latency went to planning and schema injection, not the call (ProMCP 2026, `10.18653_v1_2026.findings-acl.1967`).
- **A warm session pays in the provider's prompt cache** (vendor claim).
  A 100k-token prompt's first token fell from 11.5 to 2.4 s with caching; the default cache lives 5 minutes and is refreshed on use (`9a3bbc4f`, `8716c9bb`); across 500 agent sessions caching cut cost 41 to 80 percent but the first token only 13 to 31 percent (measured, `9562918a`).

*Still unanswered:* the style sheet's save-to-pixels time, measured; how long Subsecond takes on a 294k-line crate.

### RQ5. Steering: queue, interrupt, undo, and the person's hands

- **Three verbs, not one** (vendor claim): queue means after this turn, steer means at the next boundary inside it, stop means now (Cursor `120a3c44`, Claude Code `8ff9ad9b`, Copilot `8a2649e3`, Codex `8d15fe10`, omp `29799b9e`, OpenCode `12db8cf4`, ACP v2 `c76c8884`).
  Stop is a request with an observable end state (`cancelled`, `interrupted`, `abort_and_restore_queue`).
- **A note does not reset an agent, but costs it thought** (measured).
  Mid-task notes in stateful tasks "do not reset the agent or the environment, and do not invalidate progress already made", success plateaus after about ten post-note actions, and the cost is deliberation tokens (+37.6 to +1,699 per episode), not actions (Interruptible Agents 2026, n = 165 per model, `10.48550_arxiv.2604.00892`).
  A late update cost a reasoning model up to 60 percent accuracy, and inserting into the turn beat starting a new user turn (`10.48550_arxiv.2510.11713`).
  Mid-run redirects often fail in practice: experienced developers stop and re-prompt (17 developers, `10.1145_3805689.3812402`), and one benchmark's simulator is consulted once after each completed agent turn, so the cost of a mid-turn message is unmeasured there (`10.48550_arxiv.2606.29957`).
- **The person's undo is the lever** (measured): "on average participants deleted 60% of all the agent's additions", and a one-click remove-last-turn drove the only measured gain (Morai Maker 2019, n = 84, `10.1145_3290605.3300854`); revisions are cheap when prior steps are reversible, 0.78 against 11.41 wasted acts (`10.48550_arxiv.2604.23283`).
- **Oversight is rarely real-time** (measured): users blocked 29 of 138 bad actions (21 percent) with no difference by strategy, 46 percent of sessions still ended with an uncorrected bad action, and 56 percent of 109 failures were mistimed gates (48 participants, 192 sessions, `10.48550_arxiv.2604.04918`); all 13 observed professionals oversaw planning and generation and 0 of 99 surveyed said agents fit fully autonomous work (`10.48550_arxiv.2512.14012`).
- **A parallel view of the trace helps and a live view of the same trace beats raw logs** (measured, small n): a live operation diagram took a sort-bug task from 33 to 83 percent success and 136.7 to 65.8 s (WaitGPT, N = 12, `10.1145_3654777.3676374`); forking a live trace at a failed step gave 95.0 against 76.0 percent comprehension and 44.0 against 99.7 s per question (`10.48550_arxiv.2611.04466`); MUSE cut task time 35 percent against raw logs (p = .035) and a non-significant 9 percent against a layered baseline (N = 15, `10.1145_3830398.3830529`).
- **Keys and camera stay the person's** (reasoned from the above): out-of-selection, unsolicited output is rejected in four studies.
  The camera in Morai Maker "scrolls to follow each addition, so that the user is aware of any changes to the level".

*Still unanswered:* at what frequency steering degrades quality; which undo granularity people choose when offered all three.

### RQ6. Prior art: point, then note

- **Point-plus-words is settled; the pick must resolve to a referent** (measured and vendor claim).
  A 66-system survey makes the referenced artefact its own paradigm (`10.1145_3772318.3790505`); pickers ship `file:line:column` (React Grab, `130cb564`), selector plus computed styles (`ff907cf6`), or a node id with tokens and a picture (Figma, `14da1544`).
  Unity's UI Toolkit Debugger lists every USS selector matching a picked element (`3067988a`), so the editor-side resolution is standard in engines.
- **Delivery targets a live session** (vendor claim): Devin puts the pick into the current prompt (`96969407`), OpenCode queues a message into a running session and exposes `/tui` drive endpoints (`12db8cf4`), Agentation pulls, and Unreal's editor embeds the MCP server and hosts an assistant panel that speaks ACP to Claude Code, Codex, Cursor or OpenCode (`44c69d5c`).
  The VS Code extension for Claude Code runs a built-in IDE MCP server that "Reads your current selection for @ -mentions", and a message queued while Claude works "keeps the selection you had when you pressed Enter" (`29143b6f`): the selection is pinned at send, not at consumption.
- **Scope is the selection, and one act is one revertible operation** (measured): see DirectGPT and Morai Maker above.
- **Process-per-edit is the counter-example** (vendor claim): the Godot and Blender MCP servers run one tool call at a time on the main thread and give the editor no way to push (`70ec396b`, `71b2e5a1`, `4652003d`).
- **Pointing at an interface element by its picture is older than agents** (measured, n = 12): Sikuli let a person drag a rectangle around an element to search for it or attach a note to it, and a query by picture took 4.02 s to make against 8.58 s by keywords, with no significant difference in relevance (Yeh et al. 2009, `10.1145_1622176.1622213`).
  Matching by pixels is its limit: it suffers from theme changes and "is not applicable to invisible GUI elements"; a pick resolved to its entity and style rule (I1) does not depend on how the element looks (reasoned).

*Still unanswered:* click to changed pixels for a note into a warm session on a current model; what accuracy a GPU-canvas pick reaches.

### What changed after the digests

- Model-side latency notes arrived late: prompt caching (`9a3bbc4f`, `8716c9bb`, `b7033ea3`, `8921f2a7`, `9562918a`), fast apply and predicted outputs, fast mode (up to 2.5 times output speed, not the first token) and tool search (a five-server tool list is about 55k tokens, and deferring it loads three to five tools).
- Claude Code in the person's tab is not unreachable: a hook that exits 2 wakes an idle session (documented, not tried).
- Zed's statement and claude-code-acp's `_session/steering` are reconcilable: plain ACP has no steer verb, and an adapter that advertises one can.
- The React Grab benchmark is the vendor's own and its accuracy does not rise with the form of resolution; read it as evidence that tooling dominates, not that `file:line` is strictly better.
- Two premises of the lens ideas were shown wrong by the critic pass and are corrected in the Ideas section: the drills were not a fresh-process Send, and `build_view.rs:547` is the game's build, not the editor's.
- On 2026-12-04, after the first draft, the owner supplied nine of the twenty-one papers that could not be obtained; they were read and added to RQ1, RQ4 and RQ6 above.
  They add measured support for showing a wait (Nah 2004, Myers 1985, Harrison et al. 2007), the split between control and conversational tasks (Dabrowski and Munson 2011, Doherty and Sorenson 2015), the cost of interruption as strain (Mark et al. 2008, Cutrell et al. 2001), pointing by picture as older prior art (Yeh et al. 2009) and liveness levels (Tanimoto 2013).
  None contradicts a finding, and no idea's score or rank changed; the ideas they bear on (I1, I2, I5) say so.

## The Dark Factory today

Read at `bevy_dark_factory` `f07a676b` (origin/main, 2026-12-02; the source files equal those of the clone at `46b93434`, only two docs differ), `.github` at `d543639` and the workbench (`~/dark-incorporated/.omp`) at `8c8f2aa`.
"Seen running" marks what the guide's stills show: the editor built at `f07a676b` and driven on this Mac with a scratch project.

### Operations, oplog and undo

- One registry of typed operations (plan, commit, undo strategy): a person's click, a key and an agent's MCP call dispatch the same operation (`docs/PROJECT.md:13,30,60`).
- Every apply writes a line to `assets/blueprint/oplog.jsonl` with its operation id; a line written under a note carries the note's id (`docs/guide/agents.md`, "How an edit travels"; `docs/PROJECT.md:76`).
- One undo history: Cmd+Z takes back the newest change in effect, whoever made it, and an agent's turn is one line and one Cmd+Z (`docs/PROJECT.md:80`).
  The in-memory stack starts empty at every launch (`crates/bevy_dark_factory/src/editor.rs:1612`) and exists because "a click writes no log line, so the log cannot say whether somebody touched the map while the agent worked; the stack can" (`editor.rs:487`).
- A log entry's timestamp has seconds precision (`crates/bevy_dark_factory/src/ops.rs:10996-10999`) and a note event's is whole seconds (`crates/blueprint_model/src/notes.rs:300-304`), so a 200 ms acknowledgement cannot be recorded.

### The MCP surface

- 31 tools over stdio, answered through BRP on `BEVY_BRP_PORT` (default 15702).
  Perceive: `blueprint_state`, `blueprint_capture_still`, `blueprint_snip`, `blueprint_decide`, `blueprint_ui_style_inspect`, `blueprint_read_oplog`.
  Act: `blueprint_apply_operation` (with preview and undo), `blueprint_run_command`, `blueprint_frame_view`, `blueprint_relaunch_editor`.
  Hand back: `blueprint_present` (`docs/mcp-tools.md`, generated from the tool descriptions).
- The editor holds no agent logic: "Any agent connected to this server can work a sent note" (`docs/mcp-tools.md:130`).
- `blueprint_ui_style_inspect(x, y)` answers why the interface looks as it does at a pixel: the node's classes, each matching style rule in cascade order with selector, layer, file and line, and what they add up to (`crates/bevy_dark_factory/src/style_inspect.rs:98-108`).
  The agent is told to edit the named file at the named line, and "the editor applies the edit about a second after the save" (tool description).

### How an agent is attached to a live editor today

- The editor's terminal opens an agent tab on request and types `omp -e <folder> '<prompt>'`; another harness is one `terminal_agent_command` line (`docs/guide/agents.md:37-41`).
  Nothing starts by itself (`docs/guide/agents.md:38`): seen running, the terminal pane reads "Agent off" with one "Start agent" button.
- On every launch the editor writes an omp extension, `index.ts`, that reads `DARK_FACTORY_AGENT_TOKEN`, calls the editor's BRP method `blueprint/agent_session` on `session_start`, `session_switch` and `session_shutdown`, and so tells the editor which omp session the tab is in, so the editor can resume it (`crates/bevy_dark_factory/src/terminal_agent.rs:104-146`).
  The extension reports; it receives nothing.
- The editor types into an agent's terminal once: `terminal.write_to_agent` types `/editor-dev` after the agent says hello (`terminal_agent.rs:61,979-994`).
- Option+Cmd+D opens the editor development agent (`bevy_dark_factory/.omp/commands/editor-dev.md`): a style-sheet edit shows about a second after the save, and a Rust edit is built, then `blueprint_relaunch_editor` restarts the editor and restores the omp session in its tab (`docs/guide/keys.md:68`; `docs/mcp-tools.md:253,263`).
  The style sheet is read from the checkout only when the editor runs from one; otherwise base and theme are the compiled copies (`crates/bevy_dark_factory/src/style.rs:1-31`).

### How a pointed note travels today

- **Cmd+D** (about the editor) and Cmd+Shift+D (about a project) write four files under the data folder's `feedback/`: the picks, the note, a picture and the log tail (`docs/guide/agents.md:287`; `docs/mcp-tools.md:331-353`).
  A pick of an interface node records its entity, its rectangle and a path of names, roles and controls, and no style rule (`crates/blueprint_model/src/feedback.rs:277-300`).
  Seen running: Cmd+D draws a banner, "Click what is wrong · Tab or wheel steps the stack · Shift+click adds · Enter describes · Esc cancels", then a dialog "Report to those who make Dark Factory" that says what was picked ("placed piece `armchair`, cell (1, 1)", or for the interface "SplitPane (Sized › FillRegion › Split › SplitPane)").
  With the pointer injected, four picks aimed at one armchair returned the armchair twice, `Scrim` once and `SplitPane` once, and an earlier click returned the pouffe behind it, while the hover card said "Armchair" every time; not tried with a real pointer.
- A capture reaches an agent only when the person types `/fix capture` in omp (workbench `commands/fix.md`, step 3), or when it becomes a GitHub issue the background loop reads (`crates/bevy_dark_factory/src/report_issue.rs:1-30`).
  Nothing hands a capture to the open editor-development tab, and "A report about the editor itself stays a report and starts no Night Shift work" (`docs/EDITOR-DESIGN.md:32`).
- **A map note's Send** starts the project's `agent.yaml` command once per Send, by default `omp -p --model {model} {prompt}`, a fresh process with its output discarded (`crates/blueprint_model/src/note_agent.rs:86-135`; `docs/mcp-tools.md:130`); with no `agent.yaml` it launches nothing, and an agent started by hand finds the note by polling `blueprint_state`.
  A person points with Option+click, types into the Inspector's receipt row (the note box "has no field of its own", `editor.rs:2092-2098`), presses Enter to save a draft (`editor.rs:2918`) and presses `Send all drafts` in the Notes section (`editor.rs:7957`).
- **The note's life, seen running:** a pill stands at the piece with one glyph, `D` drafted, `O` sent, `C` held, `R` resolved.
  The card under it shows, for a draft, the text and `Widen to 1 thing`; for a sent note, `Claim`; for a held note, what the claim declared ("declared to touch armchair, 1 statement", "will hold: ..."), `Renew` and `Stop`, with the piece outlined and "omp holds a note" in the corner; for a finished note, the assumptions, "touched 1 as declared", the before and after pictures, `Keep` and `Undo this note`, and a banner "1 change since you looked" (`crates/bevy_dark_factory/src/note_card.rs:677-684`).
  The fence refused a move that left the note's area: "it touches the margin around the area, on 1 thing outside it: pouffe, so ask the person first with note_ask and go on once they answer; nothing was changed".
- The brief is bounded and built at claim; the claim takes the before picture, deliberately once, so the same frame is not read twice (`crates/bevy_dark_factory/src/turn_ledger.rs:376-394`, NS-20 #715; `docs/EDITOR-DESIGN.md:48`).
  A claim lasts 300 s, and the lease runs out even while a question stands (`crates/blueprint_model/src/notes.rs:931,1295-1306`).
  Two notes whose reach overlaps are worked in send order (`notes.rs:1330-1346`).

### What the loop costs, measured

- Report to proof, two drills by an agent on an M5 MacBook Air: 72.6 s (style route; model 57.1 s, editor queries 10.6 s) and 88.0 s (relaunch route; compile 47.8 s, restart 4.5 s, model 33.9 s) (`~/dark-incorporated/.omp/stats/iterations.tsv`).
- A Rust build is 54.8 s median (incremental), a restart 0.9 s median (4.6 s the first time) (`.omp/docs/baseline.md` B2, B3).
  The build of origin/main for this guide took 4 min 06 s in a detached worktree on the shared target, with the dependencies already built.
- Hot patching of the editor's library crate: no-go, 0 of 4 edits reached the screen; the tip crate patched in about a second (`.omp/docs/hotpatch-spike.md`).
- The editor re-reads project data every quarter second (`docs/PROJECT.md:119`); the style sheet's "about a second" is stated, not timed (`docs/fix-loop.md`, "Where the numbers come from").
- The person's half, the verdict and a "not fixed" reply, is designed, not measured: both drills had no human reply (`docs/fix-loop.md:120-122`).
- Measured for this research: a fresh `omp -p` for a trivial prompt is 1.22 to 2.78 s wall (five runs), and an omp extension delivers a note into a running session in 4 to 33 ms (see Method and limits).

### Known gaps that bear on the subject

- omp mounts the editor's tools as `xd://` routes and the model sometimes writes the route as a function name, which omp refuses; nothing in the editor changes what the model writes (`docs/PROJECT.md:106`, BM-11).
- The editor crate is 294,204 lines at `198b82ae` and unaudited; two copies of each tool's parameters are kept in step by a source-text ratchet (`docs/PROJECT.md:96,98`).

## Ideas

Eleven ideas survived a critic and prior-art pass, in rank order: the sum of five scores from 1 to 5 (Evidence, Novelty, Vision fit, Leverage, Cost; 5 is cheapest), Evidence breaking a tie, then Leverage.
The subagents that should have run the pass hit their model's weekly usage limit, so the parent ran it on the twelve strongest of twenty merged ideas (the owner's choice, 2026-12-03); eight were not reviewed (see Dropped ideas).
Code was read at `f07a676b`; every "holds" and "wrong" below was checked against it.
Ideas 3 and 9 are rivals: two ways to do one job, so under the owner's one-path rule at most one is built.
The owner ticked all eleven at Checkpoint D; both rivals stand as recommended and the choice between them is recorded under Alternatives.

### I1. A pick on the editor's own interface is resolved at the click, to its style rule, file, line and route

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).

- **Problem.** A Cmd+D pick of an interface node holds an entity, a rectangle and a path of names, roles and controls, and nothing about the rule that draws it (`crates/blueprint_model/src/feedback.rs:277-300`), although `blueprint_ui_style_inspect` names the rule, file and line at any pixel (`style_inspect.rs:98-108`).
  The agent repeats the lookup, and a capture cannot say which route its fix would take.
  A picker with source data resolved an element to its file in 20.7 s against 45.1 s with no tool (vendor claim, `b98c0e99`), and DirectGPT's pointed noun saved 46 s outside the model (measured, n = 12).
- **Mechanism.** React Grab resolves a picked element to `file:line` at the click (`b98c0e99`), stagewise serialises it to a file the agent reads (`f98aabbc`), Unity's UI Toolkit Debugger lists the USS selectors that match a picked element (`3067988a0cec97f98d35f87c619409e7`).
  Adapt: resolve once, at the pick, into the record the editor writes.
- **Sketch.** When the person clicks in Cmd+D, the editor calls the style inspector for that node with `art: false` (no hidden frames) and stores `resolved: {classes, rules: [{selector, layer, path, line, sets}], route}` beside the pick in the capture's JSON.
  `route` is `style` when the winning rule's file is in the editor's style folder and the editor runs from a checkout (about a second, stated, untimed), `relaunch` otherwise (54.8 s plus 0.9 s, measured), and absent for a world pick, which already has a brief.
  The dialog shows one line, "this is drawn by `style/editor.yaml:112`; a change shows in about a second".
  An older record reads as unresolved; `blueprint_feedback_list` returns the new field.
- **Why new.** The resolution and its priced route live in the filed capture, so a Cmd+D arrives as a work order and not a description.
- **Test.** A pick on a chrome chip must record the rule line that a manual `blueprint_ui_style_inspect` names, with `route: style`; a pick on Rust-drawn words must carry `route: relaunch` and a `resolved` that says where it stopped.
- **Prior art.** Pick to source location is standard in web tools (React Grab `b98c0e99`, stagewise `f98aabbc`, Figma's selection context `14da1544`) and in engines (Unity's UI Toolkit Debugger, `3067988a0cec97f98d35f87c619409e7`); pricing the route inside the record is not found.
- **Critic.** Keep with changes.
  Resolve at pick time without the art read, which hides the node for about six frames; chrome picks only, since a map piece already has a brief.
  Premises hold: `feedback.rs:277-300`, `style_inspect.rs:98-108`, `report.rs:1504` (where the four files are written).
  Size S; owner `bevy_dark_factory` (`report.rs`, `style_inspect.rs`).
- **Scores.** Evidence 4, Novelty 2, Vision fit 5, Leverage 4, Cost 4; sum 19.
- **Read after scoring (2026-12-04).** Sikuli measured pointing at an interface element by its picture at 4.02 s against 8.58 s by keywords (n = 12) and named theme changes and hidden elements as its limits, which a pick resolved to its entity and rule avoids (`10.1145_1622176.1622213`); the score is unchanged.

### I2. The editor stamps the whole loop in the record, from the click to the verdict

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).

- **Problem.** The loop's only numbers are the agent's: 72.6 s and 88.0 s are markers minus the owner's message.
  Nothing stamps the click or Send: an oplog entry's time has seconds precision (`ops.rs:10996-10999`) and a note event's is whole seconds (`notes.rs:300-304`), so the 200 ms acknowledgement the web guidance asks for cannot be recorded.
  The person's half is designed, not measured (`docs/fix-loop.md:120-122`).
- **Mechanism.** W3C Event Timing splits an interaction into input delay, processing and the next paint (`da42ea88`), and INP keeps acknowledgement apart from completion (`594b275d`).
  Resumption costs 464, 1,012 or 1,702 ms by where an interruption lands (measured, `10.1145_1124772.1124882`), which is why a hand-back card is held until the gesture ends, so the hold must be subtracted.
- **Sketch.** Operation log entries and note events gain `at_ms`; an older line reads as absent.
  Six marks per note: picked (`note_add`), sent (`note_send`; the pill is the acknowledgement), claimed, first write (the first applied line under the note), first changed pixels (the first readback whose fingerprint differs from the claim frame) and the verdict (`note_keep` or the undo line; `asked_ms` stamped at the card's first unheld frame, `answered_ms` at the press).
  `blueprint_state note=` and `blueprint_read_oplog {note}` carry them; the card prints those it has.
- **Why new.** No editor stamps the person's gesture and the agent's delivery on one clock, per note, in the project record.
- **Test.** Send a scripted note: fail if any mark is missing, if sent minus picked exceeds 100 ms, if first pixels precede the first write, or if a card held for 2 s during a drag is counted in the verdict's latency.
- **Prior art.** Browsers time pages (`da42ea88`, `594b275d`); Claude Code and Copilot expose per-turn metrics; no editor stamps a pointed note.
- **Critic.** Keep.
  Additive fields; first pixels use the frame fingerprint `blueprint_capture_still` already returns; premises hold.
  Size S to M; owners `blueprint_model` (note events) and `bevy_dark_factory` (oplog entry).
- **Scores.** Evidence 4, Novelty 3, Vision fit 5, Leverage 3, Cost 4; sum 19.
- **Read after scoring (2026-12-04).** Interrupted people worked faster and reported more stress (Mark et al. 2008, n = 48, `10.1145_1357054.1357072`), so the marks time the loop and not its strain; people finish typing before they switch to a message, and a relevant one costs less (Cutrell et al. 2001, n = 9, `10.1145_633292.633351`), which supports holding the card until the gesture ends; the score is unchanged.

### I3. Send posts the note into the omp already open in the terminal tab, through the extension the editor already writes

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).
Rival of I9; the lens idea of an RPC-mode tab is dropped and its delivery rows are folded in here.

- **Problem.** With an `agent.yaml` command, Send starts a fresh `omp -p` with its output discarded (`note_agent.rs:112-135`); without one it starts nothing and no agent is woken.
  A warm omp session may already sit in the terminal tab, and the editor already writes an extension into every launch that reports the tab's session id over BRP (`terminal_agent.rs:104-146`).
  The editor types into that tab only once, to type `/editor-dev` (`terminal_agent.rs:994`), which VISION goal 2 ("no key-stroke synthesising") rules out as a general way to deliver.
  A capture reaches an agent only when the person types `/fix capture`.
  Measured in this run: a fresh `omp -p` costs 1.22 to 2.78 s before the model starts, so the warm session's gain is the context it holds and the person's view of it, not process start.
- **Mechanism.** An extension in a running omp session calls `pi.sendUserMessage(text, {deliverAs})` (web `135b2cff`) and, measured here (omp 19.4.1, Haiku 4.5): idle, the turn starts 4 to 15 ms later and the answer is complete 0.9 s after; mid-turn, `steer` is in the transcript 31 to 33 ms later but moves the running command to the background, `aside` lands when the current command ends (2.8 s in the test) and `followUp` after the whole run (15 s).
  OpenCode's `/tui/*` and `delivery: steer|queue` (`12db8cf4`), the Copilot SDK (`1243147d`) and Codex's `turn/steer` (`8d15fe10`) do the same job for their own harnesses.
- **Sketch.** The `index.ts` the editor writes gains one handler that polls a new BRP method, `blueprint/agent_inbox`, with the tab's token, for the oldest sent note not yet delivered to this session.
  It calls `sendUserMessage("Work note n1 (brief: blueprint_state note=n1).", ...)` with `followUp` when idle and `aside` when mid-turn, never `steer` by default, and acknowledges when a `message_start` event shows the text.
  The editor stamps `queued`, `delivered` and `stopped` as rows in the log (the part kept from the RPC-tab idea), and the card reads "next edit" or "after this turn".
  The card's Stop also calls `ctx.abort()` through the extension.
  With no agent in the tab, Send says `Start agent` and starts no process; `agent.yaml`'s launch command is removed (one path, no fallback).
- **Why new.** The editor owns both ends, the note and the extension inside the warm session, so delivery has an acknowledged state and no second process.
- **Test.** With omp idle in the tab, one Send starts no process and the extension acknowledges within 1 s; the session's next model call names the note.
  With the agent mid-turn, the note arrives at the next step and the card says `next edit`.
  With no agent in the tab, Send starts nothing and says so.
- **Prior art.** Agentic tools 3: OpenCode, the Copilot SDK and Codex deliver into a running session for their own harness; editors 4: Unreal's assistant panel speaks ACP to Claude Code, Codex, Cursor or OpenCode but the person types in the panel (`44c69d5c`).
- **Critic.** Keep with changes.
  Premises hold: the extension and its token (`terminal_agent.rs:104-146`), the single `write_to_agent` (`:994`), the launch (`note_agent.rs:112-135`), and the extension API names present in the installed omp binary.
  Hidden costs: `steer` backgrounds a running command (measured), so it is not the default; removing the `agent.yaml` launch breaks projects that rely on it; one adapter per harness, so only omp now.
  Not tried: the interactive terminal screen, a long context, a real `cargo build` in flight.
  Size M; owner `bevy_dark_factory` (`terminal_agent.rs`, `ops_brp.rs`, the note card).
- **Scores.** Evidence 4, Novelty 3, Vision fit 4, Leverage 4, Cost 3; sum 18.

### I4. A correction goes from the finished note's own card

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).

- **Problem.** A finished note's card offers only Keep and Undo this note (`note_card.rs:683`).
  "Not quite" means pointing again and retyping.
  The median session is three messages and later turns are corrections that need the current object: alignment correction is 8.40 percent of later turns and 0.73 percent of openers (measured, 74,998 messages, `10.48550_arxiv.2604.00436`); 60 percent of one in-editor agent's additions were deleted (measured, `10.1145_3290605.3300854`).
- **Mechanism.** DirectGPT keeps the pointed object as a reusable slot and makes one interaction one revertible operation (`10.1145_3613904.3642462`); a correction that carries the object and new words is the shortest second turn.
- **Sketch.** The finished card gains a field, "again, with…", beside Keep and Undo this note (it needs I6's popover field).
  Cmd+Enter dispatches `note_send` with a draft whose anchors are the finished note's and whose new `follows` field names it: one oplog line, one Cmd+Z; the finished note stays kept.
  The new note's brief names the note it answers and its summary.
- **Why new.** The second turn is a continuation with lineage in the record, not a note that forgets what it answers.
- **Test.** Resolve a note, type a correction on its card and send it: exactly one `note_send` line with `follows: n1`, the finished note's anchors, the new note open, and `blueprint_state note=<new>` naming n1.
- **Prior art.** A follow-up turn is universal in chat tools; one sent from the result card on the object, with lineage in the project record, is not found (agentic 3, editors 4).
- **Critic.** Keep with changes: build after I6; `follows` is a notes-schema change, and the reader refuses another version (`docs/guide/data-files.md:208`), so it is a version bump with a migration.
  Size M; owners `blueprint_model` and `bevy_dark_factory`.
- **Scores.** Evidence 4, Novelty 3, Vision fit 4, Leverage 4, Cost 3; sum 18.

### I5. The card says what the note waits at and the route it will take, before the first write

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).

- **Problem.** After Send a note reads `sent` and the card offers only Claim (`note_card.rs:677`).
  It cannot say that an earlier note on overlapping ground must resolve first (the claim refuses that, `notes.rs:1330-1346`), nor that a 54.8 s build runs; the editor cannot know the latter, because `build_view.rs:547` is the game's own build job.
  Every delivery lands at a boundary and a missed steer is demoted to the queue front (vendor claim, `1243147d`), so the honest word is "next edit", not "sent".
- **Mechanism.** Harnesses acknowledge acceptance, not consumption, and expect the sender to show the queue (`1243147d`); Vite decides per module whether an update is accepted or bubbles to a full reload (`8b9ed702`); the editor already keeps a table of reload classes, `Live`, `Respawn` and `Restart` (`blueprint_model/src/reload.rs:35-41,128`).
- **Sketch.** The card leads with one sentence from facts the editor holds: "behind n2: same ground", "held by omp", "started" (the first oplog line under the note), or "next edit".
  With I3 it adds "delivered at the next step" or "after this turn".
  `note_claim` takes an optional `files`; the editor maps each path to its reload class and answers `delivery: {route, seconds, because}`, with `seconds` only once I2 has timed that route and otherwise `null`, rendered "after a rebuild".
  The brief and the card carry it before the first write.
- **Why new.** The wait is named from the editor's own claim rule and reload table before any agent speaks; no tool predicts a wait from declared writes.
- **Test.** Drive each state: the card's sentence on the next frame equals that state's name.
  Twenty notes declaring only `Live` files record a compile time of 0; one declaring a `.rs` file shows a rebuild.
- **Prior art.** Copilot CLI shows queued and steered prompts (`8a2649e3`); Vite's boundaries (`8b9ed702`) and Unity's reload classes (`d5f8d04a`) are the nearest (agentic 4, editors 4).
- **Critic.** Keep with changes.
  "After this build" cannot come from `build_view.rs:547`; it needs I3's extension (a `tool_call` event naming `cargo`) or a declared file.
  Declared files are advisory ("neither is enforced"), so an estimate is a label, "about".
  Size M; owner `bevy_dark_factory` (`note_card.rs`, `ops_notes.rs`).
- **Scores.** Evidence 3, Novelty 4, Vision fit 4, Leverage 4, Cost 3; sum 18.
- **Read after scoring (2026-12-04).** A moving bar with no estimate raised the first wait people tolerated from 13 to 37.6 s (Nah 2004, n = 70, `10.1080_01449290410001669914`), and 86.1 percent of 48 people preferred a progress indicator (Myers 1985, `10.1145_1165385.317459`); this is measured support for showing a wait, not for the card's sentence; the score is unchanged.

### I6. Send at the thing: a text field in the popover on the piece, and one chord to send

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).

- **Problem.** Option+click points, then typing goes to the Inspector's receipt row (the box "has no field of its own", `editor.rs:2092-2098`), Enter saves a draft (`editor.rs:2918`), and sending is the Notes section's `Send all drafts` (`editor.rs:7957`).
  Eyes and hand leave the thing.
  DirectGPT priced that split at 46 s of a 61 s gap (measured, n = 12, `10.1145_3613904.3642462`).
- **Mechanism.** DirectGPT makes the pointed object the command's noun and keeps the prompt by the selection; stagewise, React Grab and Agentation put a comment box on the picked element (`f98aabbc`, `e5e0869e`); a card already hangs from a piece's projected box (`note_card.rs:114-120`).
- **Sketch.** The note box becomes a text field in a popover at the pick, opened by the same Option+click.
  Enter still saves a draft; the loop's record pins that Enter with a box open saves and never sends (`docs/loop/iterations/2026-11-02-note-decide-217b838.md:17-21`).
  A new chord, Cmd+Enter, saves and sends: one `note_add` and one `note_send`, and the pill changes on the next frame.
  Escape cancels.
  The field holds keys only while open, so the camera keeps its keys.
- **Why new.** Sending sits inside the pointing gesture and its one operation line, not in a panel button after a draft.
- **Test.** Twenty Option+click, type, Cmd+Enter runs leave the pointer where the pick left it, each writes one `note_add` and one `note_send`, and the pill changes within 200 ms at p75; a leftover draft or any pointer travel fails.
- **Prior art.** Agentic 2: a comment box on the picked element is standard in web tools (stagewise, React Grab, Agentation); editors 4.
- **Critic.** Keep with changes: Cmd+Enter, not a bare Enter, so the pinned tests stand.
  Size M; owner `bevy_dark_factory` (`editor.rs`, `note_card.rs`).
- **Scores.** Evidence 4, Novelty 2, Vision fit 4, Leverage 4, Cost 3; sum 17.

### I7. The click is the checkpoint, and the proof is the rectangle the person pointed at

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).

- **Problem.** A note's before picture is taken at the claim (`turn_ledger.rs:376-394`), by design, so that one frame is not read twice (NS-20, #715; `docs/EDITOR-DESIGN.md:48`).
  In a warm session the claim can come minutes after Send, once the person has orbited, so before and after show a view they never asked from.
  The proof is two paths the agent chooses (`ops_notes.rs:861`); a crop that frames the wrong chip passes.
- **Mechanism.** Claude Code snapshots at each prompt and its VS Code extension pins a queued message's selection, "it keeps the selection you had when you pressed Enter" (`29143b6f`); DirectGPT's pointed act is one revertible unit.
- **Sketch.** `note_send` takes the readback once and stores it in the note's picture field with the log's line count (`after_seq`); the claim's before reads that, not a new frame.
  The note also keeps the screen rectangle each Change anchor had when the pointer hit it.
  `note_resolve` takes after-readbacks of that rectangle, computes `changed_px` and `camera_delta` and draws both crops; the agent's `captures` become optional extras.
  A camera that moved is a label on the card ("camera moved 0.3 m"), not a refusal.
- **Why new.** The checkpoint is the click, and the proof is the pointed rectangle, not whatever the agent chose.
- **Test.** Send at one camera, orbit for 10 s, then let the agent claim: `before` is pixel-equal to a still taken at Send, and the `note_send` row's `after_seq` equals the log's line count then.
  A write that changes nothing in the rectangle resolves with `changed_px: 0` and says so.
- **Prior art.** Claude Code checkpoints each prompt (`49f31e05`); Cline checkpoints (`9af770579e6586fa903db2bb1af1ae0c`); the VS Code extension pins the selection at send (`29143b6f`); binding the proof to the pointed rectangle is not found (agentic 3, editors 4).
- **Critic.** Keep with changes.
  It reverses a deliberate rule (NS-20, `EDITOR-DESIGN.md:48`); refusing a drifted camera would refuse honest work where the agent frames the view, so it is a label.
  Size M; owner `bevy_dark_factory` (`turn_ledger.rs`, `note_card.rs`).
- **Scores.** Evidence 3, Novelty 3, Vision fit 4, Leverage 3, Cost 3; sum 16.

### I8. The interface's words and toast timings become a style layer, so changing them needs no build

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).

- **Problem.** The editor-development table lists "the words of the interface, ... toast and loading timings" as Rust and assets, build and relaunch (`bevy_dark_factory/.omp/commands/editor-dev.md:78`); the reload contract says the editor's surface "could take a file form" (`reload.rs:443-446`).
  The relaunch drill paid 47.8 s of compile to change a readout's words (`iterations.tsv`).
- **Mechanism.** Bitsquid divided the data so that resources reload one at a time in 20 to 25 ms where a recompile "can never be fast enough" (vendor claim, `f46536a6`); Bevy calls it `file_watcher` (`b3a40e4`); the editor already runs four style layers, read when its index says the file moved (`style.rs:1-31`).
- **Sketch.** `words:` and `motion:` join `style/editor.yaml`, versioned and refused by field like a rule; `chrome::where_you_are` (`chrome.rs:4647`) and the toast defaults read them by key; a missing key is an error that names it, not a quiet fallback to a compiled string.
  The icon atlas stays compiled (`icons.rs:18`).
- **Why new.** Language and motion become a versioned layer; today the style sheet reloads looks, not words.
- **Test.** Change a chrome word while the editor runs from a checkout: polling BRP `world.query` for `Text` every 50 ms shows it within one second, with no build.
- **Prior art.** Standard in engines (Unity's USS and localisation tables, Godot's translation resources, Bevy's `file_watcher`, `b3a40e4`): novelty 2.
- **Critic.** Keep with changes: words and timings only; the one-second route holds only from a source checkout, since otherwise base and theme are compiled copies (`style.rs:1-31`); refuse and say so, with no last-good fallback.
  Size M; owners `bevy_dark_factory`, and `bevy_gooey` for toast timing.
- **Scores.** Evidence 4, Novelty 2, Vision fit 4, Leverage 3, Cost 2; sum 15.

### I9. One parked wait takes every sent note; the take is the claim

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).
Rival of I3.

- **Problem.** The same as I3's: Send either starts a fresh process or wakes no one, and a harness with no extension API needs some way to be told.
- **Mechanism.** Agentation hands a click to a running agent through a blocking `agentation_watch_annotations` call with a 10 s window (vendor claim, `e5e0869e`); adapt it with the item being the note's line in the notes file, which survives a restart where Agentation's "pending deliveries do not survive a restart".
- **Sketch.** `blueprint_wait {up_to_s}` takes the oldest sent note already claimed to that agent, with its brief and before picture, or returns `waiting` at 55 s, under a 120 s tool timeout (a vendor figure, not checked for omp); the take dispatches `note_claim`, so the lines are adjacent.
  Send starts nothing and says when no agent is parked.
- **Why new.** Delivery, claim and before picture are one act, and any harness that can hold one blocking tool joins without an adapter.
- **Test.** One waiter and one Send: the `Claimed` line is the next line touching the note and no process is spawned; with no waiter, Send says no agent is parked.
- **Prior art.** Agentic 2: Agentation does the same for web pages (`e5e0869e`); editors 4.
- **Critic.** Keep as the answer for a harness with no extension API; not recommended while I3 is built.
  A parked agent makes a model call over its whole context about every 55 s (about 65 an hour), the session is busy and not the person's to use, and `blueprint_wait` is a verb with no keymap counterpart (goal 2).
  Size S; owner `dark_factory_mcp`.
- **Scores.** Evidence 3, Novelty 2, Vision fit 3, Leverage 3, Cost 3; sum 14.

### I10. A relaunch restores the person's camera and selection

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).

- **Problem.** The relaunch drill took 88.0 s and `fix.md` still spends a step putting the editor back on the report's screen.
  Map and workspace return through the arguments; camera and selection do not, because the held places are "deliberately not written to a file" (`nav.rs:82-86`) and `relaunch_args` carries only the session (`relaunch.rs:94-100`).
- **Mechanism.** ACP's `session/resume` restores an agent's context without replaying it (vendor claim, `3dd2633`); the view can do the same through the camera restore the Back path already uses.
- **Sketch.** The save a relaunch queues also writes a small `place.yaml`: workspace, selection, camera and when the session last ran.
  The new editor restores it through the path Back takes, and `blueprint_state.attention` lets the agent confirm in one call.
  The held-places list stays unsaved.
- **Why new.** One relaunch that carries both halves of continuity, the agent's session and the person's view.
- **Test.** Ten relaunches on one map: camera within 1e-4 and the selection's id the same, ten of ten; the drill with its "put it back" step deleted beats 88.0 s.
- **Prior art.** Standard: Unity keeps selection and undo across a domain reload (`d5f8d04a`), and ACP resumes sessions (`3dd2633`).
- **Critic.** Keep with changes: camera and selection only.
  The lens's second half, rebuilding the undo stack from the log, is left out because clicks write no log line (`editor.rs:485-490`), which makes it a larger change.
  Size S to M; owner `bevy_dark_factory` (`relaunch.rs`, `nav.rs`).
- **Scores.** Evidence 3, Novelty 2, Vision fit 3, Leverage 3, Cost 2; sum 13.

### I11. A pending question stops the note's lease clock

**Recommended (owner, 2026-12-03).** Owner's annotation: none (Checkpoint D answered with all eleven ticked, no annotations).

- **Problem.** A note under an unanswered question returns to the queue when its 300 s lease runs out, because `Notes::expire` does not look for a pending question (`notes.rs:1295-1306`); while a question stands the card offers Stop alone (`note_card.rs:678-680`).
  The fence can lift under a question nobody has seen.
- **Mechanism.** MCP and ACP elicitation make the agent's question a state of the session (`97bbd378`); a missed steer is queued, not lost (`1243147d`).
- **Sketch.** `expire` skips a note with a pending question; the answer re-arms the lease from the answer's time; the card says "waiting for you since 14:02".
  The note model already has `Asked` and `Answered` events and a `?` glyph (`notes.rs:332-338`), so no new state is added.
- **Why new.** "Waiting on the person" stops the clock instead of racing it.
- **Test.** Ask on a note with `lease_secs` of 2 and do nothing for 10 s: the note still reads asked and its fence still refuses a write outside it; after the answer it can be claimed again.
- **Prior art.** Agentic 2: MCP and ACP elicitation make the ask standard; the lease freeze is the editor's own.
- **Critic.** Keep with changes, much smaller than the lens wrote (no `waiting` state, no queue change).
  Size S; owner `blueprint_model` (`notes.rs`).
- **Scores.** Evidence 3, Novelty 2, Vision fit 3, Leverage 2, Cost 3; sum 13.

## Dropped ideas

- **An RPC-mode agent tab with delivery rows (lens: provenance and undo).**
  Dropped as a rival of I3: `omp --mode rpc` has no terminal screen, so the person would lose the tab they watch and the editor would have to draw the transcript, the largest cost of the three delivery designs.
  Its useful part, queue, delivery and stop as rows in the log, is folded into I3.
  `--mode rpc-ui` exists in omp 19.4.1 (`omp --help`) and was not examined.

### Not reviewed

These eight were not dropped: they were not reviewed, because the subagents that were to run the critic and prior-art pass hit their model's weekly usage limit and the owner chose a self-run pass on the twelve strongest ideas.
They are kept with their lens, unscored and not recommendable; a later run may review them.

- **A scripted note runs in the push gate, so a slower loop fails it** (verification and seeing): drives one fixture note through the same BRP methods a key and an agent use and fails the gate when the acknowledgement or the first pixels exceed a budget.
  It needs I2's marks.
- **A change already in view is ringed, not followed by the camera** (human authoring): the follow eases the camera 0.35 s after every agent write even when the changed piece is already in view; a ring costs no motion.
  The motion cost is in RQ1's finding on peripheral displays.
- **A write names the version it read** (provenance and undo): a row write carries the log line it read, and a mismatch is a refusal naming the newer line, so a person's drag and an agent's move cannot silently overwrite one piece.
- **A refused write is a line in the operation log** (Night Shift interface): a refusal returns a sentence and is not written, so a retry cannot read which piece to avoid after the agent's context compacts.
- **Hot patching reopens for a tip crate that compiles in under four seconds** (live reload): would reopen a route `docs/fix-loop.md:89` records as closed (0 of 4); the critic would have to check the spike's numbers.
- **Answer without a model where the editor's own planners can** (procedural): try the pure planners (`layout_propose`, `relations_solve`, `repetition_vary`, `fill`) at Send and offer ghost rows; record seed, source and area at accept so the generate key re-rolls that ground.
  It is the only idea that makes the model's 57.1 s optional for a class of notes.
- **Swap a placed piece for a sibling of the same kind, proved by the seams it mends** (procedural): an operation at the edge of the subject, not a loop.
- **A style step is one policy operation, refused before writing if it names no piece** (procedural): also an operation at the edge of the subject.

## Guidance this contradicts

Each line is `repo/path:line — what it says — what this research says`.
A generated file is recorded with its source: `bevy_dark_factory/docs/mcp-tools.md` is generated from the `dark_factory_mcp` tool descriptions.
Searches: `rg` over `~/dark-incorporated/*/` and `.github/` docs, `AGENTS.md`, `README.md` and `*.rs` comments for `agent.yaml`, "starts it once per Send", "holds no agent logic", "key-stroke", `write_to_agent`, "four files", "starts no Night Shift", "/fix capture", "Send all drafts", "before picture", "lease", and the retired names "Cauldron", "grimoire", "Coven" and "Familiar".

**Stale if I3 is built**

- `bevy_dark_factory/docs/mcp-tools.md:130` (generated) — "Any agent connected to this server can work a sent note; the editor holds no agent logic. If the project's `agent.yaml` names a command, Send also starts it once per Send" — I3 posts the note into the open session and removes the launch, so "starts it once per Send" stops being true; "holds no agent logic" stays true only if the extension, which the editor writes into the agent's process, is not counted as logic.
- `bevy_dark_factory/docs/guide/your-game.md:22,249,253` — `agent.yaml` is "the command Send starts (optional)", with a trust prompt for it — I3 removes the command.
- `bevy_dark_factory/docs/guide/reload-contract.md:67` — the `agent` row, `agent.yaml`, "read each time a note is sent; nothing holds it" — I3 removes the file's launch.
- `.github/VISION.md:52` — goal 2, "No second path, no key-stroke synthesising" — the code already types `/editor-dev` into the agent's terminal (`crates/bevy_dark_factory/src/terminal_agent.rs:61,994`), a departure this research did not introduce; I3 delivers through the extension, not by typing.
- `.github/docs/fix-loop.md:59` — "write one sentence in `omp`, or press `Cmd+D` ... type a note and run `/fix capture`" — the last step is the hand-off I1 and I3 are meant to remove for an editor capture.

**In tension with the owner's seed**

- `.github/docs/EDITOR-DESIGN.md:32` — "A report about the editor itself stays a report and starts no Night Shift work" — the seed asks for a Cmd+D-like pick to reach an agent that changes the editor live; I1 keeps the report a report (it only resolves the pick), and any idea that lets a Cmd+D pick start work changes this sentence.
- `.github/VISION.md:57` — goal 7, "a loop is a dumb driver rerunning one command, one fresh process per pass, with the repository as its only memory" — a warm session carries memory the repository does not hold (I3, I9); the note ledger and the oplog keep the record of what it did, and a session is the person's tool, not a loop, but the sentence should say so.

**Stale if the card and the note box change (I4, I5, I6)**

- `bevy_dark_factory/docs/guide/building-maps.md:63-67` — Option+click opens the note box, "Enter saves it as a draft", "To send it, use the NOTES panel's **Send all drafts**" — stale under I6.
- `bevy_dark_factory/docs/guide/building-maps.md:69` and `bevy_dark_factory/docs/ui/vision.md:116` — the card's buttons (`Claim`, `Renew`, `Stop`, `Keep`, `Undo this note`) and the pill's states — I4 adds a field, I5 a status sentence.
- `.github/docs/EDITOR-DESIGN.md:10-14` — the card "holds the note's text, the Night Shift's assumptions and question, Yes and No, before and after, Keep, Undo this note, and Stop while the note is held" — I4 and I5 add to it.
- `bevy_dark_factory/docs/loop/iterations/2026-11-02-note-decide-217b838.md:17-21` — two tests pin that `Enter` with a box open saves and never sends — I6 keeps that; a bare-Enter send, as the lens wrote it, would delete the pinned half.

**Stale if the brief, the capture or the checkpoint change (I1, I7)**

- `bevy_dark_factory/docs/guide/agents.md:287` and `bevy_dark_factory/docs/guide/data-files.md:274` — one report is four files, the picks outlined, with no resolved rule — I1 adds a field.
- `.github/docs/EDITOR-DESIGN.md:48-49` — "a picture taken at claim ... The brief is built when the note is claimed" — I7 takes the picture at Send.
- `bevy_dark_factory/crates/bevy_dark_factory/src/turn_ledger.rs:376-394` — "A claim is the agent's first act ... Asking for a second readback for the note would be the same frame taken twice" (NS-20, #715) — I7 reverses the rule.

**Stale if the reload surface changes (I8, I10)**

- `bevy_dark_factory/.omp/commands/editor-dev.md:78` — the words of the interface, the icon atlas, toast and loading timings are "Rust and assets: no: build and relaunch" — I8 makes the words and timings a style layer; the atlas stays.
- `bevy_dark_factory/crates/blueprint_model/src/reload.rs:443-446` — `editor_surface`: "no file reads them today. They could take a file form" — I8 is that file form for words and timings.
- `bevy_dark_factory/crates/bevy_dark_factory/src/nav.rs:82-86` — places held "deliberately not written to a file" — I10 writes camera and selection at relaunch; the held list stays unwritten.

**Stale if the lease changes (I11)**

- `bevy_dark_factory/crates/blueprint_model/src/notes.rs:1295-1306` — `expire` returns every claimed note whose lease ran out to the queue, with no look at a pending question — I11 reverses that for a question.

**Agrees; no change**

- `bevy_dark_factory/docs/guide/agents.md:38` — "Nothing starts by itself ... a session costs tokens to warm up" — I3 starts nothing; with no agent in the tab Send says `Start agent`.
- `.github/docs/fix-loop.md:121-122` — both drills had no person's reply, "the first real iteration will measure it" — I2 measures it in the editor.
- `bevy_dark_factory/AGENTS.md:3` and `bevy_dark_factory/docs/PROJECT.md:7` — "its earlier name was the Cauldron" — a historical note, not guidance; nothing to correct.
- `.github/docs/fix-loop.md:89` — hot patching closed — not contradicted: the idea that would reopen it was not reviewed.

## Alternatives and what would decide them

- **I1.**
  Alternative: leave resolution to the agent's own `blueprint_ui_style_inspect` call, as today, or resolve when the capture is filed rather than at the click.
  Deciding evidence: the model's time on the same chrome edit with and without the resolved record, over a handful of style-route drills; the vendor benchmark prices a search at 24 s but the Dark Factory's case is a file the tool already names.
- **I2.**
  Alternative: measure only in the workbench's `iterations.py`, outside the editor.
  Deciding evidence: whether the person's half matters at all; if the verdict takes under about 5 s a workbench stamp is enough, and the editor marks are not worth a schema field.
- **I3.**
  Alternatives: I9's parked wait; an RPC-mode tab (dropped); typing into the tab (rejected by goal 2 and by having no acknowledgement); a Claude Code adapter through the hook that exits 2.
  Deciding evidence: (a) the same behaviour in the interactive terminal screen, which was not tried; (b) ten pairs of the same note through a fresh `omp -p` and through the warm session on a real map, to price the orientation a warm session saves, which is unmeasured; (c) which harness the owner uses in the tab, since I3 is omp-only.
  If the owner runs Claude Code in the tab, I9 or a hook adapter is the only route.
- **I4.**
  Alternative: send the correction as a fresh note pointing again, as today.
  Deciding evidence: the share of notes that are corrections in real use; below the eight percent seen in later turns of chat sessions, the field costs more than it saves.
- **I5.**
  Alternative: show only the queue position, as Copilot CLI does.
  Deciding evidence: with I2's marks, whether the sentence changes how long a person waits before sending again.
- **I6.**
  Alternative: keep the panel and add a `Send` button to the card, which is smaller and keeps drafts.
  Deciding evidence: how often several drafts go out together; if rarely, drafts can go.
- **I7.**
  Alternative: keep the before picture at the claim and store only the rectangle at the pick.
  Deciding evidence: the typical gap between Send and claim in a warm session, which I2 measures; under about 2 s, the checkpoint can stay where it is.
- **I8.**
  Alternative: leave the words compiled and accept a 55 s build for a word.
  Deciding evidence: the share of editor-development drills that change only words; the two drills were one such case in two.
- **I9.**
  Alternative: I3.
  Deciding evidence: the harness count; I9 is the only harness-agnostic route, and its cost is one model call a minute while parked.
- **I10.**
  Alternative: have the agent re-frame the view with `blueprint_frame_view` after a relaunch.
  Deciding evidence: the seconds that step costs in the 88.0 s drill.
- **I11.**
  Alternative: lengthen the lease to cover a typical question.
  Deciding evidence: the distribution of answer latency in the notes' own event history.

## Method and limits

**Scope.**
Tier exhaustive, all six lenses, the subject taken from the owner's brief; no seed.
The owner chose the plan (research, then the guide) at Checkpoint A, ticked all 60 papers and promoted 7 reserve items at Checkpoint B (and said paywalled items are not to be chased: "Just print out a list of the paywalled items at the end"), accepted the eleven findings at Checkpoint C with no corrections, and ticked all eleven ideas at Checkpoint D with no annotations; on 2026-12-04 the owner supplied nine of the paywalled papers and decided not to pursue the other twelve.

**Queries and providers.**
**Corpus queries (home-still `recall`, 13):**
- `rq1_clock`: where does a pointed-note loop spend its time from the click to the changed pixels, and which waits keep a person's attention on the thing instead of breaking it
- `rq1_response_time`: response time limits for interactive systems: perceived immediacy, flow, and the thresholds of 0.1 second, 1 second and 10 seconds
- `rq1_live_programming`: live programming liveness immediate feedback between an edit and its visible effect
- `rq2_handoff`: how should a note reach an already-running agent session instead of a fresh process: pushed in, pulled by the agent, or typed into its terminal
- `rq2_protocol`: agent protocol between an editor and a coding agent: Agent Client Protocol, Model Context Protocol notifications and elicitation
- `rq2_interrupt`: interrupting or steering a coding agent while it works: queueing a message mid-turn
- `rq3_brief`: what context should an editor give a coding agent at the click so the agent starts at the edit and not at a search: localization of the edit site
- `rq3_localization`: issue localization for coding agents: finding the file and function to edit from a description and a screenshot
- `rq4_route`: hot reload, hot patching and live coding in game development: how fast a code or asset change appears in the running program
- `rq4_progress`: perceived duration of a wait: progress indicators and feedback for long-running operations
- `rq5_steering`: human oversight of an agent that edits an artefact while the person watches: see, steer, interrupt, undo
- `rq6_priorart`: pointing at a user interface element to tell an AI agent what to change: element picker to coding agent, selection to prompt
- `rq6_gui_agent`: grounding a natural-language instruction in a pointed GUI element or a screenshot region for an agent that edits the interface

**Paper discovery queries, round 1 (home-still `discover`, sources `providers` and `openalex`, 20 results each, 18):**
- `q01`: response time limits interactive systems perceived immediacy flow
- `q02`: live programming liveness immediate feedback
- `q03`: coding agent latency interruption steering human-agent collaboration
- `q04`: agent protocol editor client Agent Client Protocol Model Context Protocol
- `q05`: issue localization coding agents context retrieval
- `q06`: hot reload hot patching iteration time game development
- `q07`: waiting time progress feedback perceived duration long-running tasks
- `q08`: direct manipulation natural language agent GUI element selection
- `q09`: interruption cost attention task resumption notification timing
- `q10`: preview of agent actions before commit human-AI collaboration editing
- `q11`: GUI grounding screenshot element localization multimodal agent user interface editing
- `q12`: mixed-initiative interaction human AI shared control editing
- `q13`: user perception of latency in AI code assistants completion delay acceptance
- `q14`: pointing and speech multimodal reference gesture to command natural language interface
- `q15`: developers interacting with agentic coding tools Cursor Claude Code study
- `q16`: steering and interrupting an LLM agent mid-task user control
- `q17`: iteration time and creative flow in game development tools
- `q18`: visual editing with generative AI agent code update of running interface

**Paper discovery queries, round 2 (same sources, 15):**
- `r01`: Miller response time in man-computer conversational transactions system delay user productivity
- `r02`: tolerable waiting time web users delay satisfaction abandonment
- `r03`: how fast is fast enough latency effects direct manipulation pointing tasks
- `r04`: progress bar design perceived duration faster progress bars
- `r05`: developer productivity build time compile wait edit-compile-run cycle
- `r06`: code completion latency acceptance productivity assessment of neural code completion
- `r07`: real-time user feedback to LLM agent during execution steering streaming revisable
- `r08`: human oversight of coding agents trust calibration intervention review of AI edits
- `r09`: deictic reference this that LLM interface pointing selection grounded prompts
- `r10`: screenshot annotation bug report GUI element developers in-situ feedback tool
- `r11`: prompt caching latency time to first token agentic long-horizon tasks cold start
- `r12`: speculative edits fast apply code editing latency model
- `r13`: live programming game engines artists iteration time creative flow
- `r14`: agent harness architecture session persistence resume coding agent runtime
- `r15`: interactive agent editing a running application hot reload user interface generated code
- `r16`: notification timing interruptibility breakpoints developer agent

- Three-store recalls with a token budget intermittently failed with "-32603: store"; they were retried per store.
- Citation graph: two hops from three seed papers (the time-to-first-token study, DirectGPT, a live-programming-with-AI paper), about 1,161 works screened in all, triaged by a language model against the research questions.
- The web and code: ten scout agents searched the open web, repositories and vendor documentation and captured 110 pages whole into home-still's `web` store; their search queries were not recorded, but every page they relied on is in the Sources table.
  Reddit was blocked.
  Further pages were captured by the parent: the MCP 2026-07-28 stdio, subscriptions and changelog pages, and, for the prior-art pass, Unity's UI Toolkit Debugger (`3067988a0cec97f98d35f87c619409e7`), Claude Code's VS Code page (`29143b6fee0eee099942fd62a5509abe`) and a Roblox Studio MCP README (`177bf565ad1a2221d8b5e94c5a81d048`).
  Four web searches for the prior-art pass (Unity's debugger, Claude Code's IDE selection, Roblox Studio's assistant) returned model-synthesised answers, which were not relied on until the primary page was read.

**Why the search stopped.**
The 60-acquisition ceiling ended it, not saturation: the second round still found 298 new works and the second citation hop added 26 relevant ones.
67 papers were tried: 46 stored, 21 not obtained; the owner later supplied 9 of the 21, and 12 stay unobtained.

**Not read, not obtained, tool failures.**
- Acquired, not yet read: five converted papers that arrived after the reading batches closed (OrcaLoca, AgentClick, Sketch-n-Sketch, GesPrompt, Intent Tagging) and one still unconverted (bidirectional evaluation with direct manipulation).
  Their abstracts were read for two of them and used for nothing.
- Converting the stored papers was slow, about half a paper a minute, because the converter on the GPU host was unavailable while another agent held the GPU and only one other host converted; indexing was down throughout ("embedder not on GPU"), but `read` and `cite` work without it.
- Nine web pages were captured and not read (listed above).
- The reading was done by paper-reader agents in batches; every quoted passage in the notes passed `cite`, and the parent re-ran `cite` on every quotation in section 4.
  74 scout quotes were spot-checked: 60 passed and the 14 refusals were paraphrases the parent's pattern had captured as quotes, not source passages.
- Twenty-four raw ideas came from six lens agents; all six returned.
  The six convergent-pass agents (two critics, four prior-art searchers) and three probes all failed with HTTP 429, the subagent model's weekly usage limit, within a minute of starting; the parent did the critic and prior-art pass on twelve ideas.
  Limits of that: one reader of the code did every premise check, and the prior art leans on the pages already captured plus three searches.
- The editor build for the stills took 4 min 06 s and ran on this Mac with the owner's approval, because the usual host had 4 to 5 GiB of memory free against the 14 GiB the build needs.
- The nine papers the owner supplied on 2026-12-04 were read by the parent alone after the ideas were scored, from their stored conversions, since indexing was down ("embedder not on GPU"); every quotation taken from them passed `cite`, and no score was revisited.

**What was run in this research and what it settles.**
- *omp delivery experiment* (measured; the note, the throwaway extension and the four event logs are in `docs/research/media/2026-12-03-live-agent-session-shortest-edit-loop/experiment/`).
  omp 19.4.1, `anthropic/claude-haiku-4-5`, thinking off, a throwaway extension loaded with `-e` that polls a file and calls `pi.sendUserMessage(text, {deliverAs})`, logging every agent event with its time.
  Idle (RPC mode, stdin held open): a note starts a turn 4 to 15 ms after the call, it is in the transcript 37 to 46 ms after, and the answer is complete 0.9 s after (two runs).
  Mid-turn (print mode, three `sleep 4` tool calls, the note sent about 1.2 s into the first): `steer` is in the transcript 31 to 33 ms later and the running command is moved to the background with the text "backgrounded as bg_1 (incoming message)" (two runs); `aside` is in the transcript 2.81 s later, when the command ends (one run); `followUp` is in the transcript 14.96 s later, after the whole run (one run).
  In every run the final answer carried the appended word.
  A fresh `omp -p` for a trivial prompt took 1.22, 1.83, 2.78, 1.64 and 1.32 s wall.
  Not tried: the interactive terminal screen, a long context, a real `cargo build` in flight, and the hop from the editor to the extension.
  n is one or two per cell and a trivial prompt, so these are existence and order-of-magnitude results, not distributions.
- *Stills* (seen running).
  The editor was built at `f07a676b` and driven on this Mac through `dark_factory_mcp` and BRP input, against a scratch copy of the bedroom project and a scratch home, on BRP port 15790; the owner's own Dark Factory 0.8.3 (port 15702) was not touched.
  Pointer input was injected, so observations about picks (the pouffe, `Scrim` and `SplitPane` results) hold for injected input only.
  The shared debug binary on the external SSD now holds this build; `editor.sh build` restores a checkout's.

**Limits of the evidence.**
- The strongest evidence about pointing is measured on small samples (DirectGPT n = 12, Morai Maker n = 84, Codellaborator n = 18, WaitGPT N = 12, MUSE N = 15) in settings that are not game editors; the largest chat-session studies are measured on Cursor and Copilot chat, not on a world editor.
- The picker benchmark is the vendor's own, and its accuracy did not rise with resolution.
- Many harness facts are read in vendor documents, not tried: Claude Code's wake hook, ACP v2, the Copilot SDK, Codex's app-server and OpenCode's server.
- The Dark Factory's own timings are two drills by an agent on one machine; the style sheet's "about a second" is stated, not timed.
- The scores are the parent's, from one critic pass; the owner's tick of all eleven ideas, including both rivals, overrode the advice to tick at most one of I3 and I9.
- The nine late papers date from 1985 to 2015: the six with data test web pages, a query system, progress bars, email, instant messages and help search, not an editor or an agent, and three are a review, a framework and a position paper with no data of their own.

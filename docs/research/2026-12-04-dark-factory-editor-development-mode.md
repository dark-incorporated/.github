# The editor's own interface as data an agent edits: a development mode with a release that compiles the same files in

Written 2026-12-04 at .github commit 0972ba3.
**Status: findings and proposals, not a decision.**
Adopted through /dark-inc-feature-backlog.

Tier: deep (six lenses).
Seed: none; the subject came from the owner's plan of 2026-12-04 ("Hot chrome").
Synthesis: home-still `syntheses` doc_id `73849831-how-should-the-dark-factory-editor-s-own-interface-its-look`.
Guide: [2026-12-04-dark-factory-editor-development-mode.guide.md](2026-12-04-dark-factory-editor-development-mode.guide.md)
Revisits [a live agent session in the running Dark Factory](2026-12-03-live-agent-session-shortest-edit-loop.md), whose ideas I1, I2, I3, I8 and I10 this work builds on or supersedes, and the in-repo measurement of [a panel's authoring format](https://github.com/dark-incorporated/bevy_dark_factory/blob/main/docs/design/panel-authoring-format.md) (issue #488), which it must answer; neither is edited.

The owner's plan of 2026-12-04, from its Context section: "The owner wants every part of the Dark Factory editor's **own** interface to be data that an agent (omp or Claude Code) changes through `dark_factory_mcp` while the editor runs, each change visible about a second after it is written, like DevTools editing a page's HTML and CSS. That covers look, panel structure, words, timings, icons, fonts, default layouts, default keys, command titles and the wiring from widgets to verbs. It is **developer-only**: a release build compiles the same files in, and nothing can change them. The flexibility is for iterating on the editor, never for a person or a game project to redesign it."

## The question

How should the Dark Factory editor's own interface (its look, panel structure, words, timings, defaults and assets) become data that an agent changes through `dark_factory_mcp` while the editor runs, each change visible about a second after it is written, in a development-only build, while a release compiles the same files in and lets nothing change them?

The research questions:

- **RQ1.**
  How do Unity UI Toolkit (UXML, USS, runtime data binding, Live Reload), Qt QML, XAML Hot Reload, Flutter stateful hot reload, Dioxus `rsx!` hot reload, Godot scenes and Bevy's BSN divide markup, style, binding and code, and what state survives a reload?
- **RQ2.**
  Which binding primitives (sources, conditions, keyed lists, verbs, two-way inputs) keep behaviour in code while the wiring is data, and where do such systems leak (expression languages, per-frame diff cost)?
- **RQ3.**
  How do live-programming systems (Smalltalk Morphic, Lively Kernel, Webstrates, the liveness levels) and DevTools inspectors map a pixel to the source line that drew it?
  What does an agent need from such an inspector (a tree query, a patch, undo)?
- **RQ4.**
  How do engines compile data in for release (Bitsquid's data compile, Unity player builds, Unreal cooked content) while keeping development and release on one code path?
- **RQ5.**
  What is the evidence on agents changing GUIs through structured trees (accessibility trees, DOM patches) versus screenshots, and on bounded tree outputs?
- **RQ6.**
  What is the practice for string tables (Fluent, gettext keys) and for unused-key checks?

### Decided before the research

These are the owner's decisions of 2026-12-04, verbatim from the plan.
Ideas work within them; a recommendation to change one is written under `## Guidance this contradicts`, not as an idea.

- **Behaviour: wiring is data, verbs are Rust.**
  A view binds widgets to the command registry and to typed data sources, with show and enable conditions, in the view file (hot).
  A new verb or data source is Rust: build, then relaunch with the workspace, camera and selection restored.
- **Structure: YAML view files**, read through the same line-exact reader and refusal path as the style sheet.
  The view engine lives in **`bevy_gooey`**; the editor moves its `rev` pin.
- **Developer-only.**
  Development mode exists only in a build with the cargo feature `editor_dev`.
  A release compiles every chrome file in and reads none from disk.
- **The person's and the project's style layers are removed**: `<config_dir>/Blueprint/style.yaml` and `assets/blueprint/editor_style.yaml`.
  Person settings stay (theme choice, text and interface size, keymap, dock layouts, arrangements), and so does the project's `editor.yaml` settings layer.
- **MCP**: the same `dark_factory_mcp` and BRP.
  New `editor_*` tools appear only on the editor-dev surface.
- **Workers**: the fleet with the model chosen per lane.
  DeepSeek has no credits, so **every lane runs `anthropic/claude-sonnet-5-5`**.
  (Done since: on 2026-12-04 big, bmb and big_mac all answer on that model.)
- **Report delivery** into an already-open agent is omp-only, through the extension the editor already writes.
  Claude Code uses the same tools and reads reports with `editor_reports`.
- **From the 2026-12-03 live-session guide**: I1 (a click resolves to its view, rule and word), I2 (the report-to-verdict clock), I3 (a Cmd+D report delivered into the open editor-dev agent), I8 (words out of Rust), I10 (camera and selection restored after a relaunch).
- **Research first**, cited into every row before its lane launches.

In this document the decisions are labelled D1 to D7 where a finding touches one: D1 structure as YAML views in `bevy_gooey`; D2 development mode only in an `editor_dev` build; D3 the person's and the project's style layers removed; D4 wiring is data and verbs are Rust, and words, timings, defaults and assets are chrome files; D5 the `editor_*` tools on the editor-dev surface; D6 workers on Sonnet 5.5; D7 report delivery into an open omp.
The owner named the seven ideas under `## Ideas` in the plan; they are marked recommended below, and the research ranked them and changed their contents, not their number.

**Working definitions.**
A *chrome file* is a file the editor reads to draw or behave as its own interface: the style sheet, a view, a words file, a default, an icon sheet or a font.
A *view* is a YAML tree of widgets, classes, words and bindings that `bevy_gooey` spawns.
A *verb* is a command the editor registers in Rust; a *source* is a Rust system that returns the data a view binds to.
*Development mode* is a build with the feature `editor_dev`.

## Sources

29 papers were read (16 acquired this run, 5 already in the home-still corpus and 7 found there by search) and 106 web and code pages have notes (102 read, 4 reported from a captured page whose text was checked only in part).
`Confidence` is `read` when the passages used were read and cited, and `reported` when a note rests on a captured page read in part.
Papers are named by first author and year, web pages by their title.
A web page's id is the first eight characters of its home-still `doc_id`.

| Source | Kind | Where from | Confidence | Relevance |
|---|---|---|---|---|
| Agashe et al. 2026: Evolving Agent Interfaces | paper | doi:10.48550/arxiv.2610.28601 (`10.48550_arxiv.2610.28601`) | read | RQ5: Compares agents changing software via structured interfaces versus screenshots, informing the agent-facing editor_* tool surface and report loop. |
| Alshaikh et al. 2015: A Empirical Study on the Status of Software Localization in Open Source Projects | paper | doi:10.18293/seke2015-018 (`10.18293_seke2015-018`) | read | RQ6: Empirical status of software localization in open source projects, bearing on string tables and their quality. |
| Chezelles et al. 2024: The BrowserGym Ecosystem for Web Agent Research | paper | doi:10.48550/arxiv.2412.05467 (`10.48550_arxiv.2412.05467`) | read | RQ5, RQ3: Stable element ids and bounding boxes map pixels to nodes; per-part token budgets; error text returned. |
| Deng et al. 2023: Mind2Web: Towards a Generalist Agent for the Web | paper | doi:10.48550/arxiv.2306.06070 (`10.48550_arxiv.2306.06070`) | read | RQ5, RQ3: Agent cannot take a 1,000-element tree whole; ranked, capped pool with per-prompt ids is the pattern. |
| Eagan et al. 2011: Cracking the cocoa nut: user interface programming at runtime | paper | doi:10.1145/2047196.2047226 (`10.1145_2047196.2047226`) | read | RQ3, RQ5: Precedent for a widget tree browser and click-to-object picker, which an inspector needs first. |
| Enomoto et al. 2026: Read More, Think More: Revisiting Observation Reduction for Web Agents | paper | doi:10.48550/arxiv.2604.01535 (`10.48550_arxiv.2604.01535`) | read | RQ5, RQ2: Tree versus picture depends on model strength; compact tree wins weaker models, screenshot adds little for stronger ones. |
| Fan et al. 2026: Screenshots or Tools? Eliciting Tool Use and Managing Multimodal Context in Hybrid GUI-MCP Comp… | paper | doi:10.48550/arxiv.2608.03327 (`10.48550_arxiv.2608.03327`) | read | RQ5, RQ2: Text tools versus screenshots; tool use is rare, and "success" results can hide zero-effect calls. |
| Ferdowsi et al. 2023: Validating AI-Generated Code with Live Programming | paper | doi:10.1145/3613904.3642495 (`10.1145_3613904.3642495`) | read | RQ5, RQ3: Live programming shows runtime values, so validating agent edits by looking beats reading code. |
| Gregory 2018: Game Engine Architecture, 3rd edition | book | `d0213a22…` | read | RQ4, RQ3: Covers game engine tool pipelines, data compilation, and live object inspection and editing relevant to the design. |
| Hempel et al. 2019: Sketch-n-Sketch: Output-Directed Programming for SVG | paper | doi:10.1145/3332165.3347925 (`10.1145_3332165.3347925`) | read | RQ3: Shows a mouse pick on rendered output must map back to program text; agent needs all candidate sources. |
| Jakubovic et al. 2023: Technical Dimensions of Programming Systems | paper | doi:10.22152/programming-journal.org/2023/7/13 (`10.22152_programming-journal.org_2023_7_13`) | read | RQ1, RQ3: Technical-dimension framework for programming systems, covering live state retention on reload, liveness levels, and framing vocabulary. |
| Kadalge 2026: FLOW: Functions as Live Overlays, Without Restart. An Architecture for Applications That People… | paper | doi:10.5281/zenodo.24411134 (`10.5281_zenodo.24411134`) | read | RQ3, RQ4, RQ5: Whole-change check before replacement, all-or-none commit, time-limited narrowed agent authority, undo restores prior content. |
| Kerboua et al. 2025: FocusAgent: Simple Yet Effective Ways of Trimming the Large Context of Web Agents | paper | doi:10.48550/arxiv.2510.03204 (`10.48550_arxiv.2510.03204`) | read | RQ5, RQ2: Line-by-line LLM pruning of accessibility trees shows keeping dropped nodes' ids and roles preserves task-relevant context. |
| Klokmose et al. 2015: Webstrates: Shareable Dynamic Media | paper | doi:10.1145/2807442.2807446 (`10.1145_2807442.2807446`) | read | RQ3, RQ1: Interface as one editable medium for person or agent; scripts need reload, typed state carried explicitly. |
| Koh et al. 2024: VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks | paper | doi:10.18653/v1/2024.acl-long.50 (`10.18653_v1_2024.acl-long.50`) | read | RQ5, RQ3: Tree-only agents fail on dense pages; numeric element ids drawn on screenshots (Set-of-Marks) help, supporting id-based addressing. |
| Madsen et al. 2020: A Semantics for the Essence of React | paper | doi:10.4230/lipics.ecoop.2020.12 (`10.4230_lipics.ecoop.2020.12`) | read | RQ1, RQ2: Node identity across respawn: same kind keeps state, different kind discards it; keyed lists needed. |
| Omar et al. 2017: Toward Semantic Foundations for Program Editors | paper | doi:10.48550/arXiv.1703.08694 (`10.48550_arxiv.1703.08694`) | read | RQ3: Argues editors need typed, semantically grounded edit actions, which an agent requires to make safe program changes. |
| Omar et al. 2019: Live functional programming with typed holes | paper | doi:10.1145/3290327 (`10.1145_3290327`) | read | RQ3: Contrasts stale-result liveness with Hazel's hole-tolerant evaluation, where unbroken parts of a half-edited program keep running; suggests recording verdicts. |
| Rein et al. 2018: Exploratory and Live, Programming and Coding: A Literature Study Comparing Perspectives on Live… | paper | doi:10.22152/programming-journal.org/2019/3/1 (`10.22152_programming-journal.org_2019_3_1`) | read | RQ3, RQ1: Defines liveness by immediate-feedback experience, not mechanism; supports a short edit-to-visible loop promise. |
| Tanimoto 2013 | paper | `10.1109_live.2013.6617346` | read | RQ3, RQ1: Supplies the liveness level hierarchy (levels 1-6) defining what a live edit promises; gives no latency figures. |
| Tesone et al. 2020: Preserving instance state during refactorings in live environments | paper | doi:10.1016/j.future.2020.04.010 (`10.1016_j.future.2020.04.010`) | read | RQ1, RQ3: Shows atomic, validated migration of live instance state; supports deciding what state survives a view respawn. |
| Xie et al. 2024: OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments | paper | doi:10.48550/arxiv.2404.07972 (`10.48550_arxiv.2404.07972`) | read | RQ5, RQ3: Tree vs screenshot vs set-of-marks; filter raw trees, cap tokens, pair tree with screenshot. |
| Yan et al. 2025: MCPWorld: A Unified Benchmarking Testbed for API, GUI, and Hybrid Computer Use Agents | paper | doi:10.48550/arxiv.2506.07672 (`10.48550_arxiv.2506.07672`) | read | RQ3, RQ4, RQ5: Hybrid GUI+MCP beat GUI-only 75.12% vs 70.65%; MCP-only gaps caused failures; supports adding editor_patch and editor_tree. |
| Yang et al. 2024: AgentOccam: A Simple Yet Strong Baseline for LLM-Based Web Agents | paper | doi:10.48550/arxiv.2410.13825 (`10.48550_arxiv.2410.13825`) | read | RQ5, RQ2: Supports compact per-node tree text, short refs, and keeping only the relevant subtree between steps. |
| Yang et al. 2024: SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering | paper | doi:10.48550/arXiv.2405.15793 (`10.48550_arxiv.2405.15793`) | read | RQ3, RQ5, RQ2: Interface design guide: concise feedback, guardrails rejecting errors, bounded output, few consistent commands. |
| Zhang et al. 2024: Large Language Model-Brained GUI Agents: A Survey | paper | doi:10.48550/arxiv.2411.18279 (`10.48550_arxiv.2411.18279`) | read | RQ5, RQ2: Supports structure-plus-screenshot observation, hybrid API and UI actions, and tree or screenshot diff checks. |
| Zhang et al. 2025: Prune4Web: DOM Tree Pruning Programming for Web Agent | paper | doi:10.48550/arxiv.2511.21398 (`10.48550_arxiv.2511.21398`) | read | RQ5, RQ2: Precedent for bounded top-N output ranked by cheap text-matching program, not whole tree; recall loss is the risk. |
| Zheng et al. 2024: GPT-4V(ision) is a Generalist Web Agent, if Grounded | paper | doi:10.48550/arxiv.2401.01614 (`10.48550_arxiv.2401.01614`) | read | RQ5, RQ3: Screenshot alone cannot name elements; text-bearing tree candidates beat numbered overlays for grounding. |
| Zhou et al. 2023: WebArena: A Realistic Web Environment for Building Autonomous Agents | paper | doi:10.48550/arxiv.2307.13854 (`10.48550_arxiv.2307.13854`) | read | RQ5, RQ3: Accessibility-tree observation with element ids as action targets; baseline choice, not a measured win, supports the editor_tree design. |
| @babel/plugin-transform-react-jsx-development — Babel | docs page | https://babeljs.io/docs/babel-plugin-transform-react-jsx-development (`09601691`) | read | RQ3, RQ4: Precedent for ViewNodeOrigin: per-element source location emitted only in the development transform; YAML line known at parse time. |
| @babel/plugin-transform-react-jsx-source — Babel | docs page | https://babeljs.io/docs/babel-plugin-transform-react-jsx-source (`2d7ad488`) | read | RQ3: Shows the smallest location record per node: file, line, column. Matches editor_tree's file and line fields. |
| @babel/preset-react — Babel | docs page | https://babeljs.io/docs/babel-preset-react (`2a0b5fca`) | read | RQ3, RQ4: Dev-only flag gates location data in compiled JSX, mirroring editor_dev's release-versus-dev split and vendor dropping unused location data. |
| A Perspective on the Evolution of Live Programming (Tanimoto, LIVE 2013) | paper | http://projectsweb.cs.washington.edu/ole/Liveness2013.pdf (`e2b4dddd`) | read | RQ3: Defines liveness levels 1-6 and criticisms, bearing on which features are worth making live. |
| Agentation (benjitaylor/agentation) README | repository page | https://github.com/benjitaylor/agentation (`03977b26`) | read | RQ3, RQ5: Shipped in-page element-note toolbar reaching agents via MCP; prior art for reporting into an agent. |
| Android lint check UnusedResources (Unused resources) | docs page | https://googlesamples.github.io/android-custom-lint-rules/checks/UnusedResources.md.html (`dbf9d9c0`) | read | RQ6: Documents the UnusedResources lint check, informing how unused Android resources are detected in the design. |
| Annotai: annotate a running Phoenix page for an AI agent (Elixir Forum announcement) | forum or issue thread | https://forum.elixirforum.com/t/annotai-turn-ui-annotations-into-structured-context-that-ai-agents-can-act-on/75938 (`0724582e`) | reported | RQ3, RQ5: Shows pick, note, and file:line in an MCP-readable record, dev-only; design adds rule and word. |
| Bevy 0.12 (release notes: Bevy Asset V2) | blog post | https://bevy.org/news/bevy-0-12/ (`c96a5682`) | read | RQ4: Bevy's precedent for separating source and processed assets, with dev-time hot reload; contrasts with the design's no-processor include_bytes! approach. |
| Bevy 0.19 release notes (BSN) | blog post | https://bevy.org/news/bevy-0-19/ (`31195da3`) | read | RQ1, RQ2: Shows why gooey uses its own YAML view format instead of BSN, which lacks a 0.19 loader. |
| bevy_asset crate docs (0.20.1): hot reloading assets | docs page | https://docs.rs/bevy_asset/latest/bevy_asset/ (`1d547eac`) | read | RQ4: Bevy's file_watcher hot reload is dev-only; the design adds a keep-last-good refusal this page lacks. |
| bevy_asset::processor (docs.rs, 0.20.1) | docs page | https://docs.rs/bevy_asset/latest/bevy_asset/processor/index.html (`03000f02`) | read | RQ4: Supports keeping compiled output out of hand-editing; only checkout sources are edited, while included copies are build output. |
| bitsquid: development blog: Our Tool Architecture (2010) | blog post | http://bitsquid.blogspot.com/2010/04/our-tool-architecture.html (`fb6e55b6`) | read | RQ4: Engine compiles dev data too, so dev and release share one path, unlike the editor-read, release-bundled design. |
| bitsquid: development blog: Platform Specific Resources (2011) | blog post | http://bitsquid.blogspot.com/2011/12/platform-specific-resources.html (`a56b48cf`) | read | RQ1, RQ3: RQ4 splits compile-time from runtime resource-variant resolution; the design compiles all files in, so it keeps only compile-time. |
| Browser use tool (Claude Developer Platform docs) | docs page | https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool (`5ec44f89`) | read | RQ5, RQ3, RQ2: Near-template for editor_tree: depth with default, subtree by ref, character cap, stale-ref error text, and tree-first guidance. |
| Build Operations: Cook, Package, Deploy, and Run (Unreal Engine 5.9 docs) | docs page | https://dev.epicgames.com/documentation/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine?lang=en-US (`90b2fa27`) | read | RQ4: Cooking ahead versus on-the-fly from a server bears on editor-versus-release content handling design. |
| Building effective AI agents (Anthropic, 2024-12-19) | blog post | https://www.anthropic.com/research/building-effective-agents (`38c43325`) | read | RQ5, RQ2: Supports designing tool arguments that are hard to misuse, like checked patches with a refusal path. |
| Building for Production (Vite) | docs page | https://vite.dev/guide/build (`9882a34d`) | read | RQ4: Build step is separate from the dev server; production loads are handled by the app, unlike dev's keep-last-good-file refusal. |
| Chrome DevTools MCP tool reference (ChromeDevTools/chrome-devtools-mcp @dff6128) | repository page | https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/dff6128a7aca57ad2b8655285adeacd00a1b4d5f/docs/tool-reference.md (`af6b412b`) | read | RQ5, RQ3, RQ2: Model for ref-addressed nodes and "latest snapshot only" staleness rule; prefer snapshot over screenshot for element targeting. |
| Chrome DevTools Protocol browser_protocol.json (DOM, CSS and other domains), commit 680f8a43 | repository page | https://raw.githubusercontent.com/ChromeDevTools/devtools-protocol/680f8a43a51872a4bc084e9603446c3cd7ff844a/json/browser_protocol.json (`d72cfd2e`) | read | RQ3, RQ5: Protocol maps pixel to node to stylesheet range; informs inspect, tree-ref, and patch address design. |
| Claude Code channels reference | docs page | https://code.claude.com/docs/en/channels-reference (`67a0bbe4`) | read | RQ3, RQ5: Documented channel for pushing events into open sessions; no-ack, queued delivery argues for tool-call acks. |
| Commands \| Visual Studio Code Extension API | docs page | https://code.visualstudio.com/api/extension-guides/command (`85ca5f26`) | read | RQ2, RQ6: Command id and title in JSON, handler in code, matching the wiring-as-data rule for verbs. |
| Compose Hot Reload \| Kotlin Multiplatform Documentation | docs page | https://kotlinlang.org/docs/multiplatform/compose-hot-reload.html (`45cfb062`) | read | RQ1, RQ3, RQ5: Shipped MCP server on hot-reloading UI offers tree read, screenshot; no patch tool. |
| Computer use tool (Claude Developer Platform docs) | docs page | https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool (`acf1524a`) | read | RQ5: Contrast case; a pixel-and-coordinate loop needs scaling rules and zoom for small text, unlike editor_inspect and refs. |
| Connect Claude Code to tools via MCP (Claude Code docs) | docs page | https://code.claude.com/docs/en/mcp (`e8ecdafb`) | read | RQ5, RQ2: Sets the output ceiling editor_tree's default must stay under: 25,000 tokens, or 50,000 characters for text results. |
| CSS features reference — Chrome DevTools | docs page | https://developer.chrome.com/docs/devtools/css/reference (`e09fb954`) | read | RQ3: Shows the rule-to-file link sits on the rule, not the pixel; supports carrying rule and file:line as readable data. |
| Dart Tooling MCP Server README (dart-lang/ai) | repository page | https://github.com/dart-lang/ai/blob/main/pkgs/dart_mcp_server/README.md (`9bed1dfa`) | read | RQ3, RQ5: Category-based enable/disable parallels the project/editor_dev surface split; hot reload vs restart mirrors reload vs relaunch; no patch/undo tool. |
| dart-lang/ai issue 424: Add creationLocation to get_widget_tree response | forum or issue thread | https://github.com/dart-lang/ai/issues/424 (`d11d5ff4`) | read | RQ3, RQ5: Dart maintainers keep file and line out of the tree, fetching locations by id in a second call. |
| Dear ImGui README | repository page | https://github.com/ocornut/imgui (`7e616aff`) | read | RQ1, RQ2: Immediate-mode UI where live change means code swapping; contrasts with keeping wiring as data and verbs as Rust. |
| Debug Tools — Dear ImGui wiki | repository page | https://github.com/ocornut/imgui/wiki/Debug-Tools (`6020c385`) | read | RQ2, RQ3: Immediate-mode pixel-to-code via Item Picker and hashed IDs; shows the debugger-break gap that hand-built chrome faces. |
| Debugger panel — Godot Engine 4.7 documentation | docs page | https://docs.godotengine.org/en/stable/tutorials/scripting/debug/debugger_panel.html (`84c5002e`) | read | RQ3: Runtime debugger maps a clicked UI control to its scene-tree path and type, but not its source line. |
| Develop (Tauri v2) | docs page | https://v2.tauri.app/develop/ (`f8c09287`) | read | RQ4: Dev-only server caution; design avoids a server by reading the checkout and exposing writes only via editor_patch. |
| Dioxus 0.7: Hot-Reloading Reference | docs page | https://dioxuslabs.com/learn/0.7/essentials/ui/hotreload/ (`ed45f979`) | read | RQ1, RQ2, RQ4: Separates markup/literal-prop hot patching, asset watching, and Rust logic needing rebuild unless experimental Subsecond is on. |
| docs.rs: bevy 0.20.1 AssetPlugin | docs page | https://docs.rs/bevy/0.20.1/bevy/asset/struct.AssetPlugin.html (`608b1110`) | read | RQ4: Engine precedent for gating dev-only file watching behind a cargo feature, shared code path. |
| Eclipse 4 Model Persistence - Tutorial (vogella) | tutorial | https://www.vogella.com/tutorials/Eclipse4ModelPersistence/article.html (`5d54d1c3`) | read | RQ1, RQ4: Model file is a persisted artifact with a named location and swappable loader, like the chrome files table. |
| Eclipse platform services - Tutorial (vogella) | tutorial | https://www.vogella.com/tutorials/Eclipse4Services/article.html (`3263d32c`) | read | RQ1, RQ3: Prior art for UI structure, commands and key bindings as runtime-modifiable model data. |
| Eclipse RCP and plug-in development - Notes (vogella) | tutorial | https://www.vogella.com/tutorials/Eclipse4Notes/article.html (`ccae6f7c`) | read | RQ1, RQ4: Eclipse's whole workbench as one persisted EMF data model with a fixed meta-model. |
| Edit and save files with Workspaces — Chrome DevTools | docs page | https://developer.chrome.com/docs/devtools/workspaces (`7a4275b0`) | read | RQ1, RQ3, RQ4: Workspaces save Sources-panel edits to disk, not Elements-panel DOM edits, so file-targeted patches are feasible. |
| Examine and edit CSS — Firefox Source Docs | docs page | https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/examine_and_edit_css/index.html (`3e36c5ca`) | read | RQ3: Shows rule source file and line as a copyable link to the Style Editor, supporting source-location design. |
| Exporting packs, patches, and mods (Godot 4.7 docs) | docs page | https://docs.godotengine.org/en/stable/tutorials/export/exporting_pcks.html (`69955664`) | read | RQ4: Runtime PCK override replaces built-in files by path; weaker than per-revision verdict with reason and line. |
| Exporting projects (Godot 4.7 docs) | docs page | https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html (`7bff85c2`) | read | RQ4: Export step refuses to build until prerequisites exist; the build-list check plays that gatekeeping role. |
| Figma MCP server: tools and prompts | docs page | https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/ (`14da1544`) | read | RQ3, RQ5: Bounded outline before full context, and design-to-code mapping kept as separate data, inform the view node design. |
| Finding what code is triggered by a UI element (Blender Developer Forum) | forum or issue thread | https://devtalk.blender.org/t/finding-what-code-is-triggered-by-a-ui-element/14190 (`542e474a`) | reported | RQ3: Developer-only UI-to-source lookup in Blender, a developer switch and file-giving inspection path. |
| Fluent for Firefox Developers (Firefox Source Docs) | docs page | https://firefox-source-docs.mozilla.org/l10n/fluent/tutorial.html (`772a563c`) | read | RQ6: Fluent tutorial documents the localization syntax and message format underpinning the design's translation layer. |
| Fluent Syntax Guide (introduction, hello, placeables, attributes, comments) | docs page | https://projectfluent.org/fluent/guide/ (`50b8c088`) | read | RQ6: Documents Fluent's localization syntax guide, bearing on how message translations are authored and structured in the design. |
| fluent_bundle 0.16.0 (docs.rs crate root) | docs page | https://docs.rs/fluent-bundle/latest/fluent_bundle/ (`ca26459d`) | read | RQ6: Documents the fluent-bundle 0.16.0 Rust API for Fluent message localization, bearing on the design of the message-bundle layer. |
| Flutter website: Debugging Flutter apps (debugging.md; track-widget-creation section) | docs page | https://raw.githubusercontent.com/flutter/website/master/src/docs/testing/debugging.md (`09228d88`) | read | RQ3, RQ4: Debug-only creation-site tagging links widget nodes to file and line, with an identity side effect. |
| Flutter: Hot reload | docs page | https://docs.flutter.dev/tools/hot-reload (`e6e8667d`) | read | RQ1: Hot reload rejection keeping last good state, three reload levels, and debug-only reload inform the design. |
| Function Pointers in ImGuiSettingsHandler are Problematic for Hot-Reloading DLL Systems — imgui… | forum or issue thread | https://github.com/ocornut/imgui/issues/7379 (`eb9082f6`) | read | RQ1, RQ2: Code reload leaves dangling function pointers and strings in the reloaded module; keep the view engine stable. |
| GNU gettext utilities: PO Files and PO Mode Basics (mirror of the gettext manual, chapter 2) | docs page | http://gnu.ist.utl.pt/software/gettext/manual/html_chapter/gettext_2.html (`7e86dee0`) | read | RQ6: Documents the PO file format used for translation catalogs, informing how translatable message strings are structured in the design. |
| GNU gettext utilities: Updating Existing PO Files (msgmerge; mirror of the gettext manual, chap… | docs page | http://gnu.ist.utl.pt/software/gettext/manual/html_chapter/gettext_6.html (`dc7cc6e9`) | read | RQ6: Documents the gettext manual's conventions for message catalogs and translation workflow, bearing on localization design choices. |
| Godot 4.7: Nodes and Scenes | docs page | https://docs.godotengine.org/en/stable/getting_started/step_by_step/nodes_and_scenes.html (`02f58c10`) | read | RQ1: Godot scenes as one-root node trees, instanceable like node types, show composing views from saved pieces in one format. |
| godot-mcp (Sciumo/hybridindie): drive a live Godot editor over MCP (README) | repository page | https://github.com/Sciumo/godot-mcp (`cb45b76c`) | read | RQ5, RQ3: Prior art for editing through a live editor with undo; gated toolsets contrast with file-hash guard. |
| Halo — Squeak Swiki | wiki page | https://wiki.squeak.org/squeak/3546 (`636a495b`) | read | RQ1, RQ3: Morphic halos select any live visible object for direct manipulation, bearing on pixel-to-object mapping and in-place editing design. |
| HMR API (Vite) | docs page | https://vite.dev/guide/api-hmr (`8b9ed702`) | read | RQ1: Vite carries state across updates only via explicit hot.data, and dev-only code is gated by import.meta.hot. |
| Hot Reload in Qt 6.12 | blog post | https://www.qt.io/blog/hot-reload-in-qt-6.12 (`770cc1c1`) | read | RQ1, RQ3: Qt 6.12 hot reload diffs QML and picks patch, component rebuild, or enclosing rebuild. |
| Hot reloading — elm-watch | docs page | https://lydell.github.io/elm-watch/hot-reloading/ (`29ca82c8`) | read | RQ1, RQ2: Shows which state survives hot reload: DOM state for view-only changes, full reload when Model or Msg changes. |
| i18n-tasks README (find and manage missing and unused translations) | repository page | https://github.com/glebm/i18n-tasks (`5ad1f0f7`) | read | RQ6: Documents i18n-tasks, a tool for finding missing and unused translation keys in Ruby on Rails projects. |
| Improve your code with lint checks (Android Developers) | docs page | https://developer.android.com/studio/write/lint (`dc70b985`) | read | RQ6: Documents Android Lint, the static analysis tool used to check Android code for issues. |
| Interactive Programming — Hot-swapping in Elm (Evan Czaplicki, 2013) | blog post | https://elm-lang.org/news/interactive-programming (`089f6e15`) | read | RQ1, RQ2: Shows compatibility checks before hot-swap and keeping the last good definition on failure. |
| Introduction to conditional compilation in Unity (6000.6 manual) | docs page | https://docs.unity.com/en-us/engine/6000.6/manual/programming-environment/script-compilation/conditional-compilation/platform-dependent-compilation.md (`2291256e`) | read | RQ4: Unity warns scattered directives are unreliable and prefers assembly boundaries over one conditional line. |
| Introduction to the Accessibility Tree (web.dev) | docs page | https://web.dev/articles/the-accessibility-tree (`7414cb39`) | read | RQ5: Semantic tree is smaller and more stable than pixels; editor view tree needs meaningful, non-hand-built nodes. |
| Iterative development with Compose tooling: Live Edit (Android) | docs page | https://developer.android.com/develop/ui/compose/tooling/iterative-development (`f9d6b796`) | read | RQ1, RQ3: Shows live edit limits and relaunch fallback, bearing on the three-level iteration split. |
| JAR Manifests (Firefox Source Docs) | docs page | https://firefox-source-docs.mozilla.org/build/buildsystem/jar-manifests.html (`214eb9f9`) | read | RQ4: Shows jar.mn manifests list front-end files; dev builds symlink to source, packaged builds pack them. |
| Layout Inspector (Android Studio) | docs page | https://developer.android.com/studio/debug/layout-inspector (`1d0b3e33`) | read | RQ3, RQ5: Second inspector maps a click to a tree node and then to code, bearing on point selection. |
| Lively Kernel — Home | docs page | https://lively-kernel.org/ (`b05eedae`) | read | RQ1, RQ3: Shows a live environment editing itself and saving worlds; informs the developer-only editor's limits. |
| macro embedded_asset (bevy_asset 0.20.1) | docs page | https://docs.rs/bevy_asset/latest/bevy_asset/macro.embedded_asset.html (`7d4b0946`) | read | RQ4: Nearest parallel to ChromeFiles: compiled bytes via include_bytes!, plus opt-in dev watcher design. |
| Map the processed code to your original source code, for debugging — Chrome DevTools | docs page | https://developer.chrome.com/docs/devtools/javascript/source-maps (`e50c3be8`) | read | RQ3, RQ4: Source maps map runtime errors and breakpoints back to authored files, paralleling origin paths recovered after minification. |
| MCP for Blender (ahujasid/mcp-for-blender, formerly blender-mcp) README | repository page | https://github.com/ahujasid/mcp-for-blender/blob/main/README.md (`ca1a65f0`) | reported | RQ5, RQ3: Shows live-app MCP servers run code and capture images; contrasts typed, checked edits to data files. |
| MCP for Unity: manage_ui tool reference (UI Toolkit) | docs page | https://coplaydev.github.io/unity-mcp/reference/tools/ui/manage_ui (`ec690f4b`) | read | RQ3, RQ5: Shows an agent tool for markup-and-style UI already exists in one editor; editor_patch differs by path-addressed edits. |
| Michael-F-Bryan/include_dir README | repository page | https://github.com/Michael-F-Bryan/include_dir (`c86abbad`) | read | RQ4: Contrasts compiled-only embedding with one code path; the design adds a checkout mode. |
| Mind2Web README (OSU-NLP-Group/Mind2Web @33bd95c) | repository page | https://github.com/OSU-NLP-Group/Mind2Web/blob/33bd95caeee7bba22dd08ecc935845e15c5e5dc7/README.md (`14b1361e`) | read | RQ5, RQ2: Top-k element ranking hides unranked DOM nodes from the agent, so a cap needs a cursor and scoping. |
| Model Context Protocol specification 2026-07-28: Pagination | specification | https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination (`fd2dc1ff`) | read | RQ5, RQ2: Shapes editor_tree's next cursor as an opaque string; the tool decides page size and refuses stale cursors. |
| Model Context Protocol specification 2026-07-28: Tools | specification | https://modelcontextprotocol.io/specification/2026-07-28/server/tools (`920caecd`) | read | RQ5, RQ2: Supports a typed structuredContent answer with outputSchema plus text mirror for editor_tree/editor_state, and explicit handles as refs. |
| Morphic for beginners — Squeak Swiki | wiki page | https://wiki.squeak.org/squeak/1870 (`fba78d38`) | read | RQ1, RQ3: Demonstrates the inspector as a live read-then-write round trip into source, parallel to editor_inspect plus editor_patch for files. |
| Morphic — Squeak Swiki | docs page | https://wiki.squeak.org/squeak/morphic (`269da914`) | read | RQ1, RQ3: Morphic as a direct-manipulation UI toolkit of live object trees, grounding the design's view-tree choice. |
| Onlook (onlook-dev/onlook) README | repository page | https://github.com/onlook-dev/onlook (`53c9cfc4`) | read | RQ3, RQ5: A visual editor that hands each canvas change to the person's own coding agent in a worktree; no element-to-source mechanism stated. |
| Override web content and HTTP response headers with Local Overrides — Chrome DevTools | docs page | https://developer.chrome.com/docs/devtools/overrides (`f5eb6e6e`) | read | RQ1, RQ3, RQ4: Contrast case; overrides save a shadow copy, unlike writing the real file directly. |
| Overview of debugging tools — Godot Engine 4.7 documentation | docs page | https://docs.godotengine.org/en/stable/tutorials/scripting/debug/overview_of_debugging_tools.html (`e882a929`) | read | RQ1, RQ3: Editor and running scene as two processes; live property edits versus file edits synchronised back. |
| Packaging Your Project (Unreal Engine 5.9 docs) | docs page | https://dev.epicgames.com/documentation/unreal-engine/packaging-your-project?lang=en-US (`7b18f19f`) | read | RQ4: Cooking separates editor-only formats from runtime formats and strips unreferenced content, analogous to the release-versus-dev split in the design. |
| Playwright MCP README (microsoft/playwright-mcp @1c32920) | repository page | https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md (`bb306194`) | read | RQ5, RQ3: Precedent for depth-limited, subtree-scoped, searchable tree snapshots addressed by reference, with file overflow. |
| Project Fluent (home: rationale and walkthrough) | docs page | https://projectfluent.org/ (`17e2ec84`) | read | RQ6: Documents Fluent localization system, a candidate design basis for message syntax and translation handling. |
| Qt 6 QML: Property Binding | docs page | https://doc.qt.io/qt-6/qtqml-syntax-propertybinding.html (`bf1edac0`) | read | RQ1, RQ2: Vendor-stated leak: expression bindings invite complexity and hidden dependency tracking; supports paths-only bindings, no expressions, in the design. |
| React Developer Tools — react.dev | docs page | https://react.dev/learn/react-developer-tools (`a8be8f0c`) | read | RQ1, RQ3: Component-to-source mapping is separate from inspection tooling, so keep ViewNodeOrigin (file, line) distinct from the agent-addressed node ref. |
| React Grab: copy any UI element for your agent (README) | repository page | https://github.com/aidenybai/react-grab (`130cb564`) | read | RQ3, RQ5: Closest prior art for pick-to-source; same dev-only gate, but no delivery into an open agent session. |
| Reserved folder name reference (Unity 6000.6 manual) | docs page | https://docs.unity.com/en-us/engine/6000.6/manual/get-started/project-configuration/special-folders.md (`ad1fd009`) | read | RQ4: Unity sorts folders by name into editor-only or bundled; design uses one build.rs list for chrome. |
| Running code in the editor (Godot @tool) | docs page | https://docs.godotengine.org/en/stable/tutorials/plugins/running_code_in_the_editor.html (`5d1a7ee5`) | read | RQ1, RQ4: Counter-example to gating editor behaviour by cargo feature; shows tools editing live data need their own undo. |
| rust-embed 8.14.0 (docs.rs) | docs page | https://docs.rs/crate/rust-embed/latest (`3a3b8b9d`) | read | RQ4: Direct precedent for ChromeFiles; rust-embed ties disk reads to debug builds, whereas the design uses an explicit editor_dev feature. |
| SeeAct project page (OSU NLP Group) | docs page | https://osu-nlp-group.github.io/SeeAct/ (`f786e203`) | read | RQ5: Supports short stable element refs and a numbered screenshot overlay as optional aids, since grounding is the weak step. |
| SoM: Set-of-Mark Prompting project page | docs page | https://som-gpt4v.github.io/ (`4164a0e2`) | read | RQ5: Numbered marks drawn on screenshots let agents point at elements and name them to editor tools. |
| Storybook MCP server (docs, v11) | docs page | https://storybook.js.org/docs/ai/mcp/overview (`c03a399d`) | read | RQ5, RQ3: Prior art for component catalogue, changed-source-to-stories map, and test run; no edit tool. |
| String resources (Android Developers) | docs page | https://developer.android.com/guide/topics/resources/string-resource (`bec81a43`) | read | RQ6: Documents Android string resource conventions, informing how localizable text is externalized in the app design. |
| Style Editor — Firefox Source Docs | docs page | https://firefox-source-docs.mozilla.org/devtools-user/style_editor/index.html (`f1406476`) | read | RQ1, RQ3: Manual edit-save-regenerate loop with live preview and source maps; Dark Factory automates the Save step via editor_patch. |
| Unicode MessageFormat 2 syntax specification (spec/syntax.md, the source of CLDR TR35 Part 9 sy… | repository page | https://github.com/unicode-org/message-format-wg/blob/main/spec/syntax.md (`eb39053e`) | read | RQ6: Specifies MessageFormat syntax source file, bearing on the design of the message grammar and its syntax rules. |
| Unity 6000.0 manual: Get started with runtime binding | docs page | https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements/uie-data-binding/uie-runtime-binding/uie-get-started-runtime-binding.md (`8561d670`) | read | RQ1, RQ2: Closest precedent for markup naming a data source and path; data types stay in code. |
| Unity 6000.0 manual: Introduction to UXML | docs page | https://docs.unity.com/en-us/engine/6000.0/manual/uitoolkits/uielements/uie-structure-ui/uie-uxml/uie-writing-uxmltemplate.md (`9e18a812`) | read | RQ1: Shows UXML's declarative element tree and attribute-to-property mapping, precedent for the view node's name, class, and id fields. |
| Unity 6000.3 manual: UI Toolkit live reload | docs page | https://docs.unity.com/en-us/engine/6000.3/manual/uitoolkits/uielements/uie-test-ui/ui-toolkit-live-reload (`c2a8a78f`) | read | RQ1, RQ4: Unity rebuilds the whole UI and leaves state to the author; design keeps scroll, text, selection by id. |
| Use the Flutter inspector (DevTools) | docs page | https://docs.flutter.dev/tools/devtools/inspector (`202515b4`) | read | RQ3, RQ5: Shows a live-edit path not saved to source, reverted on reload, unlike writing the file with undo. |
| View and change CSS — Chrome DevTools | docs page | https://developer.chrome.com/docs/devtools/css (`359bde11`) | read | RQ3, RQ5: Baseline for live inspect-and-edit: pixel to node to rules, edits apply first; file-based editing gives persistence and undo. |
| Visual Studio: XAML Hot Reload | docs page | https://learn.microsoft.com/en-us/visualstudio/xaml-tools/xaml-hot-reload (`0ca43442`) | read | RQ1, RQ3: Evidence for a developer tool with a live tree, source jumping, and in-place editing with live data. |
| WebArena README (web-arena-x/webarena) | repository page | https://github.com/web-arena-x/webarena/blob/main/README.md (`acd519cd`) | read | RQ5: Precedent for id-addressed actions on a tree observation, bounded to the viewport, like editor_tree's fields. |
| Webstrates Documentation | docs page | https://webstrates.github.io/ (`6d73600e`) | read | RQ1, RQ3: Shows live DOM edits can persist and sync, which the design declines for chrome, using patch and reload. |
| Webstrates — A Platform for Modern Computational Media | docs page | https://webstrates.net/ (`a6135da5`) | read | RQ1, RQ3: Contrasts a DOM-as-truth design; our files-as-truth plan makes node edits become file edits. |
| when clause contexts \| Visual Studio Code Extension API | docs page | https://code.visualstudio.com/api/references/when-clause-contexts (`d1fccaf1`) | read | RQ2: VS Code when-clause context keys gate keybindings and menus; precedent for conditional keybinding data. |
| Why Vite | docs page | https://vite.dev/guide/why (`1ec8df43`) | read | RQ1: evidence that separate dev and build pipelines drift apart, supporting a single shared reader path for both modes. |
| Writing effective tools for AI agents (Anthropic, 2025-09-11) | blog post | https://www.anthropic.com/research/writing-tools-for-agents (`b8397818`) | read | RQ2, RQ5: Supports bounded tool output with truncation messages that guide narrower follow-up calls, fitting the editor tree's output. |
| xcode-mcp-suite: Xcode MCP tools reference (community doc of Apple's xcrun mcpbridge tools) | repository page | https://github.com/kleinpanic/xcode-mcp-suite/blob/main/docs/tools-reference.md (`9e66a50f`) | reported | RQ5, RQ3: Shipped text-guarded edit tool; shows the guard matches old text, not a value at a path. |

### Acquired, not yet read

None: every acquired paper that converted was read.

### Could not obtain

The owner said paywalled items are not to be chased, so none was pursued by another route.
Nine papers had no open copy (the acquisition tried unpaywall and PubMed Central and found none):

- Directness and liveness in the morphic user interface construction environment (1995, `doi:10.1145/215585.215636`): no open copy.
- The Lively Kernel: a self-supporting system on a web page (2008, `doi:10.1007/978-3-540-89275-5_2`): no open copy; the Lively pages that were captured stand in for it.
- Explaining Visual Changes in Web Interfaces (2015, `doi:10.1145/2807442.2807473`): no open copy.
- Designing a live development experience for web-components (2017, `doi:10.1145/3167109`): no open copy.
- Dynamic software updating (2005, `doi:10.1145/1108970.1108971`): no open copy.
- Fast Direct Manipulation Programming with Patch-Reconciliation Correspondence (2025, `doi:10.1145/3729278`): no open copy.
- Enforcing strict model-view separation in template engines (Parr 2004, `doi:10.1145/988672.988703`): no open copy.
- A systematic mapping study on Localization (l10n) and Internationalization (i18n) testing (2026, `doi:10.1016/j.infsof.2026.108258`): no open copy.
- `doi:10.1145/3180155.3180200`: no open copy; the discovery result gave no title.

Pages and parts that a reader could not get or read:

- The GNU gettext manual pages `PO-Files.html` and `gettext.html`: the fetch failed or timed out (one took about three minutes).
  An old mirror of the manual was captured instead (`7e86dee0`, `dc7cc6e9`), so `msgid` as key, the `#~` obsolete syntax and `msgfmt --statistics` are in no captured page.
- The Unicode TR35 MessageFormat page: the reader cut it after "Design Restrictions".
  The specification's own `syntax.md` was captured instead (`eb39053e`); the part that says what an unresolved variable does is not captured.
- Android `string-resource`: the captured text stops in the plurals section.
  The Fluent guide chapters on text, variables, references, terms, selectors and special characters were not read, and Firefox's "Registering New L10n Files" is not in the captured text, so no one-file-per-area convention is cited.
- The Blender manual (Developer Extras, Reload Scripts) answered 403, so that claim rests on a forum post (`542e474a`, `reported`).
  The Eclipse wiki `Application_Model` page answered 404 (vogella pages were used), as did the Flutter API page `WidgetInspectorService` and the Qt Creator "QML Preview" page (the Qt blog was used).
- The VS Code webview page was read but not captured because it does not bear on chrome as data; VS Code `package.nls.json` localisation was not captured; the Compose Hot Reload README (tool parameters and output bounds) was not fetched.
- Android Studio's agent view-hierarchy integration and the Cursor and Vercel visual-edit pages: only search snippets, which are not evidence.
  Onlook's `data-onlook-id` mechanism is not in its current README; godot-mcp's safety classes are on its docs site, not in the README returned; the Figma Code Connect section, Apple's own Xcode tool documentation (a community reference was used), the Dart `widget_inspector` parameters and the Blender MCP tool table were not in the pages the reader returned.
- The converted text of WebArena (`10.48550_arxiv.2307.13854`) has no appendix, and some Table 2 rows lost marks, so those rows were not used.
  The column headers of two tables (`10.48550_arxiv.2608.03327`, `10.48550_arxiv.2412.05467`) are garbled in conversion; only figures that the abstract or the body text confirms were used.
  Figure 5 of the localisation study is an image and its values are not in the text.
- Hazel's appendix proofs and React's well-behavedness proofs (in a separate technical report) were not read; the notes rely on the statements only.
  *Game Engine Architecture* returned no passage on reloading modified resources into a running game, and the reader cut line 2017 short.
  The appendices of Evolving Agent Interfaces were not read.
- No source was found that times a report to a verified fix, or that undoes an edit by a guard on the value written (searched; absence is not proved).

## What the sources say

Every claim carries one of three labels.
**Measured** means a study or this run measured it, with its n and condition where the source gives them.
**Reasoned** means an inference from sources or from code, not measured.
**Vendor claim** means a maker's own statement or benchmark.
A number keeps the label of its weakest link.
A web page is named by its first eight `doc_id` characters in backticks, a paper by its full `doc_id`; the table above maps both to a page or a DOI.
Of every quotation here `cite` found the exact text in the named document.

### RQ1. Markup, style, binding and code, and what survives a reload

- **The declarative systems split a file three ways, and the split decides what is hot** (reasoned from the makers' pages).
  Unity writes a runtime binding in markup and leaves the data type in C# (`8561d670`).
  Dioxus re-parses markup and literal props in place and rebuilds for logic: "While you cannot instantly hot-reload the interior Rust expressions, you *can* move existing expressions between formatted strings." (`ed45f979`)
  Bevy's scene syntax is not yet a file format: "while **Bevy 0.19** technically supports scene assets, we aren't yet shipping a first-party `.bsn` asset loader." (`31195da3`)
  Godot is the one source where the editor and the game share a tree format: "The Godot editor essentially is a **scene editor**." (`02f58c10`)
- **Who owns state decides what survives, and most makers promise little** (vendor claim).
  Unity: "Live reload recreates the entire UI. If you need to preserve state or values, store them so the window restores them after recreation." (`c2a8a78f`)
  Flutter keeps app state across a reload, rejects an edit it cannot apply, and only in debug builds: "Only Flutter apps in debug mode can be hot reloaded or hot restarted." (`e6e8667d`), with the exception that "Global variables and static fields are treated as state" and so are not reinitialised (`e6e8667d`).
  elm-watch keeps scroll and DOM state for view changes and reloads fully otherwise: "Changes to `view` are always safe, but changes to `Model` and `Msg` can sometimes lead to your program crashing at some point." (`29ca82c8`)
- **Patch, rebuild the component, rebuild the enclosing one** (vendor claim).
  Qt's older preview threw the scene away on every change: "Concretely, on every file change QML Preview deletes all the objects it has created, clears the singletons, clears the component cache, purges the pixmap cache, and instantiates the component again." (`770cc1c1`)
  Qt 6.12 patches a trivial diff in place ("A diff counts as trivial if it only changes existing bindings and the bodies of existing functions." `770cc1c1`) and otherwise "we rebuild the whole component. The root object of the component is re-used and re-populated." (`770cc1c1`)
- **A live update that is not applied atomically with a migration corrupts instances** (measured, a catalogue study).
  "Applying this classification we discovered that 26 out of 72 (36.11%) refactorings corrupt instances and should take care of the migration of live instances to conserve their integrity." (`10.1016_j.future.2020.04.010`)
  The same paper: "If the validation is unsuccessful the new environment is discarded without affecting the original environment." (`10.1016_j.future.2020.04.010`)
- **React keeps a component and its state while the kind is the same** (reasoned: a formal model, not the library).
  "At this point, React observes that the two component descriptors are not of the same type (ProgressBar and Game), hence it unmounts ProgressBar (destroying it) and then it mounts Game in its place and calls its render method." (`10.4230_lipics.ecoop.2020.12`)
  The paper models children by position and has no `key`, so it cannot back keyed lists; React itself has keyed reconciliation (reasoned, from the paper's scope).
- **Webstrates keeps style live and makes script a reload**: "Since stylesheets are automatically reinterpreted when changed, Bob can see the results of Alice’s edits live. However, changes to scripts take effect only when a page reloads." (`10.1145_2807442.2807446`)
  "The state of a web page that is not represented in the DOM is not shared by Webstrates." (`10.1145_2807442.2807446`)
- **XAML Hot Reload** gives a live data context and a live visual tree that jumps to source, and the page states nothing about state survival (`0ca43442`).
- **No source answers** what the person-entered state of a gooey tree is (scroll, typed text, split fractions, a tab's page), or what a respawn of a panel costs at editor scale.

### RQ2. Binding primitives, and where such systems leak

- **The nearest precedent keeps a binding as data and the type in code** (vendor claim).
  Unity's runtime binding names a data source and a path in markup and a mode on a binding element: "From the **Binding Mode** list, select **To Target**. This updates the UI when the data source changes." (`8561d670`)
- **Qt is the counter-example: bindings are programs** (vendor claim).
  "A binding can contain any valid JavaScript expression or statement, as QML uses a standards compliant JavaScript engine." (`bf1edac0`)
  And a binding is silently lost on a plain assignment: "However, if the property is later assigned a static value from a JavaScript statement, the binding will be removed." (`bf1edac0`)
- **Where the line between literal and logic sits is the design**: the design's path-only bindings (a root and fields or indexes, never an operator), literals only in `props`, `with` and `!Glyph`, stay on Unity's side of that line (reasoned).
  The share of real panels that fit is not measured by any source; the in-repo measurement is under `## The Dark Factory today`.
- **Tool surfaces follow the same rule for names**: "merely resolving arbitrary alphanumeric UUIDs to more semantically meaningful and interpretable language (or even a 0-indexed ID scheme) significantly improves Claude’s precision in retrieval tasks by reducing hallucinations." (`b8397818`)
  And for errors: "If you choose to truncate responses, be sure to steer agents with helpful instructions." (`b8397818`)
- **An interface choice moved agent success by several points** (measured, one model, 300 tasks).
  "Without SWE-agent’s file editor interface, performance drops to (10.3% \( \downarrow 7.7 \))." (`10.48550_arxiv.2405.15793`)
  "This intervention improves performance considerably (without linting, 15.0% \( \downarrow 3.0 \))." (`10.48550_arxiv.2405.15793`)
  "Invalid edits are discarded, and the agent is asked to try editing the file again." (`10.48550_arxiv.2405.15793`)
  The default is 18.0%; the paper reports 1,185 of 2,294 trajectories (51.7%) with at least one lint-rejected edit, and an edit that eventually succeeds 90.5% of the time, falling to 57.2% after one failed edit (section 5.2, reported in the note at `10.48550_arxiv.2405.15793`).
- **No source answers** the per-frame cost of diffing keyed lists at editor scale.

### RQ3. From a pixel to the source line, and what an agent needs from an inspector

- **Browsers give the chain as data, and the file link is on the rule, not the pixel** (vendor claim).
  `DOM.getNodeForLocation` "Returns node id at given location." (`d72cfd2e`); `CSS.getMatchedStylesForNode` "Returns requested styles for a DOM node identified by `nodeId`." (`d72cfd2e`); `CSS.setStyleTexts` edits by sheet id and a zero-based range, so an address goes stale after any edit (reported in the note, `d72cfd2e`).
  Firefox: "At the top right of each rule, the source filename and line number is displayed as a link" (`3e36c5ca`), and a rule that comes from no file is marked: "The `element {}` rule at the top of the rules list isn’t actually a CSS rule." (`3e36c5ca`)
  Chrome: "A change applies to the page live but not to the source yet." (`7a4275b0`), and saving needs a workspace.
- **A dev-only flag adds the location, and the release drops it** (vendor claim).
  "Note that this plugin is intended to be used in a development environment, as it generates significantly more outputs than the production build." (`09601691`)
  Flutter does the same: the flutter tool "injects the source location of Widget constructors into the code at compile" time (`09228d88`), and the inspector's layout-explorer edits change the running app, do not modify source and are reverted on hot reload (`202515b4`).
- **A picker that breaks into the code that drew the item**: "The Item Picker will allow you to pick an item with the mouse and have Dear ImGui break within the call-stack of that item." (`6020c385`)
  The Smalltalk tool of 2011 returned a class and its methods, not a file: "Thus, the programmer can simply click on the Send button using the widget picker instrument to reveal that she needs to modify the -send: method of the MailDocument–Editor class." (`10.1145_2047196.2047226`)
- **One action can have several valid source changes, and the system should ask** (reasoned, a demonstrator paper).
  "There are often multiple valid program changes associated with a specific user action. To resolve ambiguity, our system displays code and output differences and asks the user to choose." (`10.1145_3332165.3347925`)
- **Liveness has levels, and no source gives the latency of the top one.**
  "In level 4, the computer wouldn't wait but would keep running the program, modifying the behavior as specified by the programmer as soon as changes were made." (`10.1109_live.2013.6617346`)
  "The specific case where the evaluation gulf is minimized to be imperceptible is known as immediate feedback." (`10.22152_programming-journal.org_2023_7_13`)
  The 2019 literature study says what all live systems share without a number: "Crucial to all approaches is a short feedback loop between changing some symbolic representation of a program and getting some meaningful output related to that change" (`10.22152_programming-journal.org_2019_3_1`).
  The one-second promise is therefore reasoned, and the series measures it (see I2).
- **Refuse a bad change and keep the last good one**: "A function whose code fails is paused, its failed write dropped, and the rest of the application carries on." (`10.5281_zenodo.24411134`), a one-author preprint with no deployment; and "An agent can therefore do through a function exactly what the person can do by hand, and nothing more." (`10.5281_zenodo.24411134`)
  Hazel names what goes wrong without it: "live feedback either “flickers out”, creating a temporal gap, or it “goes stale”" (`10.1145_3290327`).
  A structured editor keeps every action well-formed, and a text edit is a separate path that may not: "In a textual or hybrid setting, these structured edit actions would need to be supplemented by lower-level text edit actions that may not maintain this invariant." (`10.48550_arxiv.1703.08694`)
- **Seeing the effect of an AI edit at once lowered the reading cost** (measured, n = 17).
  "we found three instances of over-reliance in the Bigram task and three instances of under-reliance in the Pandas task, all from the No-LP group, though the overall between-group difference was not significant ($p = .206$ for both tasks)." (`10.1145_3613904.3642495`)
  Time reading code was 14.05% of the task with live programming against 30.47% without on the Pandas task (p = .02, line 173 of the note).
  The study used code values, not interface output.

### RQ4. One code path in development and in release

- **Bitsquid has no read-the-source mode, so the two builds cannot differ**: "The data compiler is in fact just the regular Win32 engine started with a *-compile* flag", so the engine and the data compiler are always in sync (`fb6e55b6`).
- **Firefox is the closest match to a chrome file table** (vendor claim): "A local build installs the files a JAR manifest names into the objdir unpacked; `omni.ja` files are only made when the build is packaged." (`214eb9f9`)
  "A plain entry is installed as a symlink to its source file, so an edit to the source file is live the next time Firefox starts, with no rebuild." (`214eb9f9`)
  A file missing from the table fails loudly: it "prints `Missing chrome or resource URL:` with its URL, or crashes with `Missing chrome or resource URLs:` in automation" (`214eb9f9`).
- **`rust-embed` reads disk in debug and embeds in release, and the path resolves differently in the two** (vendor claim): "In `debug` and when `debug-embed` feature is not enabled, the folder path is resolved relative to where the binary is run from." and "In `release` or when `debug-embed` feature is enabled, the folder path is resolved relative to where `Cargo.toml` is." (`3a3b8b9d`)
  That is an argument for gating on a named feature, not the cargo profile (reasoned).
- **Two pipelines drift**: "This worked, but maintaining two pipelines introduced inconsistencies: different transformation behaviors, separate plugin systems, and growing glue code to keep them aligned." (`1ec8df43`)
- **Bevy offers the pieces**: "Hot-reloading `embedded` assets is supported. Just enable the `embedded_watcher` cargo feature." (`7d4b0946`); it does not say what happens to a bad file.
- **Directives scattered through code are a poor gate** (vendor claim): Unity calls them not always "the most appropriate or reliable way" and points to a build boundary (`2291256e`); the line this series gates is one (reasoned).
- **The tools and the game share one engine** (reasoned, a textbook): Game Engine Architecture describes UnrealEd built into the runtime engine and started with an editor argument, so the tools share the engine's data structures (Game Engine Architecture, 3rd edition).
- **No source answers** how a malformed asset is handled in a shipped build; none of Unreal, Unity or Godot describes a per-file verdict.

### RQ5. Agents, trees, pictures and bounded output

- **Whole trees do not fit, and every system ranks, caps or compacts** (measured, several benchmarks).
  "Since the original tree is large (usually over 1 million tokens in XML format), we filter the accessibility tree nodes by their tags, visibilities, availabilities, etc." (`10.48550_arxiv.2404.07972`)
  "The analysis indicates that a context length of 6000 is needed to accommodate about 90% of cases for a single observation." (`10.48550_arxiv.2404.07972`)
  "While most modern LLMs can digest more than 100,000 tokens, AXTree can still be larger than 100,000 tokens, with the raw HTML/DOM counting more than 1,000,000 tokens." (`10.48550_arxiv.2412.05467`)
  Mind2Web's ranker "reduces the average number of elements from 1,135 to 580, while still maintaining an overall recall of 94.7% for the target element" in training (`10.48550_arxiv.2306.06070`), so a ranked cut loses targets.
- **A cut should say what it removed and keep each removed line's id and role** (measured, WorkArena).
  "Nevertheless, the highest performance is attributed to keeping the bid and role of irrelevant lines." (`10.48550_arxiv.2510.03204`)
  "In sum, these results suggest that what matters is not how much of the observation is pruned but whether the retained content preserves the context needed to act." (`10.48550_arxiv.2510.03204`)
  Its retriever call costs time: a mean 7.6 s per step in the paper's latency table (line 530 of the note), which is why a deterministic cap is the editor's option.
  Prune4Web's top-20 filter scored 88.28% grounding against 46.8% with no pruning on the authors' own grounding set (a ground-truth sub-task; not a live-agent benchmark, `10.48550_arxiv.2511.21398`).
- **Tree, picture, or both** (measured, mixed).
  OSWorld: "The setting that relies solely on screenshots exhibits the lowest performance, at only 5.26%, among all." (`10.48550_arxiv.2404.07972`); with the screenshot and the tree GPT-4V scored 12.17 and with set-of-marks 11.77 (note, lines 20 to 21).
  VisualWebArena: "In many of these pages, the accessibility tree does not provide sufficient information to disentangle elements that are spatially close." (`10.18653_v1_2024.acl-long.50`), and "We hypothesize that the SoM representation is superior for strong VLM agents, which can more accurately disentangle and click on the desired elements." (`10.18653_v1_2024.acl-long.50`)
  SeeAct: "Our analysis reveals that 54% of the errors can be attributed to GPT-4V's tendency of visual illusion (Guan et al., 2023), where the model misinterprets and fabricates content over the image." (`10.48550_arxiv.2401.01614`)
  Read More, Think More: "These results suggest that either a more capable model or a larger thinking budget helps suppress hallucinated id references under longer inputs." (`10.48550_arxiv.2604.01535`)
- **Tools help when they cover the task, and a tool can report success on a no-op** (measured, two benchmarks).
  MCPWorld: "The Hybrid configuration achieved the highest Task Success Rate at 75.12%, outperforming both the GUI-Only (70.65%) and MCP-Only (53.23%) configurations." (`10.48550_arxiv.2506.07672`), and "this is largely due to limited MCP functionality and coverage" (`10.48550_arxiv.2506.07672`).
  "The server reports success:true on zero-effect calls, such as a regex that matches nothing, which feeds a false-success prior." (`10.48550_arxiv.2608.03327`)
  A structured, file-level interface moved one model from 5.56% to 25.93% on OSWorld V2: "Compared with the Qwen CUA baseline, which runs the same Qwen3.8-27B model with fixed interfaces, this raises binary success from 5.56% to 25.93% and partial score by 27.4 points, at slightly lower cost per task." (`10.48550_arxiv.2610.28601`)
- **A tool's own ceiling is a number of characters, and a tree tool should say it** (vendor claim).
  "Claude Code saves a successful result with no image content to a file once it's longer than 50,000 characters, whatever its token count." (`e8ecdafb`)
  The browser tool's page read: "`depth` caps the tree depth (minimum 1, default 15) and `ref` scopes the read to that element’s subtree. Cap the output at 50,000 characters and say so in the text; Claude then narrows with a smaller `depth` or a `ref`." (`5ec44f89`)
  Refs go stale: "References are scoped to the tab that produced them and stay valid until that tab navigates or its DOM changes materially." (`5ec44f89`)
  Playwright's server says the tree is the better first look: "Capture accessibility snapshot of the current page, this is better than screenshot" (`bb306194`).
  A cursor is a tool's own convention: "Pagination in MCP uses an opaque cursor-based approach, instead of numbered pages." (`fd2dc1ff`), defined for list operations only.
- **A survey of GUI agents describes the three observation kinds, reports no comparison, and asks applications to expose their own interface** (reasoned; a survey with no experiments).
  "This perception is enabled by gathering a combination of structured data, such as widget trees, and unstructured data, like screenshots, to capture a complete representation of the interface and its components." (`10.48550_arxiv.2411.18279`)
  "While native APIs can significantly enhance the speed and reliability of action execution, their availability is limited." (`10.48550_arxiv.2411.18279`)
  "Moreover, GUI agents should collaborate with application developers to encourage them to expose high-level native APIs for different functionalities [198], [199], which combine several UI operations into single API calls." (`10.48550_arxiv.2411.18279`)
  It names rollback as needed ("runtime safeguards [582], rollback mechanisms, and interface-aware verification techniques", `10.48550_arxiv.2411.18279`) and describes no system that has one.
- **No source studies** an application that exposes its own interface tree to an agent, or an agent patching its own chrome files; the nearest are the survey's call above and `10.48550_arxiv.2610.28601` on structured interfaces over files.

### RQ6. String tables, keys and unused-key checks

- **A key names a place and a meaning, apart from the text** (vendor claim, Fluent) while gettext uses the text as the key and re-triggers a human check when the text changes (`17e2ec84`, `7e86dee0`, `dc7cc6e9`).
- **Placeholders are written in the string and checked**: Fluent writes `{ $var }` and documents each variable in a comment (`50b8c088`); MessageFormat 2 checks structure when a message is parsed (`eb39053e`); `i18n-tasks` checks that interpolation variables agree across locales (`5ad1f0f7`).
  A plural is a selector in Fluent and MessageFormat 2, not a placeholder (`50b8c088`, `eb39053e`).
- **A missing key is a runtime failure unless something checks**: `i18n-tasks` says missing keys only blow up at runtime and offers a `health` check for build time (`5ad1f0f7`); Firefox debug builds crash on a missing Fluent argument and the page does not say what a release does (`772a563c`).
- **Unused-key detection is a separate pass with exemptions, and computed keys defeat it** (vendor claim): Android's `UnusedResources` is suppressible per element (`dbf9d9c0`); `i18n-tasks` needs a magic comment for a computed key (`5ad1f0f7`); Firefox names three costs of computed ids and prescribes an explicit map (`772a563c`).
- **Silent fallback is the common failure** (measured, ten hand-inspected projects): "In such cases, an untranslated string either appears in their default language version in the locale property file, or the pairs of keys and translated strings are simply omitted from the local property file (the software will refer to the default locale property file when it cannot find a key)." (`10.18293_seke2015-018`)
  About 32% of local resource files landed more than six months after the default (line 90 of the note); the study says nothing about hard-coded strings or unused keys.
- **No source answers** what a release build should do with a missing word, or how an unused-key check treats a word that two views draw.

### What changed after the lenses and the critic

The six lenses and the critic changed the ideas' contents, not their number.
They also corrected premises in the first drafts: the one-second claim rested on an operating-system event that does not exist in this editor (the follower polls); a view-file key a host reads cannot be ignored by a reader that denies unknown fields; the person's settings file would be refused whole by a stale development key; the contract's census rule missed 105 layout-helper calls; and the panel-authoring measurement of issue #488 had to be answered.
Each correction is in the idea it changes.

## The Dark Factory today

Read 2026-12-04 at `bevy_dark_factory` 982b8277 (the series' integration branch, which adds only a fleet change to `f07a676b`) and `bevy_gooey` d4891b9.
Counts are from `rg` over the named paths unless a line says an estimate.

### Look is data, and already hot

- The editor's sheet is four layers laid in order: `crates/bevy_dark_factory/src/style/editor.yaml` (`skin`, `metrics.{type,layout,z,ink}`, `rules`), then `theme_parchment.yaml` or `theme_high_contrast.yaml`, then the person's `<config_dir>/Blueprint/style.yaml`, then a project's `assets/blueprint/editor_style.yaml` (`style.rs` module doc, `PROJECT_FILE`, `STYLE_DIR`).
- The base and the themes are read from the source checkout whenever one is found, **in any build**: `style::detected_checkout` is `CARGO_MANIFEST_DIR/../..` (`style.rs:828-841`), and `editor_source` follows it; otherwise the `include_str!` copies are used (`style.rs:85-89`).
  A refusal is recorded as kind `editor_style` in `blueprint_state.reloads`.
- A rule (gooey `StyleDecl`) sets box, colours, z and the `:hover :selected :disabled :focus` states; it cannot set visibility, flex direction, alignment, a font role or text.
  The sheet has 43 rule selectors; only 22 distinct class names are literal `StyleClass::of("…")` calls, the rest are built by `Gap::name` and `row_classes` (`chrome.rs:3224`).
- The follower is a poll, not an operating-system watcher: `project_index.rs` has `SWEEP` 1 s, `DEBOUNCE` 100 ms, `TICK` 25 ms and `OutsideFiles::set_sweep`, and the module says "The crate has no `notify`" (`project_index.rs:31`).
  A write is seen between 0.10 and 1.125 s later, a median of about 0.6 s (arithmetic on those constants, [INFERENCE]; the repository's own guide says "up to about a second", `docs/guide/reload-contract.md`).

### Structure and words are Rust

- Panels are composed in Rust from gooey constructors, and the raw-`Node` census is already at 0 (`tests/the_editor_keeps_its_raw_nodes_counted.rs`).
  Yet 1,376 `spawn`, `with_children` and `children!` sites remain in 103 files (36 files have ten or more; `editor.rs` 107, `project_page.rs` 106, `tiles.rs` 96, `launcher.rs` 88, `chrome.rs` 71).
  The unit the series' ratchet counts is not a spawn site: a re-implementation of its rule over the tree finds about 1,280 units in 77 named modules plus 28 files no row names (an estimate, [INFERENCE]), 686 of them direct gooey widget calls, 64% from nine constructors (`button` 135, `label` 75, `column` 66, `row` 33, `placed` 29, `row_with` 28, `column_with` 26, `text_input` 25, `heading` 24).
- Issue #488 measured what a panel is: 74 production `spawn_*` functions in 42 files, 3,219 lines, and only 251 authored string literals, "12.8 lines of Rust per string a person reads" (`docs/design/panel-authoring-format.md`, measured at `4ed4e330`).
  It found that 8 of 16 panels are tools or live runtime, refused a markdown directive format because "a wrapper widget for what does not map is a diff nobody can read: two paths for one panel by construction", and recommended a narrow typed-schema answer (Option 3) for field-table panels.
  The HC series does not contradict it (the owner wrote #488); the series' answer is under `### I4` below.
- Every drawn word and every toast, loading and fade timing is a Rust literal or constant (`loading.rs`, `chrome.rs`, `launcher.rs`, `terminal_agent.rs:92-98`); a rough pattern count finds at least 478 drawn-string sites with a literal first argument and 234 literal `.note(` calls, so the true word corpus is probably 1,000 to 1,500 keys ([INFERENCE]).

### Compiled in, not data

- Six files, eight `include_*` sites: `style.rs:85-89` (the base and two themes), the icon sheet `icons.rs:18`, the splash `launcher.rs:78`, the prose font `prose.rs:23`, the terminal font `terminal_view.rs:79`, the first-map tour `tour.rs:42` (`guides/first_map.json`).
- Default dock layouts are code (`workspace.rs:356` `Workspace::default_layout`) and so are the settings defaults (`settings.rs:629` `impl Default for EditorSettings`).
- The key census is `keys.rs:1542` `pub const BINDINGS` (19 qualified references outside `keys.rs`) and the fixed chords are `chords.rs` `CHORDS`.

### What development tooling exists

- The editor-development agent is `AgentKind::EditorDev` (`terminal_agent.rs`); its tools are `blueprint_ui_style_inspect` (`dark_factory_mcp/src/main.rs:2555`) and `blueprint_relaunch_editor` (`:2605`), registered as BRP commands with `app.add_debug_command` (`ops_brp.rs:4387`, `:4446`).
  `dark_factory_mcp` serves 31 `#[tool]` methods and a `hidden` list (`--hide-tools`) that removes tools from `tools/list`.
- The cargo feature `debugger` is in `default` (`crates/bevy_dark_factory/Cargo.toml`); **no feature marks a development build**, and nothing builds one: `editor.sh:87` builds default features, the push gate builds `family_all` (`tools/loop/hooks/pre-push:29`), CI builds `family_all` (`ci.yml:144`) and a release builds `family_all` (`tools/release/macos/build_app.sh:38`).
- A BRP handler is one system run (`bevy_fairy` `src/plugin/commands.rs:115-121`); the repository's way to answer late is two-phase: `blueprint/ui_style_inspect` answers `art.state: reading` with a job and the MCP tool polls every `ART_POLL_MS` = 50 (`main.rs:539`, `:2587-2597`).
- YAML edits go through `blueprint_model::yaml_surgery`, whose path join is `{parent}.{key}` (`yaml.rs:859-865`) and which refuses a key that contains a dot (`yaml_surgery.rs:925-956`), so a selector such as `.chrome-chip` under `rules` cannot be set or removed today.
- `blueprint_model::reload::REBUILD` calls `editor_surface` "panels, colours and key chords … no file reads them today": stale text.
- Bevy 0.20.1 has `bsn!` but no `.bsn` file loader and an experimental `hotpatching` feature; neither is used here (`Cargo.lock`).
- `bevy_gooey` has about 100 bundle-returning constructors of which the editor calls 72; twelve carry 71% of the editor's direct calls (`button`, `label`, `column`, `row`, `placed`, `row_with`, `column_with`, `text_input`, `heading`, `sized`, `fill_column`, `toggle`).
  It has 300 `derive(Component)` types and 32 resources; person-entered state sits in more than the five types the contract lists (`TabsValue`, `TableSort`, `TableSelection`, `TableCursor`, `TableWidths`, `ComboValue` and the open marker `ComboListOpen`), and entity-holders include `DragState` (`drag.rs:353`), `Dialog.opener` (`nav.rs:93`) and `ComboField(Entity)`.

### Settings and reports

- `SettingsLayer` is `#[serde(default, deny_unknown_fields)]` (`settings.rs:679-681`), its `editor_source: Option<PathBuf>` is at `:786`, and `SettingsLayer::read` (`:838`) refuses a path with no `crates/bevy_dark_factory/Cargo.toml` (`:879-889`) in **every** build; a refusal becomes `Look::Refused` (`:1106`) and at first start there is no last-good copy (`Watch.good`, `:1046`), so a stale development key would drop a person's theme, keymap and layouts.
- A Cmd+D report records a pick and a note under `<data_dir>/Blueprint/feedback` (`blueprint_model::user_dirs::FEEDBACK_DIR`, `feedback.rs`); `blueprint_feedback_list` reads it.
  `Pick` (`feedback.rs:140-141`) and `Report` (`:85`) are `deny_unknown_fields`, and the feedback directory is shared by every build on the machine, so an older build refuses a report carrying a new field.
- Delivery into an open omp is not done: the extension the editor writes registers only `session_start`, `session_switch` and `session_shutdown` (`terminal_agent.rs:113-143`), and `.github/docs/fix-loop.md:59` still says "type a note and run `/fix capture`".
  omp's extension API takes an injected message with `deliverAs` of `steer`, `followUp`, `nextTurn` or `aside`, and `aside` "starts a turn when idle" (`omp://extensions.md:386-407`).
- A relaunch restarts the editor but not the person's camera and selection (the 2026-12-03 document's I10).

### Fleet and gate facts that bound the work

- The editor's whole-suite gate takes about 20 minutes on mac_air, and one lane's merge that changes a shared helper can fail a test in a different lane's area (the NS series' lessons, `docs/loop/runs/`).
- `tests/all.rs` is one integration-test binary (`autotests = false`), and a process-global default in one test has already cost a series a hazard (#497, `ui.rs:447`).
- The pixel baseline of this run: thirty stills of the editor on a throwaway project at `f07a676b`, taken twice; the two runs are identical except the Agent workspace's "N s ago" clock, which the noise mask covers.
  The launcher's What's-new list is compiled from `CHANGELOG.md`, so every lane's changelog line changes that still by design.
  The stage `terminal_shell` is refused by the editor, and `style_inspector` becomes development-only in this series.

### Known gaps that bear on the subject

- No chrome file other than the style sheet is read from disk; no word, view, default layout or key census is reloadable.
- The style layers a person and a project may write are an open door for restyling the editor itself, which the owner decided on 2026-12-04 to close (D3).

## Ideas

The owner named seven ideas in the plan of 2026-12-04 and asked for each to be developed as recommended.
The research ranked them, tested their premises against the repository, and changed what each contains.
Six lenses (Night Shift interface; provenance, undo and the record; verification and seeing; live reload, performance and scale; behaviour as data; one path from development to release) produced 24 refinements, none of which contradicts a decision.
A critic then checked every premise in the repository and a prior-art search ran once for engines and editors and once for agentic tools; they kept 13 refinements, changed 7 and dropped 4.
Where a refinement was kept the idea says so; where one was dropped or held back it is listed under `## Dropped ideas`.

Scores run 1 to 5 and the sum ranks the ideas; Evidence breaks a tie.
**Evidence** is how directly the sources support the idea.
**Novelty** is the lower of the two prior-art searchers' judgements.
**Vision fit** is measured against the seven goals of `VISION.md`.
**Leverage** is how much better a person, the Night Shift and the editor-development agent work with the editor.
**Cost** is 5 for the cheapest.

| # | Idea | Evidence | Novelty | Vision fit | Leverage | Cost | Sum |
|---|---|---|---|---|---|---|---|
| I1 | The `editor_*` tools | 4 | 3 | 5 | 4 | 2 | 18 |
| I2 | The report loop | 3 | 3 | 4 | 4 | 4 | 18 |
| I3 | Development mode and the chrome file table | 4 | 2 | 4 | 4 | 3 | 17 |
| I4 | Views with bindings and verbs | 3 | 3 | 5 | 5 | 1 | 17 |
| I5 | Words and timings as data | 3 | 2 | 4 | 3 | 3 | 15 |
| I6 | The pixel-identical migration, held by a ratchet | 3 | 2 | 5 | 3 | 1 | 14 |
| I7 | Defaults, assets and keys as data | 2 | 1 | 3 | 2 | 4 | 12 |

The critic's answers to the three questions it was set apply to the whole set.
**The two ideas that carry the most risk of the series failing are I4 and I6**, one risk seen from two sides: I4 is the engine on the critical path (three serial rows in one gooey lane, an external repository, a pin move, about 100 widget registrations and a state carry over 300 component types), and I6 is where its expressiveness gap is paid 86 times, through a host-widget directory the ratchet exempts.
**The smallest first slice that would show it** is not the RELOAD panel alone, which proves only a poll-fed text list with no verb, input or focusable control and whose four-tone colouring already needs a `match` the contract lacks; it is the RELOAD list plus a second pilot leg on Settings `setting_row` (a switch, a slider and a choice by kind), counted in host widgets.
**The adopted refinement most likely to cost more than it returns** was a staged, kind-ordered batch apply with a settle window in the follower; its premise (an operating-system event within 100 ms) is false, and it is replaced by one rule.

### I1. The `editor_*` tools: a bounded tree, an inspector that lists every source, a checked patch with undo

**Recommended (owner, 2026-12-04)**

- **Series rows**: HC-06 (surface and renames), HC-10 (`editor_tree`, `editor_inspect`), HC-11 (`editor_patch`, `editor_undo`, `editor_state`).
- **problem**: The only agent tools aimed at the editor's own interface are `blueprint_ui_style_inspect`, which answers one classed node's rules, and `blueprint_relaunch_editor`.
  An agent cannot read the interface as a tree, cannot say which file and line drew a word, and can change a chrome file only by editing text by hand and waiting for a verdict it cannot see.
  Interface design moves agent success by several points where it has been measured: SWE-agent scored 18.0% by default, 10.3% with no edit command and 15.0% editing without a linter (`10.48550_arxiv.2405.15793`), and structured file-level interfaces lifted one model on OSWorld V2 from 5.56% to 25.93% (`10.48550_arxiv.2610.28601`).
- **mechanism**: A tree tool bounds its answer by scope and says so (`read_page(depth, ref)` with a 50,000-character cap, `5ec44f89`; Playwright `browser_snapshot(depth, target)`, `bb306194`).
  A cut keeps each dropped line's id and role (`10.48550_arxiv.2510.03204`).
  Browsers put the file and line on the rule, not the pixel, and mark rules from no file (`3e36c5ca`).
  A protocol's edit address (sheet id and range) goes stale after any edit (`d72cfd2e`), so the address here is a name.
  SWE-agent rejects an invalid edit before it lands; FLOW commits all slots or none and undoes to the old code and data (`10.5281_zenodo.24411134`).
- **sketch**: contract C7 plus these changes, each from a lens and kept by the critic unless marked.
  - `editor_tree` takes `{view?, ref?, at?, depth? = 3, max_chars? = 20,000 (cap 45,000), max_nodes? = 200 (cap 1,000), include? = visible|all, format? = concise|detailed, find?}`.
    The budget is characters because the client's ceiling is: Claude Code saves a result over 50,000 characters to a file (`e8ecdafb`), and a 200-node answer in the contract's twelve-field record is about 70,000 characters ([INFERENCE]; the lens's estimate).
    The default answer is one line per node, cut by depth first; a cut subtree leaves one line naming its parent ref, the count and the first three child ids; hand-built subtrees collapse to one line; the last line says `shown N of M`.
    `find` takes text, word, class, widget or file and returns at most 20 matches with their path from the root: `find: {word: …}` is the route from a sentence on screen to its node without a picture.
  - A ref is a name built from `ViewNodeOrigin`: `<view>/<id>`, `<view>/<id>[<item_key>]`, `<view>@<path>`, or `hand:<index>v<generation>`; a node that has a verb, a `when` or a `for` must carry an `id` (a view check).
    `editor_patch` accepts `at: "#<id>.class"` and an `expect: {id?, widget?}` guard, so an `add_item` that shifts later indices cannot silently edit the wrong node; a stale ref answers with the instruction to read again.
  - `editor_inspect {x, y | ref}` lists candidates `{kind: view_node|rule|word|metric|timing|host_widget|hand_built, file, line, edit: {file, at, value_now}, shared_by}`, so "make this one red" and "make every chip red" are two calls the agent chooses between.
    An unclassed node answers with its view, widget, rect and nearest classed ancestor, not a refusal.
    (Dropped: `overridden_in_rust` and Bevy's `track_location` spawn sites; see `## Dropped ideas`.)
  - `editor_patch {file, edits | changes: [{file, edits}], dry_run?, if_revision?}`.
    The whole new text is read by the file kind's own reader before any write.
    A refusal writes nothing and carries `kind` (closed list), up to five nearest valid names, the line, the file's sha256 and one next call.
    A byte-equal edit answers `unchanged` and writes nothing (a tool that reports success on a no-op scored zero semantic success in `10.48550_arxiv.2608.03327`).
    `changes: [...]` writes several files all or none with one undo, because a new label needs a words file and a view file and neither can pass alone.
    `dry_run: true` is `editor_check`: the lint-before-edit benefit for an agent that edits files natively.
  - **The verdict arrives in two phases** (critic, corrected): a BRP handler is one system run, so `editor/patch` answers `pending` with the revision and the MCP tool polls `editor/state` for up to about 2 s (`ART_POLL_MS` is the precedent).
    The contract's "waits up to 30 frames" is a test rule, not a product rule.
    After the write the handler publishes the path with `project_index::note_written` or hands the bytes straight to `ChromeFiles`, so the verdict arrives next frame; an agent's own file edit keeps the follower's sweep (see I3).
  - **Selector keys need bracket-quoted path segments** (critic, verified): `yaml_surgery` joins paths with `.` and refuses a key containing one, so `rules['.chrome-chip'].fill` is a certain work item of HC-11.
  - `editor_undo` is guarded by `if_revision` and by the value the patch wrote, not by the whole file's hash, so an unrelated edit in the same file does not block it; undo entries keep `before_text` per patch and survive a relaunch in a journal beside `restore-view.yaml` (no blob store); `ChromeVerdicts` keeps a ring of 8 verdicts per path, because one slot per path loses a revision before it is read.
  - `editor_state {list: widgets|verbs|sources|marks|words}` gives the vocabulary once, so an agent writing a view from scratch does not learn it from refusals; a refusal that names a verb or source that does not exist answers `needs_rust` with the route: add it in the area's plugin, build with `--features bevy_dark_factory/editor_dev`, run `editor_relaunch`, send the edit again.
- **why new**: Compose Hot Reload's MCP server gives an agent reload, a screenshot, the semantic tree, logs and input; Dart's server gives a widget tree and a selected widget with its location.
  No tool read puts the file and line on every node of a bounded tree, checks a patch with the file kind's own reader before it writes, or undoes by a guard on the value written.
- **prior art**: [Compose Hot Reload and its MCP server](https://kotlinlang.org/docs/multiplatform/compose-hot-reload.html) (`45cfb062`); [Dart and Flutter MCP server](https://github.com/dart-lang/ai/blob/main/pkgs/dart_mcp_server/README.md) (`9bed1dfa`) and its [issue 424](https://github.com/dart-lang/ai/issues/424) (`d11d5ff4`), where the maintainers decline a location on every tree node because it would "blow up the token counts" and agree a second call that takes ids from the tree; [MCP for Unity `manage_ui`](https://coplaydev.github.io/unity-mcp/reference/tools/ui/manage_ui) (`ec690f4b`), the closest shipped match, which edits a file's text and a live element by name as two separate paths; [Figma's MCP server](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/) (`14da1544`); [godot-mcp](https://github.com/Sciumo/godot-mcp) (`cb45b76c`), which edits through the editor's undo stack; [Flutter's inspector](https://docs.flutter.dev/tools/devtools/inspector) (`202515b4`), whose edits "are reverted on hot reload".
  Engines searcher: tree, screenshot, reload and input for agents is solved (Compose); a checked patch with undo and a file and line per node was not found [INFERENCE].
  Agent-tools searcher: parts standard, the combination novel.
- **critic's verdict**: Keep, with five corrections: the verdict wait (above); dotted keys (above); `editor_inspect` `shared_by` only; no `overridden_in_rust`; `provenance 2` keeps `if_revision` and drops footprint-overlap undo.
  The strongest argument against: with nine adopted refinements HC-10 and HC-11 become a small DevTools, and the agent already has a better patch tool, its own edit tool on files the follower reads; a journal of before and after text re-implements version control.
  The cheapest settle: after HC-09, have the editor-development agent make 20 chrome edits two ways (native edit plus `editor_state` verdicts; `editor_patch`) and compare turns and failed edits with the report clock of I2.
  The nodes of the tree are `hand_built: true` for about 95% of the editor until the migration is far along, so the tree's value arrives with I4 and I6, not before.
- **test**: `editor_tree_fits_the_clients_ceiling_and_says_what_it_cut.rs` (a world with a 1,000-node view and 300 hand-built nodes: the default answer is at most 45,000 characters, has one omission line per cut subtree naming a parent ref and a count, and a `shown N of M` line that adds up); `an_id_address_survives_a_shift_that_breaks_an_index.rs`; `an_editor_patch_that_does_not_read_writes_nothing.rs`.
- **owner's annotation**: The plan's table row, "the editor_* inspector, tree and patch tools | HC-10, HC-11", with decision D5 (new `editor_*` tools appear only on the editor-dev surface).
- **scores**: Evidence 4, Novelty 3, Vision fit 5 (goal 2: the verbs an agent runs are the verbs the keymap dispatches), Leverage 4, Cost 2.

### I2. The report loop: a pick records what drew it, the report reaches the open agent, and the loop is clocked

**Recommended (owner, 2026-12-04)**

- **Series rows**: HC-12 (the pick's `chrome` record), HC-13 (delivery into the open agent), HC-14 (the clock and the close tool), HC-15 (the view comes back after a relaunch).
- **problem**: The 2026-12-03 document measured the loop from a click to changed pixels and found that no stamp marks it in the record, nothing delivers a Cmd+D report into an open agent, and a relaunch loses the person's place.
  Today a report is a file the person must hand over by typing `/fix capture` (`.github/docs/fix-loop.md:59`).
- **mechanism**: Technical Dimensions defines immediate feedback as an imperceptible evaluation gulf demanded automatically, not polled (`10.22152_programming-journal.org_2023_7_13`).
  In a 17-person study every failed validation of AI-generated code came from the group without live feedback, though the difference was not significant (p = .206; `10.1145_3613904.3642495`).
  Claude Code's channels push events into an open session and "Claude Code doesn't acknowledge notifications" (`67a0bbe4`), which is why the acknowledgement here is a tool call.
  omp takes an injected message with `deliverAs` and `aside` "starts a turn when idle" (`omp://extensions.md:386-407`).
- **sketch**: contract C7 rows HC-12 to HC-15.
  - `Pick.chrome` records view, path, file, line, classes, rules, word and route; `editor/report_inbox` and `editor/report_ack` with a poll in the omp extension (`REPORT_POLL_MS = 1000`); `clock.jsonl` with the marks `reported`, `delivered`, `first_write`, `applied`, `relaunched`, `proof` and `verdict`; `restore-view.yaml` restores the workspace, camera and selection.
  - Kept refinements: `ChromeFileChanged` carries a `cause` (`agent_patch` or `external`, default `external`), so a person's own save is not counted as the agent's `first_write` [provenance 1]; a report is stamped with the revision and digest that were live, and the verdict ring lets `editor_reports` say what changed since [provenance 3].
  - Critic's corrections: `Pick` and `Report` are `deny_unknown_fields` and the feedback directory is shared by every build, so `chrome` is written with `skip_serializing_if` and a pick no view spawned writes no key; delivery needs no idle-versus-busy branch, because `aside` starts a turn when idle.
- **why new**: Pick-plus-note-plus-file-and-line is solved for the web (React Grab, Annotai, Agentation), and a push into an open session exists in Claude Code.
  No tool read stamps the chrome that was live, records the rule and word beside the line, or times the loop from report to verdict with each stage named.
- **prior art**: [React Grab](https://github.com/aidenybai/react-grab) (`130cb564`) prints a component stack with file, line and column and the person pastes it; [Annotai](https://forum.elixirforum.com/t/annotai-turn-ui-annotations-into-structured-context-that-ai-agents-can-act-on/) (`0724582e`) is click plus note, development-only, with an in-process MCP server; [Agentation](https://github.com/benjitaylor/agentation) (`03977b26`) hands selectors to the agent "when asked"; [Claude Code channels](https://code.claude.com/docs/en/channels-reference) (`67a0bbe4`) push into an open session, queue while the agent is busy and are a research preview; [Compose Hot Reload's MCP server](https://kotlinlang.org/docs/multiplatform/compose-hot-reload.html) (`45cfb062`) verifies an edit by screenshot and logs.
  Engines searcher: novel among these systems, the verify-by-screenshot half solved.
  Agent-tools searcher: pick, note and file-and-line solved for the web; the clock novel (absence not proved).
- **critic's verdict**: Keep.
  The strongest argument against: this is a one-developer loop with a seven-mark clock, a close tool and a proof hook, and an `aside` injection can interrupt an agent that is mid-build.
  The counter: it is small, off the critical path, and its feasibility is confirmed by omp's own documentation.
  The cheapest settle is a one-hour spike of the extension polling a stub `editor/report_inbox` to measure delivery latency.
- **test**: `a_reports_clock_has_its_marks_in_order.rs`; `a_report_a_newer_build_wrote_is_still_read_by_an_older_one.rs` (a pick with no `chrome` key).
- **owner's annotation**: The plan's table row, "the report loop, citing the 2026-12-03 document's I1, I2, I3, I10 | HC-12 to HC-15", with decision D7 (delivery into an open agent is omp-only; Claude Code reads `editor_reports`).
- **scores**: Evidence 3, Novelty 3, Vision fit 4 (goals 6 and 7: the record is in the repository and the loop is bounded and observable), Leverage 4, Cost 4.

### I3. Development mode and the chrome file table: one reader, two byte sources, one `cfg`

**Recommended (owner, 2026-12-04)**

- **Series rows**: HC-04 (development mode and `ChromeFiles`), HC-05 (the person's and the project's style layers removed), HC-06 (the development surface and renames).
- **problem**: Today the editor reads its style sheet from the source checkout in every build (`style::detected_checkout` is `CARGO_MANIFEST_DIR/../..`), so a release binary on a machine that still has the checkout reads files the release is meant to carry compiled in; nothing marks a development build (`debugger` is in `default`); and the compiled-in chrome is spread over six files and eight `include_*` sites.
- **mechanism**: Firefox's local build symlinks chrome files from the source tree and makes `omni.ja` only when packaging, and a file missing from the table fails loudly (`214eb9f9`).
  `rust-embed` ties disk reads to debug builds and resolves the path differently in the two (`3a3b8b9d`), so the gate must be a named feature.
  Bitsquid compiles data even in development so that development output matches the shipped game (`fb6e55b6`); Vite found two pipelines drift (`1ec8df43`).
- **sketch**: contracts C1 and C2: `editor_dev = ["debugger"]`; `build.rs` emits `COMPILED`; `ChromeFiles` with `Compiled` and `Checkout` byte sources and one reader per file kind; `ChromeFollowPlugin` follows the chrome directories; `ChromeVerdicts`; `editor_source()` moves to `chrome_files.rs`; the style readers read only `ChromeFiles`.
  Refinements kept, from the release, verification and live-reload lenses:
  - The one line is `if cfg!(feature = "editor_dev") { app.add_plugins(DevModePlugin); }` and not `#[cfg(feature = …)]`, because no gate step builds `editor_dev` (`editor.sh:87`, `pre-push:29`, `ci.yml:144` and `build_app.sh:38` all omit it) and a `#[cfg]` line is compiled by nothing, while five rows edit `dev_mode.rs`; `cfg!` is type-checked by the default-feature check on every push and costs nothing in a release, which already ships `DevModePlugin` as library code (to settle with `strings` on one release binary).
  - `blueprint_state.chrome` carries `{source: compiled|checkout, digest}` (not the checkout path to project agents), so a release is proved by what ran.
  - **The follower's sweep is 100 ms, not the 1 s default**: `set_sweep(CHROME_SWEEP = 100 ms)` gives at most about 225 ms from a write to a read (`project_index.rs`: sweep phase, a 100 ms debounce and a 25 ms tick; [INFERENCE]); the first draft's "within 100 ms of the OS event" was false, because the crate has no operating-system watcher.
  - A view refused only because a word, source or timing is missing answers `Refused{waiting_on}` and is re-checked whenever a later words or sheet revision lands; the staged batch window of the live-reload lens is dropped.
  - A test compares the compiled table with the files on disk, and a layout test compares the node tree a development build draws with the tree a release draws.
  - **`editor_source` stays readable** in `SettingsLayer` and is ignored without `DevMode`, and the checkout check moves out of `SettingsLayer::read` into `ChromeFollowPlugin` with a named degrade: `SettingsLayer` is `deny_unknown_fields` and `read` refuses a bad path in every build, which would drop a person's whole settings file at first start.
    The test: `editor_source: /gone/checkout` beside `theme: parchment` applies Parchment in both modes.
  - `CHROME_DIRS` takes `guides/first_map.json` only, not the whole `guides` directory (the other guide scripts have no reader), and skips a directory that does not exist (`follow_tree` needs one) and says so.
- **why new**: The engines in the sources keep the two builds apart by process (cook, pack, export).
  This keeps one reader and one table, gates only the byte source by a feature, and records a verdict per revision for the development side.
- **prior art**: [Flutter's debug-only creation tracking](https://raw.githubusercontent.com/flutter/website/master/src/docs/testing/debugging.md) (`09228d88`) and [Godot's `@tool` and `Engine.is_editor_hint()`](https://docs.godotengine.org/en/stable/tutorials/plugins/running_code_in_the_editor.html) (`5d1a7ee5`) gate by build or run guard; [Eclipse 4's application model](https://www.vogella.com/tutorials/Eclipse4ModelPersistence/article.html) (`5d54d1c3`) names its model file by a product property; [Firefox jar manifests](https://firefox-source-docs.mozilla.org/build/buildsystem/jar-manifests.html) (`214eb9f9`); React Grab and Annotai gate by `NODE_ENV` or a development-only plug.
  Engines searcher: standard; the feature gate plus one reader is a small variation.
  Agent-tools searcher: standard as a dev-only gate.
- **critic's verdict**: Keep, with four corrections (the sweep and the false "OS event"; the settings guard; `cfg!`; `guides`), and a warning: HC-04 is the root of the dependency graph and the largest foundation row, on a 1,459-line `style.rs` and a single test binary; twelve editor test files pin `editor_source`, `UserStyleFile`, `PROJECT_FILE` or `editor_style`.
  The strongest argument against: a cheaper foundation exists, a development override on the existing `include_str!` readers, building the generic table only when HC-11 needs `paths_under`.
  The cheapest settle: time HC-04 alone in the fleet before anything queues behind it, and measure 20 writes at the default sweep and at 100 ms.
- **test**: `without_development_mode_the_editor_reads_only_compiled_chrome.rs` (an edited copy of the chrome draws the compiled value without `DevModePlugin` and the edited value with it); `a_chrome_file_saved_in_the_checkout_reaches_the_running_editor.rs`; `every_compiled_chrome_file_reads_clean.rs`.
- **owner's annotation**: The plan's table row, "development mode and the chrome file table | HC-04 to HC-06", with decisions D2 and D3.
- **scores**: Evidence 4, Novelty 2, Vision fit 4 (goals 2 and 6), Leverage 4, Cost 3.

### I4. Views with bindings and verbs: a panel is a YAML tree, the wiring is data, the verbs are Rust

**Recommended (owner, 2026-12-04)**

- **Series rows**: HC-01, HC-02, HC-03 (the engine in `bevy_gooey`) and HC-09 (the editor's view host and the pilot).
- **problem**: Structure lives in Rust: 1,376 `spawn`, `with_children` and `children!` sites in 103 files and about 1,280 census units in 77 named modules.
  An agent that wants to move a button, add a row or reword a label edits Rust and waits for a 54.8 s incremental build and a relaunch (`.github/docs/fix-loop.md:41,48`); only the look is data.
  Issue #488 measured the other side of it: a panel is mostly procedure (12.8 lines of Rust per authored string), and 8 of 16 panels are tools or live runtime.
- **mechanism**: Unity writes a runtime binding as markup data and keeps the type in C# (`8561d670`); Dioxus re-parses markup and literal props in place and rebuilds for logic (`ed45f979`); Qt shows the leak when bindings are programs (`bf1edac0`); Qt 6.12 patches in place, rebuilds the component, or rebuilds the enclosing one (`770cc1c1`); Flutter keeps state and rejects an edit it cannot apply (`e6e8667d`); Hazel keeps evaluating around a hole (`10.1145_3290327`).
  Adapted: `ViewNode` YAML in `bevy_gooey` with path-only bindings (`<root>(.<field>|[<index>])*`), `when` and `for` with a key, `on_press` and `on_change` naming a verb, sources and verbs registered in Rust, `check` before any respawn, and a respawn that carries person-entered state by node `id`.
  The procedure that #488 measured does not go into the file: it stays in sources (Rust systems that return the data) and verbs (Rust commands), and the irreducibly procedural, such as a canvas, the terminal grid, the code buffer, drag and drop and the viewport, are host widgets.
- **sketch**: contracts C3, C4 and C8.
  `bevy_gooey::view` behind the feature `views`: `ViewDef`, `ViewNode`, `ViewRegistry`, `add_view_source`, `add_view_verb`, `ViewRoot`, `ViewNodeOrigin`, `ViewDefs`, `ViewWords`, `check`.
  The editor's host reads `src/views/<view>.yaml` through `ChromeFiles`, refuses literal text, scopes classes, sources and verbs by area, and spawns `ViewRoot { view }` where the old code spawned a bundle.
  Refinements kept or changed by the critic:
  - `check` answers the nearest valid name and the valid list for a misspelled widget, source, verb or word, refuses an expression with a message that names the missing verb or source, and counts refusals over the migration as the measure of the leak [bindings 1, keep]; `check` compares each `!Format` argument name with the word's placeholders at view sites [verification 4, keep for view sites; a Rust `Words::format` site is checkable only if `require_words` carries argument names].
  - `ViewDef` declares `requires: Vec<String>` (feature tags the host reads) in HC-01, with the behaviour built at HC-31, the first family-only panel; the first draft's "gooey ignores an unknown key" cannot hold because `ViewDef` is `deny_unknown_fields` [release 3, changed].
  - **The state carry is classified before it is promised** [livereload 2, changed]: a gooey test `every_gooey_state_is_classified` lists the person-entered state among 300 `derive(Component)` types and 32 resources (the contract names five; the critic found nine more, `TabsValue`, `TableSort`, `TableSelection`, `TableCursor`, `TableWidths`, `ComboValue`, `ComboListOpen` and entity-holders `DragState`, `Dialog.opener`, `ComboField(Entity)`); a respawn waits while a drag or hold is in progress and rewrites the state that holds an `Entity`.
  - HC-01 registers the constructors the editor calls, twelve first (`button`, `label`, `column`, `row`, `placed`, `row_with`, `column_with`, `text_input`, `heading`, `sized`, `fill_column`, `toggle`, 71% of its direct calls), then the other 60 of the 72 it uses, not all of about 100.
  - **A closed class choice by value**: the contract's `when` handles booleans, but real panels pick among enum values (the RELOAD list's four tones, plan status, a settings control's kind); `ViewNode` gains `class_by: {path, cases: {<value>: <classes>}}`, a closed mapping with no expression language [bindings 2 and critic, an additive field; recorded as an assumed decision on HC-00].
    Plurals are `{one, other}` forms flattened to `<key>.one` and `<key>.other` in `ViewWords`, introduced at HC-23 where the launcher's `ago()` needs them (see I5).
  - **Host widgets are a leaf or a wrapper**, declare a closed `HostReason` and a node budget, and a scan test `the_host_widgets_stay_small` holds them [bindings 3, keep]; the census rule is corrected so the ratchet sees the seven `EntityCommands` layout helpers (`section`, `wrapping_row`, `fill_text`, `rigid_row`, `gapped_row`, `spaced_row`, `end_row`: 105 call sites) that "every `chrome.rs` fn that returns a bundle" misses.
  - **The pilot has two legs**: the RELOAD list, and Settings `setting_row` (a switch, a slider and a choice by `Kind`), whose host widgets are counted.
    More than one host widget, or any panel-sized one, stops the migration and puts options on HC-00 before the nineteen migration lanes fan out; the rule is stated in the contract page.
  - Held back: replacing only the smallest changed subtree [livereload 1, the minimal form is the nearest `id`'d ancestor through the keyed diff; revisit when a respawn is measured as a cost]; typed sources that follow a path into a Rust type [bindings 1].
- **why new**: Unity, Qt, Dioxus and Bevy's BSN each pick a point on the data-to-expression line.
  None of the sources has a file format whose only code is names of verbs and sources registered in the host, with a respawn that carries a stated set of state by id; in Bevy 0.19 BSN has no loader and its wiring is closures (`31195da3`).
- **prior art**: [Eclipse 4's application model](https://www.vogella.com/tutorials/Eclipse4Services/article.html) (`3263d32c`): the workbench is a model saved as `Application.e4xmi` and edited at run time, with handlers as Java classes; [Qt 6.12 hot reload](https://www.qt.io/blog/hot-reload-in-qt-6.12) (`770cc1c1`): stash and restore state written from outside the rebuilt document, the nearest respawn rule; [MCP for Unity `manage_ui`](https://coplaydev.github.io/unity-mcp/reference/tools/ui/manage_ui) (`ec690f4b`): UXML and USS files plus live elements edited by name; [VS Code commands](https://code.visualstudio.com/api/extension-guides/command) (`85ca5f26`): id and title in JSON, handler in code, `when` an expression language; [Godot scenes](https://docs.godotengine.org/en/stable/getting_started/step_by_step/nodes_and_scenes.html) (`02f58c10`).
  Engines searcher: standard as a pattern, novel only in the combination.
  Agent-tools searcher: standard in shape, partly novel in the registry-checked names and the respawn that carries state by id.
- **critic's verdict**: Keep; I4 and I6 carry the most risk of the whole series.
  The strongest argument against is #488's own measurement: the contract lacks `match`, entity props, `is_final` and plurals, so each hard panel becomes a host widget, and `view_widgets/**` is exempt from the ratchet, so the hard half of the UI satisfies the completeness test without being data.
  Every large list (Files, Outliner, Library, Problems: `tree(`, `table(`, `ListView`, `RowSource` in 11 files) is virtualised by gooey and cannot be a per-frame JSON source.
  The cheapest settle is the two-leg pilot, about one lane-day, which ends the argument with a number.
  Rows at risk: HC-03 (the carry sits serial behind HC-01 and HC-02 in one lane on the critical path; its acceptance orders verbs and a plain respawn first, the carry second), HC-01 (scope), HC-09 (the pilot, the pin move, the ratchet seed and the host-widget rule all land there).
  One premise was corrected: the first draft said React "has no keys"; that is the paper's formal model, and React itself has keyed reconciliation.
- **test**: `a_bound_list_follows_its_source.rs` and `a_respawned_view_keeps_its_scroll_and_typed_text.rs` and `every_gooey_state_is_classified.rs` in gooey; `a_view_saved_in_the_checkout_respawns_its_panel.rs` in the editor.
- **owner's annotation**: The plan's table row, "views with bindings and verbs in gooey | HC-01 to HC-03, HC-09", with decisions D1 and D4 (wiring is data, verbs are Rust; YAML view files; the engine in `bevy_gooey`).
- **scores**: Evidence 3, Novelty 3, Vision fit 5 (goals 1, 2 and 4: a crate that earns its place alone, one vocabulary for the person and the agent), Leverage 5, Cost 1.

### I5. Words and timings as data: every drawn string is a key, every perceptible delay is a number

**Recommended (owner, 2026-12-04)**

- **Series rows**: HC-07 (words), HC-08 (timings).
- **problem**: Every drawn word, and every toast, loading and fade timing, is a Rust literal or constant; the 2026-12-03 research (its I8) proposed making them a style layer so changing them needs no build.
  A words file is a better home than a style layer: a word has an owner area, placeholders and a required-ness check, and a timing is a number with a unit.
- **mechanism**: Fluent keeps the id apart from the text, with variables and selectors (`17e2ec84`, `50b8c088`); gettext uses the text as the key, so editing a sentence re-triggers a human check (`7e86dee0`); `i18n-tasks` separates a missing-key check from an unused-key pass and needs a magic comment for a computed key (`5ad1f0f7`); Firefox prescribes an explicit map over computed ids (`772a563c`).
  Silent fallback to the default text is the common failure in practice (`10.18293_seke2015-018`).
  Adapted: `src/words/<area>.yaml` (`<area>.<key>`), `Word`, `Words`, `WordText`, `require_words`, a hard refusal for a required word that is missing in either build, a full-app test that refuses a word no view and no `require_words` list names; timings as `metrics.timing` keys with the unit in the name (`toast.linger_s`), `require_timings` and an unread-key refusal.
- **sketch**: contracts C5 and C6.
  Refinements kept or changed:
  - **Plurals** [bindings 2, changed]: a word may be `{one, other}` forms chosen by a `count` argument, flattened to `<key>.one` and `<key>.other` so `ViewWords` stays `HashMap<String, String>`, introduced at HC-23 for the launcher's `ago()`; a count of 13 plural-or-pronoun sites in the first draft is 14 hits of which six are `== 1 { "" } else { "s" }` and five are agent replies in `ops_*.rs` and `catalog.rs` that C5 says are not words.
  - A word two areas draw lives in `common.yaml`; at view sites each `!Format` argument name must equal the word's placeholders [verification 4, view sites only].
  - The corpus is larger than the first estimate: at least 478 drawn-string sites with a literal first argument (412 distinct, 153 with placeholders) and 234 literal `.note(` calls, against 251 authored strings in panel `spawn_*` bodies (#488); the true key count is probably 1,000 to 1,500 ([INFERENCE]).
- **why new**: The sources show string tables; none checks both directions (a used key that is missing and a defined key that nothing draws) at test time for a UI that is also an agent's editing surface.
  Supersedes the 2026-12-03 I8 (words and timings as a style layer).
- **prior art**: [Fluent](https://projectfluent.org/) (`17e2ec84`), [Fluent for Firefox developers](https://firefox-source-docs.mozilla.org/l10n/fluent/tutorial.html) (`772a563c`), [`i18n-tasks`](https://github.com/glebm/i18n-tasks) (`5ad1f0f7`), [VS Code command titles](https://code.visualstudio.com/api/extension-guides/command) (`85ca5f26`): the title sits in JSON beside the id and the handler is in code.
  Engines searcher: standard for words as data; the two-way check and timing keys were not found in these pages.
  Agent-tools searcher: no agent-tool prior art; standard as a format.
- **critic's verdict**: Keep, with the plural change above.
  The strongest argument against: the marginal value is low for an agent that can already grep a sentence and edit it, bought with about a thousand invented keys, area-ownership and `common.yaml` negotiation across 19 parallel lanes, and a loss of greppability ("where is this sentence drawn" needs a key lookup, answered by `editor_inspect`).
  The value is the 55 s build, which the relaunch restore of I2 already shortens.
  The cheapest settle: convert the 108 `.note(` sites of `editor.rs` in a spike and sort them into plain, parameterised, plural or conditional, and assembled from fragments; if the fragment class is large the word model needs a fragment join, not only `{name}`.
- **test**: `every_word_is_drawn_somewhere.rs` and `every_timing_in_the_sheet_is_read.rs` (full app).
- **owner's annotation**: The plan's table row, "words and timings as data | HC-07, HC-08", with decision D4 and the 2026-12-03 I8.
- **scores**: Evidence 3, Novelty 2, Vision fit 4, Leverage 3, Cost 3.

### I6. The pixel-identical migration, held by a ratchet

**Recommended (owner, 2026-12-04)**

- **Series rows**: HC-19 to HC-36 (the migration lanes, one per area) and HC-37 (the table reaches zero).
- **problem**: Converting 77 named modules and 28 unnamed files is a rewrite of the editor's UI; each conversion can change a pixel, a hit target or a keyboard path, and no one can review 1,280 units by eye.
- **mechanism**: A census that only goes down already holds the raw-node count at 0 (`tests/the_editor_keeps_its_raw_nodes_counted.rs`); a two-run baseline of the editor on a throwaway project (30 stills, 28 identical between runs and the two Agent-workspace stills differing only in a ticking clock) shows an exact pixel check is possible at this scale; FLOW rehearses a change before it replaces anything (`10.5281_zenodo.24411134`).
  Adapted: `the_chrome_is_built_from_views.rs` with a per-file `HAND_BUILT_LEFT` table that must equal the count, `chrome_scan_support.rs` as the one scanner, and the director's pixel check after every two migration merges.
- **sketch**: contract C8 and the migration row template, with these changes from the critic and the lenses:
  - The census rule counts calls of every registered widget name, `chrome::<fn>(` for each host widget, and every `pub fn` of `chrome.rs` that spawns and is called from another module (bundle- or `EntityCommands`-returning), excluding colour and size getters such as `ink`; the first rule missed 105 call sites.
  - The seed is measured, not estimated: the director runs the census over a copy of the tree before wave 3 and puts the real numbers in the table; one worker converts one 20-unit module (`badges.rs`, 21 units) first and times minutes per unit.
  - The pixel check builds the base and the tip with the same features; the release is `family_all`, so the family-only panels (HC-31) need a second baseline built with `family_all`; `style_inspector` is development-only and the `terminal_shell` stage is already refused, and the launcher still moves with every changelog line.
  - A development build's laid-out node tree equals a release's for an unedited checkout (a test), which also catches first-read timing [release 4, keep].
  - **Brought forward from the held-back list**: a frozen per-stage list of interactive targets in Tab order with rects and tooltips, reusing `every_target_is_big_enough_or_spaced`, because the pixel check is blind to focus order, hit targets, tooltips and covered buttons [verification 1, the cheap half; the drift ledger is dropped].
- **why new**: Ratchets and golden images are standard.
  The combination here is a census whose unit is a registered widget name and a two-run noise mask for the pixel check, with the escape hatch (host widgets) held by a budget scan.
- **prior art**: [Storybook's MCP server](https://storybook.js.org/docs/ai/mcp/overview) (`c03a399d`) maps uncommitted changes to the stories they affect and returns rendered PNGs; Eclipse 4's compatibility layer converts old extension points into model elements at start (`ccae6f7c`); no tool read describes a census ratchet or a pixel mask as a migration gate.
  Engines searcher: standard for ratchets and golden images.
  Agent-tools searcher: parts standard; the ratchet as a migration gate was not found.
- **critic's verdict**: Keep, with I4 carrying the same risk.
  The strongest argument against: the ratchet measures the presence of widget calls, not fidelity, and `view_widgets/**` is exempt, so a lane under a time budget can reach zero by moving a panel into a host widget; about 1,280 units over 19 lanes, seven in parallel, with merge hot spots (`HAND_BUILT_LEFT`, `words/common.yaml`, `tests/all.rs`, `CHANGELOG.md`) and one director doing review, merge, a 20-minute gate and a pixel check per row.
  Rows at risk: HC-19 and HC-20 (`editor.rs` is 22,074 lines with about 320 units, and the Map inspector is #488's one hybrid), HC-21 (`tiles.rs`, about 318 units), HC-27 (12 shell modules), HC-36 (the catch-all) and HC-18.
- **test**: `the_chrome_is_built_from_views.rs` with an empty table (HC-37); `the_host_widgets_stay_small.rs`.
- **owner's annotation**: The plan's table row, "the pixel-identical migration held by a ratchet | HC-19 to HC-37".
- **scores**: Evidence 3, Novelty 2, Vision fit 5 (goal 5: every visible change ships a picture; here, none changes), Leverage 3, Cost 1.

### I7. Defaults, assets and keys as data

**Recommended (owner, 2026-12-04)**

- **Series rows**: HC-16 (default dock layouts and settings defaults), HC-17 (icon sheet, splash, fonts), HC-18 (command titles as words and the key census as a chrome file).
- **problem**: The default dock layouts, the settings defaults, the icon sheet and its names, the splash, the fonts and the key census are Rust constants or `include_bytes!`; the keymap screen and the palette read the census from a `const` (`keys.rs:1542`, 19 qualified references outside `keys.rs`).
- **mechanism**: Bitsquid and *Game Engine Architecture* keep resources as data that tools and runtime read through one resource manager (`fb6e55b6`; Game Engine Architecture, 3rd edition); Firefox lists chrome files in jar manifests (`214eb9f9`).
  Adapted: `src/defaults/*.yaml` and `assets/ui/*` read through `ChromeFiles`; command titles become words (`commands.<id>`) and `bindings()` replaces the `BINDINGS` const.
- **sketch**: HC-16 to HC-18 as in the rows; the semantic rule "a changed default applies only to workspaces whose layout equals the old default" is the one place this idea can strand a person's layout silently, so it carries a test that a customised layout is untouched.
- **why new**: Not new: an application of I3 to the remaining constants, kept as its own idea so the rows read as three families.
- **prior art**: [Eclipse 4](https://www.vogella.com/tutorials/Eclipse4Services/article.html) (`3263d32c`, `5d54d1c3`) keeps commands, handlers, key binding contexts and layout in its model, and `IThemeEngine` switches styling at run time; [VS Code's keybindings](https://code.visualstudio.com/api/references/when-clause-contexts) (`d1fccaf1`) are JSON with a `when` clause.
  Engines searcher: solved or standard.
  Agent-tools searcher: standard; no MCP server read has an equivalent.
- **critic's verdict**: Keep, and cut it first if the series must shrink.
  It has the lowest value per risk of the seven: HC-16 introduces process-global swapped defaults in one test binary, the hazard #497 fixed for the text scale (`ui.rs:447`); fonts and the icon atlas change rarely; no row depends on HC-16 or HC-17, and HC-27 and HC-29 wait only on HC-18 (which touches 52 word references in 19 files and the document-count tests `the_documents_state_the_codes_own_counts.rs` and `every_comment_names_what_exists.rs`).
- **test**: `a_workspaces_default_layout_is_its_chrome_file.rs`; `the_key_census_is_read_from_its_chrome_file.rs`; `a_customised_layout_is_not_touched_by_a_changed_default.rs`.
- **owner's annotation**: The plan's table row, "defaults, assets and keys as data | HC-16 to HC-18".
- **scores**: Evidence 2, Novelty 1, Vision fit 3, Leverage 2, Cost 4.

## Dropped ideas

One line each, with the reason.
A refinement that a lens proposed and the critic or the prior-art search removed is listed here; the ones kept are in the idea they refine.

- **A staged, kind-ordered batch apply with a 150 ms window and a 300 ms refusal hold in the follower** (live-reload lens): its premise, an operating-system event within 100 ms, is false because the follower polls; it adds 150 to 450 ms to a path whose budget is about 1 s; and it guards a race that two successive agent calls seconds apart rarely produce.
  Replaced by one rule: a view refused only because a word, source or timing is missing is re-checked whenever a later words or sheet revision lands (I3).
- **`overridden_in_rust` in `editor_inspect`** (Night Shift lens): the lens itself says whether gooey's rules overwrite a Rust-set `BackgroundColor` is not established; only `shared_by` is kept (I1).
- **Spawn locations for hand-built nodes through Bevy's `track_location`** (Night Shift lens): the cost in a development build is unmeasured, and Flutter's version of it is a compile-time transform with a visible side effect, identical const widgets differing (`09228d88`).
- **Footprint-overlap undo** and **a blob store for before-text** (provenance lens): `if_revision` and the value guard cover the first; the files sit in git, so the second re-implements version control.
- **Replacing only the smallest changed subtree on a respawn** (live-reload lens, in full): held back, not dropped; the minimal form (the nearest `id`'d ancestor through the keyed diff) is revisited when a respawn is measured as a cost (I4).
- **Typed sources that follow a path into a Rust type** (bindings lens): held back; the first panels convert with a boolean source per variant, and each migration row records one that needs more.
- **`editor_schema`, a JSON Schema generated from the live registry** (bindings lens): held back; `editor_state {list: …}` gives the vocabulary first, and whether `!Word k` tags validate against a generated schema is unverified.
- **A digest manifest of the compiled chrome checked against the tag by the release script** (release lens): held back, because it needs release-script changes outside the series; the compiled-equals-disk test is kept (I3).
- **A drift ledger beside every still** (verification lens): dropped; only the cheap half, a Tab-order and target-rect list per stage, is brought forward (I6).
- **`needs_rust` naming registration locations through `#[track_caller]`** (Night Shift lens): deferred; the route text is kept (I1).
- **A retriever step that prunes the tree with a model** (FocusAgent): "the retriever adds a mean 7.6 s per step" (line 530 of the note), which would break the one-second promise; deterministic caps do not pay it.
- **A still returned with every tool answer** (Night Shift lens): no source shows a gain that justifies about 2,000 vision tokens per call on structural edits, and `blueprint_snip` already cuts the rectangle.

### Not reviewed

The 2026-12-03 document's I4 to I7, I9 and I11 (the note card, the send field, the parked wait, the pending-question clock) belong to the report loop's person-facing half and are outside this series; they were neither re-scored nor changed.

## Guidance this contradicts

Every hit is `repo/path:line`, what it says, and what this research says.
A quotation is verbatim, checked against the file; where the text is a description of several places it is marked `in summary` and is not in quotation marks.
Nothing outside the research worktree was edited: fixing the guidance is `/dark-inc-feature-backlog`'s job.
The labels D1 to D7 are the owner's decisions listed under `### Decided before the research`.
A generated file is recorded with its source: `docs/mcp-tools.md` is generated from the tool descriptions in `crates/dark_factory_mcp/src/docs.rs`, and `docs/guide/reload-contract.md` rows 94 and 106-149 come from `blueprint_model::reload`.

### The editor (`bevy_dark_factory`)

- `bevy_dark_factory/docs/guide/data-files.md:324` says "`editor_source` — the user's file only … where the editor reads its own style sheet live and where the editor development agent works"; this research (D2): Read only in a build with editor_dev; a release reads no checkout; the setting names the checkout for development mode only.
- `bevy_dark_factory/docs/guide/data-files.md:328` says "a style sheet … layers … the person's `<config_dir>/Blueprint/style.yaml`, and the project's `assets/blueprint/editor_style.yaml`"; this research (D3): One compiled sheet of base plus theme; person and project layers removed; development mode reads checkout chrome files.
- `bevy_dark_factory/docs/guide/data-files.md:332` says "A build run outside its checkout reads the base and theme layers compiled into it; `editor_source` … names another checkout"; this research (D2): A release reads compiled copies only; editor_dev reads the checkout.
- `bevy_dark_factory/docs/guide/data-files.md:334` says, in summary, Live reload: … the person's `style.yaml` by the folders it follows outside the project; this research (D2,D3): Live reload exists only in an editor_dev build via ChromeFollowPlugin; the person's style.yaml is gone.
- `bevy_dark_factory/docs/guide/data-files.md:278` says, in summary, Read by `blueprint_feedback_list`, which needs no `--project`; this research (D5): Name editor_reports, served only on the editor_dev surface.
- `bevy_dark_factory/docs/guide/reload-contract.md:66` says, in summary, `editor_style` … laid over … the user's `<config_dir>/Blueprint/style.yaml`; refused in `blueprint_state.reloads`; this research (D3): Delete the row: editor_style leaves the registry; verdicts move to editor_state.
- `bevy_dark_factory/docs/guide/reload-contract.md:94` says "`editor_surface` … no file reads them today … until one does a change is a rebuild"; this research (D1,D2,D4): Generated from reload.rs; a release compiles chrome in, and editor_dev reads views, words, defaults and assets from the checkout.
- `bevy_dark_factory/docs/guide/reload-contract.md:106,119,149` says, in summary, all 15"; "`editor_style` … through `map_files::WATCHED_HERE`"; "every kind … `editor_style`; this research (D3): Recount readers and the 39-kind total once editor_style is removed.
- `bevy_dark_factory/docs/guide/keys.md:67` says "Click a rule in the project's `editor_style.yaml` … Edit the file and the editor redraws at once"; this research (D2,D3): Rules live in checkout chrome files, visible in editor_dev only; a project cannot restyle the editor.
- `bevy_dark_factory/docs/guide/keys.md:68` says "`Option+Cmd+D`"; this research (Any time, when the editor runs from its source checkout): Open the editor development agent" | D2 | State that the chord exists only in an editor_dev build.
- `bevy_dark_factory/docs/guide/agents.md:207` says "`blueprint_ui_style_inspect` answers the same question at a point without the overlay"; this research (D5,D2): Name editor_inspect; served on the editor_dev surface only.
- `bevy_dark_factory/docs/guide/agents.md:231` says "`blueprint_ui_style_inspect` says why the editor's own interface looks … The editor's look is that sheet … read live"; this research (D5,D2): Name editor_inspect; reply gains view, path, file, line and word; the sheet is read live only in editor_dev.
- `bevy_dark_factory/docs/guide/agents.md:235` says "`blueprint_relaunch_editor` is the editor development agent's … after `cargo build -p bevy_dark_factory`"; this research (D5,D2): Name editor_relaunch; the build needs `--features bevy_dark_factory/editor_dev`; view and selection restored (HC-15).
- `bevy_dark_factory/docs/guide/agents.md:285,302` says, in summary, tool; this research (`blueprint_feedback_list`): `blueprint_project_feedback_list`"; "`blueprint_feedback_list` needs nothing" | D5 | Editor reports become editor_reports; the project list keeps its name.
- `bevy_dark_factory/docs/mcp-tools.md:13,96,98` says, in summary, generated text naming `blueprint_feedback_list`, `blueprint_ui_style_inspect`, `blueprint_feedback_file_issue`; this research (D5): Generated from crates/dark_factory_mcp/src/docs.rs; regenerate after rename with `cargo run -q -p dark_factory_mcp -- --emit-docs > docs/mcp-tools.md`.
- `bevy_dark_factory/docs/mcp-tools.md:251,261,331,341` says, in summary, headings `### blueprint_ui_style_inspect`, `### blueprint_relaunch_editor`, `### blueprint_feedback_list`, `### blueprint_feedback_file_issue`; this research (D5): Regenerated as editor_inspect, editor_relaunch, editor_reports, editor_report_file_issue.
- `bevy_dark_factory/crates/dark_factory_mcp/README.md:42` says "`--hide-tools <a,b>` … a benchmark arm, not a permission"; this research (D5): Add `--surface project|editor_dev`; every editor_* tool is hidden on the project surface.
- `bevy_dark_factory/crates/dark_factory_mcp/README.md:67-68` says, in summary, Reports; this research (`blueprint_feedback_list` …"; "The editor itself): `blueprint_ui_style_inspect`, `blueprint_relaunch_editor`" | D5 | Rename to editor_reports, editor_report_file_issue, editor_inspect, editor_relaunch; list under editor_dev surface.
- `bevy_dark_factory/crates/dark_factory_mcp/src/docs.rs:226,246,504,524` says, in summary, entry names `blueprint_ui_style_inspect`, `blueprint_relaunch_editor`, `blueprint_feedback_list`, `blueprint_feedback_file_issue`; this research (D5): Rename the four entries; mcp-tools.md is generated from them.
- `bevy_dark_factory/crates/dark_factory_mcp/src/docs.rs:327` says, in summary, the three colours a person's style layer derived it from; this research (D3): "the three colours the editor's sheet derived it from".
- `bevy_dark_factory/crates/dark_factory_mcp/src/main.rs:35,37,43,44` says, in summary, doc-table rows naming `blueprint_feedback_list`, `blueprint_feedback_file_issue`, `blueprint_ui_style_inspect`, `blueprint_relaunch_editor`; this research (D5): Rename to editor_* and mark the four as editor_dev surface only.
- `bevy_dark_factory/crates/dark_factory_mcp/src/main.rs:292,306,523` says, in summary, doc headings "The parameters of `blueprint_feedback_file_issue`", "…`blueprint_feedback_list`…", "…`blueprint_ui_style_inspect`; this research (D5): Rename with the tools.
- `bevy_dark_factory/crates/dark_factory_mcp/src/guide.md:7` says "read `blueprint_feedback_list` for the reports about Dark Factory itself"; this research (D5): `editor_reports`.
- `bevy_dark_factory/crates/dark_factory_mcp/src/guide.md:90` says "**Two tools for the editor's own interface, not the project.** `blueprint_ui_style_inspect` … `blueprint_relaunch_editor` is only the editor development agent's"; this research (D5,D2): editor_inspect and editor_relaunch, present only on the editor_dev surface.
- `bevy_dark_factory/crates/dark_factory_mcp/src/guide.md:92` says "`blueprint_feedback_file_issue` takes the capture you already made"; this research (D5): `editor_report_file_issue`, editor_dev surface.
- `bevy_dark_factory/crates/blueprint_model/src/reload.rs:209-210` says, in summary, `editor_style` … laid over … the user's `<config_dir>/Blueprint/style.yaml`; this research (D3): Remove the editor_style kind and its guide row.
- `bevy_dark_factory/crates/blueprint_model/src/reload.rs:443-445` says "The editor's own panels, colours and key chords … no file reads them today … until one does a change is a rebuild"; this research (D1,D2,D4): Compiled into a release; an editor_dev build reads chrome files (views, words, defaults, icons, fonts) from the checkout.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style.rs:11-12` says, in summary, 3.
  **user** — `<config_dir>/Blueprint/style.yaml`; 4.
  **project** — `assets/blueprint/editor_style.yaml`; this research (D3): Delete both layers; the module header lists base and theme only.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style.rs:14-16` says "**Base and theme are read from the checkout when the editor runs from one** … Without a checkout they are the compiled copies"; this research (D2): Checkout read only in an editor_dev build; a release reads compiled copies.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style.rs:37` says "refused in `blueprint_state.reloads` (kind `editor_style`)"; this research (D3,D5): Refusals go to the chrome verdicts reported by editor_state.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style.rs:58,65,73` says, in summary, `KIND = "editor_style"`; `PROJECT_FILE`; SOURCE_MARK doc; this research (D3): Delete KIND and PROJECT_FILE with their layers; SOURCE_MARK doc should name the chrome checkout for editor_dev.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style.rs:830-844` says, in summary, The checkout this binary was built from, when it is still on disk"; editor_source doc "the editor-development agent works in it; this research (D2): Detect the checkout only in an editor_dev build.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style/editor.yaml:1-2` says "Edit it while the editor runs from this checkout and the window changes about a second after the save"; this research (D2): Live only in an editor_dev build; a release draws the compiled copy.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style/editor.yaml:6` says "`<config_dir>/Blueprint/style.yaml`, then a project's `assets/blueprint/editor_style.yaml`; a later layer wins"; this research (D3): Base then theme only.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style_inspect.rs:9-10` says, in summary, a rule in another layer (…, the person's `style.yaml`) … clipboard"; "(`editor_style.yaml`); this research (D3): Chrome files of the checkout only; no person or project layer.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style_inspect.rs:12` says "`blueprint/ui_style_inspect` answers the same question for an agent"; this research (D5): Rename to `editor/inspect`, a development-only BRP command.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style_inspect.rs:106` says, in summary, The layer it was read from: style/editor.yaml, a theme's file, the person's style.yaml, the project's; this research (D3): Remove the person's and project's entries.
- `bevy_dark_factory/crates/bevy_dark_factory/src/map_files.rs:40-43` says, in summary, `editor_style`: the project's style-sheet layer"; `WATCHED_HERE` lists `editor_style`; this research (D3): Drop editor_style from WATCHED_HERE and its comment.
- `bevy_dark_factory/crates/bevy_dark_factory/src/main.rs:182-184` says "**The user's style layer** (`style.rs`): only the binary names it, so no test reads the real one."; this research (D3): Delete the UserStyleFile insert and comment.
- `bevy_dark_factory/crates/bevy_dark_factory/src/settings.rs:539-542` says "**The editor's own source checkout** (`crate::style::editor_source`): where the base style sheet is read and watched"; this research (D2): A development-only setting; a release has none.
- `bevy_dark_factory/crates/bevy_dark_factory/src/settings.rs:784-786` says, in summary, same doc on the `editor_source: Option<PathBuf>` field; this research (D2): Same: development-only.
- `bevy_dark_factory/crates/bevy_dark_factory/src/chrome.rs:1181-1182` says "so a project's skin restyles both and the editor keeps one place that decides a ground"; this research (D3): A project cannot restyle the editor; the band ground comes from the compiled skin tone.
- `bevy_dark_factory/crates/bevy_dark_factory/src/chrome.rs:1205-1207` says, in summary, So a *project's* skin can restyle the bands today without a protected assertion moving; this research (D3): Remove; the bands take the compiled skin tone.
- `bevy_dark_factory/crates/bevy_dark_factory/src/terminal_agent.rs:59-68` says, in summary, `EDITOR_DEV_DIR`; `NO_CHECKOUT` "run the editor with cargo run, or set editor_source in settings.yaml; this research (D2,D4): Editor-dev exists only with editor_dev; drop the editor_source advice; the message is a word.
- `bevy_dark_factory/crates/bevy_dark_factory/src/relaunch.rs:1-3` says "The editor relaunches itself on a new build … (`blueprint/relaunch_editor`)"; this research (D5): `editor/relaunch`, a development-only BRP command; tool `editor_relaunch`.
- `bevy_dark_factory/crates/bevy_dark_factory/src/args.rs:207` says "what a relaunch the agent asked for (blueprint_relaunch_editor) starts"; this research (D5): `editor_relaunch`.
- `bevy_dark_factory/docs/design/text-roles.md:9` says "the editor's live style sheet, `crates/bevy_dark_factory/src/style/editor.yaml`"; this research (D2): Live only in editor_dev; release draws compiled values.
- `bevy_dark_factory/docs/design/layout-model.md:6-8` says, in summary, `metrics.layout` values and class rules of the editor's live style sheet; this research (D2,D3): Still the chrome sheet; live only in editor_dev; no person or project layer.
- `bevy_dark_factory/docs/design/icon-vocabulary.md:34,40-43` says, in summary, `crates/bevy_dark_factory/src/icons.rs`, an embedded PNG atlas"; "named at `icons.rs`'s `ICONS` (24 names …); this research (D4): Names move to assets/ui/icons.yaml; the sheet is a chrome file read through ChromeFiles.
- `bevy_dark_factory/docs/design/panel-authoring-format.md:57` says "Extracting the 251 strings into a text file would leave ~3,000 lines of behaviour"; this research (D1,D4): Historical baseline: strings go to src/words and panels to src/views; mark as superseded.
- `bevy_dark_factory/README.md:86` says "three themes that recolour the editor live"; this research (D2): Themes recolour live only in editor_dev; the theme choice stays a person's setting.
- `bevy_dark_factory/.omp/commands/editor-dev.md:28` says, in summary, **Find what styles a node** … `blueprint_ui_style_inspect` at the node's pixel; this research (D5): `editor_inspect`.
- `bevy_dark_factory/.omp/commands/editor-dev.md:33` says "the editor's own checkout and the person's `style.yaml` are not, so those rows put `path:line` on the clipboard"; this research (D3): Drop style.yaml; chrome files are the only layer.
- `bevy_dark_factory/.omp/commands/editor-dev.md:35` says "`blueprint_state` — its `reloads` must show `editor_style` applied and no refusal"; this research (D3,D5): Verify through `editor_state`'s per-file verdicts.
- `bevy_dark_factory/.omp/commands/editor-dev.md:§4 (code block)` says, in summary, `cargo build -p bevy_dark_factory --features debugger`; this research (D2): Add `--features bevy_dark_factory/editor_dev`; `debugger` alone is not development mode.
- `bevy_dark_factory/.omp/commands/editor-dev.md:52` says "Then call **`blueprint_relaunch_editor`**"; this research (D5): `editor_relaunch`.
- `bevy_dark_factory/.omp/commands/editor-dev.md:78` says "The words of the interface, the icon atlas …, toast and loading timings"; this research (Rust and assets): no: build and relaunch" | D4 | Words in src/words, timings in metrics.timing, icons in assets/ui/icons.yaml; live in editor_dev.

### The workbench (`dark-incorporated`) and the managed skill

- `dark-incorporated/.omp/commands/fix.md:55` says, in summary, `blueprint_ui_style_inspect` at its pick's pixel; this research (D5): `editor_inspect`.
- `dark-incorporated/.omp/commands/fix.md:63` says "**style**: … `blueprint_ui_style_inspect` at the pick's pixel resolves it to a rule"; this research (D5): `editor_inspect`, which names view, file, line and word.
- `dark-incorporated/.omp/commands/fix.md:64` says "Follow `bevy_dark_factory/.omp/commands/editor-dev.md` sections 2, 3 and 7, which say where taste lives"; this research (D4): Section 7 must list words, icons and timings as chrome files.
- `dark-incorporated/.omp/commands/fix.md:76` says "**relaunch**: everything else in Rust."; this research (D4): Words, timings, icons and default layouts are files; relaunch only for Rust.
- `dark-incorporated/.omp/tools/editor.sh:4` says, in summary, `editor.sh build` cargo build the editor and its MCP server; this research (D2): The dev build needs `--features bevy_dark_factory/editor_dev`.
- `dark-incorporated/.omp/mcp.json:1` says, in summary, `"args":[]` for dark_factory_mcp; this research (D5): `["--surface","editor_dev"]` for the workbench's editor-dev use.
- `~/.omp/agent/managed-skills/bevy-dark-factory-editor-dev/SKILL.md:8` says "The editor's look is a layered style sheet it reads live"; this research (D2,D3): A compiled sheet; live only in an editor_dev build.
- `~/.omp/agent/managed-skills/bevy-dark-factory-editor-dev/SKILL.md:22` says "Configure the MCP server by hand from `<data_dir>/agents/editor_dev/mcp.json`"; this research (D5): The config must carry `--surface editor_dev`.
- `~/.omp/agent/managed-skills/bevy-dark-factory-editor-dev/SKILL.md:29-30` says, in summary, Find the rule and line first with `blueprint_ui_style_inspect`; … `blueprint_state` (`reloads`: `editor_style` applied) … No build.; this research (D5,D3,D2): `editor_inspect`; verify with `editor_state`; chrome files are live only in editor_dev.
- `~/.omp/agent/managed-skills/bevy-dark-factory-editor-dev/SKILL.md:33` says "then `blueprint_relaunch_editor`"; this research (D5): `editor_relaunch`.
- `~/.omp/agent/managed-skills/bevy-dark-factory-editor-dev/SKILL.md:50` says "Every chord, census and fixed … `settings.yaml` `keymap:`"; this research (D4): Defaults move to src/defaults/keys.yaml; `keymap:` holds only the person's overrides.
- `~/.omp/agent/managed-skills/bevy-dark-factory-editor-dev/SKILL.md:51` says "UI copy, icon atlas, toast/loading timings"; this research (Rust/assets: build and relaunch"): D4 | Words, icons and timings are chrome files, live in editor_dev.
- `~/.omp/agent/managed-skills/bevy-dark-factory-editor-dev/SKILL.md (Start section)` says, in summary, `cargo run -p bevy_dark_factory --features debugger`; this research (D2): Development mode needs `--features editor_dev`.

### The organisation repository (`.github`)

- `dark-incorporated/.github/docs/fix-loop.md:14` says "box 5 marks words in the chrome bar … those words are written in Rust"; this research (D4): Words live in src/words/*.yaml and change live in editor_dev.
- `dark-incorporated/.github/docs/fix-loop.md:41` says, in summary, image alt: "a style or data edit needs no build; a Rust edit needs a 54.8 s build; this research (D2,D4): No build only in an editor_dev build from the checkout; words, views and defaults are files too.
- `dark-incorporated/.github/docs/fix-loop.md:47` says "A style edit shows on screen about a second after you save it, with no build"; this research (D2): Only in an editor_dev build from the checkout; a release draws the compiled look.
- `dark-incorporated/.github/docs/fix-loop.md:59` says "press `Cmd+D` … type a note and run `/fix capture`"; this research (D7): The report is delivered into the open editor-dev agent; no typed command.
- `dark-incorporated/.github/docs/fix-loop.md:85` says, in summary, `style`; this research (… `blueprint_ui_style_inspect` at its pixel resolves it to a rule): save style/editor.yaml; no build" | D5,D2 | `editor_inspect` names view, path, file, line; save the chrome file; no build in editor_dev.
- `dark-incorporated/.github/docs/fix-loop.md:88` says "`relaunch`"; this research (everything else in Rust, like the words in the chrome bar (5)"): D4 | Words are a file; relaunch only for Rust.

### The research record and the plan's contract

- `bevy_dark_factory/docs/design/panel-authoring-format.md` §5 (issue #488) recommends "Option 3, scoped narrowly", measures 12.8 lines of Rust per authored string and says a text form for a tool or live-runtime panel would be "a second path"; D1 goes further than that recommendation (every chrome panel is a view).
  This research does not change D1; it answers #488 with a two-leg pilot and a host-widget budget (I4), and keeps #488's Option 3 as the fallback for field-table panels (see `## Alternatives and what would decide them`).
- `docs/research/2026-12-03-live-agent-session-shortest-edit-loop.md` I8 recommends that the interface's words and toast timings "become a style layer"; this research supersedes it with words files and `metrics.timing` (I5).
  The older document is not edited.
- The plan's contract page (`docs/design/hot-chrome.md` on the integration branch) is amended by this research, as the plan allows; none of the amendments touches an owner decision:
  - C1: the one line is `if cfg!(feature = "editor_dev") { app.add_plugins(DevModePlugin); }`, not `#[cfg(feature = …)]` (I3).
  - C2: `CHROME_DIRS` takes `guides/first_map.json`, not `guides`; a missing directory is skipped and said; `ChromeVerdicts` keeps a ring of 8 per path, not one slot; the follower's sweep is `CHROME_SWEEP` = 100 ms; `ChromeFileChanged` carries a `cause`; `blueprint_state.chrome` carries `{source, digest}`; `editor_source` stays a readable `SettingsLayer` key (I3).
  - C3: `ViewDef` gains `requires: Vec<String>`; `ViewNode` gains `class_by: {path, cases}`; plural forms are flattened keys (I4, I5).
  - C4 and C8: the registration and census rule covers every spawning `pub fn` of `chrome.rs` that another module calls, including the `EntityCommands` helpers; host widgets declare a `HostReason` and a node budget; the pilot has two legs with a stop rule (I4, I6).
  - C7: the patch verdict is two-phase (`pending`, then polled); `editor_tree` is budgeted in characters; `#id` addresses, `expect`, `changes: [...]`, `dry_run`, `if_revision`, bracket-quoted selector segments and `editor_state {list}` are added; the undo journal survives a relaunch (I1).
  - HC-12: `Pick.chrome` is written with `skip_serializing_if`, because `Pick` and `Report` are `deny_unknown_fields` and the feedback directory is shared by every build (I2).

## Alternatives and what would decide them

- **I1, the `editor_*` tools.**
  The alternative is no patch tool: the agent edits chrome files with its own edit tool, `editor_patch {dry_run: true}` stands as a check, `editor_state` verdicts report what drew, and git is the undo.
  The evidence that would decide it is an A/B of 20 chrome edits the two ways after HC-09, compared on turns and failed edits with the report clock of I2; if the native route is as good, HC-11 shrinks to the check and the state.
- **I2, the report loop.**
  The alternative is to keep the typed `/fix capture` and add only the clock.
  A one-hour spike of the extension polling a stub `editor/report_inbox` would settle delivery latency and whether an `aside` interrupts a build in progress.
- **I3, development mode and the chrome file table.**
  The alternative is a development override on the existing per-reader `include_str!` copies, with the generic table built only when HC-11 needs `paths_under`.
  Time HC-04 alone in the fleet, and measure 20 writes at the default 1 s sweep and at 100 ms; settle the `cfg!` linker claim with `strings` on one release binary.
- **I4, views.**
  The alternative is #488's Option 3 for field-table panels (a typed `Reflect` struct drawn by `bevy_gooey::inspector`, shipped twice already) and no text form for the 8 of 16 panels that are tools or live runtime, or waiting for a Bevy `.bsn` loader (Bevy 0.19 and 0.20 have none).
  The two-leg pilot decides it: the RELOAD list and Settings `setting_row`, counted in host widgets; more than one, or any panel-sized one, moves the series to the alternative before the migration fans out.
- **I5, words and timings.**
  The alternative is to leave words in Rust and let `editor_inspect` find them by text.
  Convert the 108 `.note(` sites of `editor.rs` in a spike and classify them (plain, parameterised, plural, assembled from fragments); a large fragment class means the word model needs a join, and a small gain over a 55 s build means words migrate only where an area's lane asks.
- **I6, the ratchet.**
  The alternative is a per-lane human review and pixel check with no census.
  Run the census over a copy of the tree for the real seeds, convert `badges.rs` (21 units) and time minutes per unit; at 1,280 units the product against the series' budget decides whether the table is the gate or only a report.
- **I7, defaults, assets and keys.**
  The alternative is to leave them in Rust.
  No row depends on HC-16 or HC-17, so the evidence that would decide it is whether HC-18's key census is needed by the settings and keymap lanes (HC-27, HC-29): if not, cut all three.

## Method and limits

**Scope.**
Tier `--deep`, all six lenses, the subject taken from the owner's plan of 2026-12-04; no seed.
The owner was asleep and told the director to use best judgement, so the command's checkpoints were not held as forms: the research questions, the tier and the seven ideas are the plan's; the sources were chosen by the readers' briefs; the findings and the idea set were accepted without owner corrections; and every decision the director made in the owner's place is recorded as an `assumed-decision:` line in the backlog that follows.
The plan's "Recommended (owner, 2026-12-04)" mark stands for all seven ideas because the plan named them.

**Corpus discovery queries (home-still `discover`, source `providers`, 10 results each, 32):**

- `live programming hot reload user interface`
- `levels of liveness live programming environments`
- `Morphic direct manipulation liveness user interface construction`
- `Lively Kernel self-supporting web page live objects`
- `Webstrates shareable dynamic media malleable software`
- `stateful hot reload state preservation code update running program`
- `dynamic software updating running program state transfer`
- `declarative user interface description language model-based user interface`
- `React virtual DOM reconciliation keyed list diffing algorithm`
- `functional reactive programming graphical user interfaces data binding`
- `mapping user interface element to source code inspector web page`
- `malleable software end-user modification of running applications`
- `data-driven game engine architecture content pipeline hot reloading assets`
- `game engine asset cooking packaging release build editor build`
- `LLM web agent accessibility tree observation DOM element`
- `Mind2Web generalist agent for the web`
- `multimodal agent computer use screenshot versus accessibility tree benchmark`
- `reducing observation size web agent DOM pruning context length`
- `agent computer interface design improves software engineering agents`
- `tool output design for LLM agents truncation pagination`
- `internationalization string externalization resource files empirical study`
- `localization message format message catalog unused keys detection`
- `enforcing strict model-view separation in template engines`
- `SWE-agent agent-computer interfaces enable automated software engineering`
- `WebArena realistic web environment for building autonomous agents`
- `survey on reactive programming dataflow signals`
- `resource management asset pipeline data compiler game engine architecture`
- `design tokens style sheets theming user interface systems cascading`
- `cascading style sheets specificity maintainability empirical study`
- `GUI inspection tool source code localization of UI element in mobile apps`
- `accessibility tree structured representation of user interface for language model agents`
- `agent skills tools interface debugging browser DevTools protocol LLM`

**Citation-graph hops (home-still `graph`, two hops at most):** from Tanimoto 2013, Webstrates 2015 and FLOW 2026.
**Acquisitions (home-still `acquire`, 31 DOIs tried):** 17 were stored and converted, 5 were already in the corpus, 9 had no open copy (listed under `### Could not obtain`); the tier's cap of 30 new acquisitions was not reached.
**Reading:** 29 papers were read closely, within the tier's 25 to 40 for sources read closely; the 106 web and code pages were each read for one or a few facts through the reader and captured whole into the `web` store, so they were read in part by design and each note says which lines.
Twelve reader runs (one cancelled and redone; all `anthropic/claude-sonnet-5-5`) each took one batch, ran `recall` scoped to a single document to find passages, and wrote a note per source with every quotation checked by `cite`; a scout on Claude Haiku 5.5 searched the family's clones for the contradiction list; six lens agents (Sonnet 5.5), a critic (Sonnet 5.5, 25 minutes, about 50 tool calls) and two prior-art searchers (13 pages each, captured and cited) ran after the synthesis.
Nothing was built or run to time anything: every latency in this document is arithmetic on constants and is marked [INFERENCE]; the pixel baseline is the one measurement of this run.
**Tool failures** (each retried once or worked around, as the command requires):

- DeepSeek answered HTTP 429 (no credits) for the bundled `task`, `scout`, `reviewer` and `sonic` roles; two project agents on Sonnet 5.5 and Haiku 5.5 replaced them.
- The first strings reader hung for about 15 minutes on slow fetches and was cancelled; a second reader redid it under a 90-second limit per page.
- The home-still gateway answered 502 when more than about five callers ran at once; calls were serialised and retried after a growing wait.
- `cite` marks a quotation `exact: false` when it spans a line break or holds a non-breaking space; such quotations were cut to a single line.
- Converted tables were sometimes garbled (see `### Could not obtain`); one model call that rewrote table cells was refused by the provider and was redone.
- The survey of GUI agents (`10.48550_arxiv.2411.18279`) had not converted when the other readers ran and was read last.
- A first save of the synthesis (`0f9b9546-how-should-the-dark-factory-editor-s-own-interface-its-look`) cut its text short because a heading search matched a mention in the prose; it holds the first two research questions of the findings and a mis-cut part of the ideas, with 18 citations, and is superseded by the id in the header.
  The `forget` tool takes memory record ids, not documents of the `syntheses` store, so the stray copy could not be withdrawn.

**Stop reason.**
Neither cap ended the run: acquisitions stopped at 17 new of 30, and the last readers' notes repeated earlier findings on every question the plan set.
The ideas stage stopped at the plan's seven ideas, ranked.

**Not read.**
Everything under `### Could not obtain`; the Hazel and React proofs; the full text of the web pages (read in part); and any source that times a report to a verified fix or undoes by a guard on the value written, which were searched for and not found (absence is not proved).

## Decision (2026-12-04)

Adopted: all seven ideas, as 37 issues in two repositories, tracked by [HC-00, #770](https://github.com/dark-incorporated/bevy_dark_factory/issues/770).
The owner's plan fixed the rows and their order before this research ran, and the owner was asleep for the filing and the series, so the refinements this research found are recorded as `assumed-decision` on the rows and on the tracking issue.

| Idea | Issues |
|---|---|
| [I1. The `editor_*` tools: a bounded tree, an inspector that lists every source, a checked patch with undo](#i1-the-editor_-tools-a-bounded-tree-an-inspector-that-lists-every-source-a-checked-patch-with-undo) | [#773](https://github.com/dark-incorporated/bevy_dark_factory/issues/773), [#777](https://github.com/dark-incorporated/bevy_dark_factory/issues/777), [#778](https://github.com/dark-incorporated/bevy_dark_factory/issues/778) |
| [I2. The report loop: a pick records what drew it, the report reaches the open agent, and the loop is clocked](#i2-the-report-loop-a-pick-records-what-drew-it-the-report-reaches-the-open-agent-and-the-loop-is-clocked) | [#779](https://github.com/dark-incorporated/bevy_dark_factory/issues/779), [#780](https://github.com/dark-incorporated/bevy_dark_factory/issues/780), [#781](https://github.com/dark-incorporated/bevy_dark_factory/issues/781), [#782](https://github.com/dark-incorporated/bevy_dark_factory/issues/782) |
| [I3. Development mode and the chrome file table: one reader, two byte sources, one `cfg`](#i3-development-mode-and-the-chrome-file-table-one-reader-two-byte-sources-one-cfg) | [#771](https://github.com/dark-incorporated/bevy_dark_factory/issues/771), [#772](https://github.com/dark-incorporated/bevy_dark_factory/issues/772), [#773](https://github.com/dark-incorporated/bevy_dark_factory/issues/773) |
| [I4. Views with bindings and verbs: a panel is a YAML tree, the wiring is data, the verbs are Rust](#i4-views-with-bindings-and-verbs-a-panel-is-a-yaml-tree-the-wiring-is-data-the-verbs-are-rust) | [bevy_gooey#134](https://github.com/dark-incorporated/bevy_gooey/issues/134), [bevy_gooey#135](https://github.com/dark-incorporated/bevy_gooey/issues/135), [bevy_gooey#136](https://github.com/dark-incorporated/bevy_gooey/issues/136), [#776](https://github.com/dark-incorporated/bevy_dark_factory/issues/776) |
| [I5. Words and timings as data: every drawn string is a key, every perceptible delay is a number](#i5-words-and-timings-as-data-every-drawn-string-is-a-key-every-perceptible-delay-is-a-number) | [#774](https://github.com/dark-incorporated/bevy_dark_factory/issues/774), [#775](https://github.com/dark-incorporated/bevy_dark_factory/issues/775) |
| [I6. The pixel-identical migration, held by a ratchet](#i6-the-pixel-identical-migration-held-by-a-ratchet) | [#786](https://github.com/dark-incorporated/bevy_dark_factory/issues/786) to [#804](https://github.com/dark-incorporated/bevy_dark_factory/issues/804) (the migration rows, one per area of the editor) |
| [I7. Defaults, assets and keys as data](#i7-defaults-assets-and-keys-as-data) | [#783](https://github.com/dark-incorporated/bevy_dark_factory/issues/783), [#784](https://github.com/dark-incorporated/bevy_dark_factory/issues/784), [#785](https://github.com/dark-incorporated/bevy_dark_factory/issues/785) |

Not adopted: none of the seven ideas.
Held back inside them, and not filed: the ideas under "Dropped ideas" above.

The contract the lanes build against is `docs/design/hot-chrome.md` on `fleet/hcinteg` of `dark-incorporated/bevy_dark_factory`; its changes marked **[R]** are this research's amendments.
Guidance that this decision makes stale when the rows ship, such as `docs/fix-loop.md` and the editor-dev workbench commands, is listed under "Guidance this contradicts" and changes with the row that changes the behaviour.

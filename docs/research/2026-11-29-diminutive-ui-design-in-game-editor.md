# Diminutive chrome in the Dark Factory: how small and how hidden the editor's interface can be

Written 2026-11-29 at .github commit c36ec3979cdc158fbfc5e8011824a6ba38c7ee70. **Status: findings and proposals, not a decision.** Adopted through /dark-inc-feature-backlog.
Tier: --exhaustive.
Seed: none.
home-still synthesis: store `syntheses`, `dfc0a317-how-small-and-how-hidden-can-the-dark-factory-s-chrome-be-wh`; it supersedes `3433b58d-how-small-and-how-hidden-can-the-dark-factory-s-chrome-be-wh`, `51b69cca-how-small-and-how-hidden-can-the-dark-factory-s-chrome-be-wh`, `94fc537d-how-small-and-how-hidden-can-the-dark-factory-s-chrome-be-wh`, `288cf4ec-how-small-and-how-hidden-can-the-dark-factory-s-chrome-be-wh`, `0b39ceef-how-small-and-how-hidden-can-the-dark-factory-s-chrome-be-wh`, `cf769641-how-small-and-how-hidden-can-the-dark-factory-s-chrome-be-wh`, `78c936f2-how-small-and-how-hidden-can-the-dark-factory-s-chrome-be-wh` and `c43b0380-how-small-and-how-hidden-can-the-dark-factory-s-chrome-be-wh`, all saved before later review corrections.
Guide: [2026-11-29-diminutive-ui-design-in-game-editor.guide.md](2026-11-29-diminutive-ui-design-in-game-editor.guide.md).

## The question

How small, and how hidden, can the Dark Factory's chrome be while a person stays fast, still finds what exists, and keeps track of what the Night Shift is doing?

- RQ1 Screen budget: how much of the screen should chrome take; trading chrome for the world view (density, collapsing, auto-hide, distraction-free modes); what hiding costs (discovery, mode errors, expert growth).
- RQ2 Small and legible: how small can controls, labels, badges and in-viewport handles be and stay fast, legible, accessible (Fitts' law, target and text sizes, icons vs labels, HiDPI, UI scale).
- RQ3 On demand: marking/pie menus, command palettes, hotboxes, contextual toolbars, transient overlays, hover readouts — measured speed, errors, learning.
- RQ4 The Night Shift at a glance: keeping a person aware of what the agent is doing and asking without interrupting (peripheral/ambient displays, notification timing, interruption cost).
- RQ5 Adapting: should chrome shrink or grow with expertise, task or window size (adaptive vs adaptable, multi-layer interfaces, responsive layout); measured costs of adaptive UI.

This run extends [point-and-note](2026-11-28-point-and-note-agentic-editor-ui.md), whose receding-chrome question found no source that measured an authoring tool with its chrome removed.
It also builds on [game editor best practices](2026-11-02-game-editor-best-practices.md), whose rules the editor's `docs/ui/vision.md` cites.

## Sources

| Source | Kind | Where from | Confidence | Relevance |
|---|---|---|---|---|
| ORC Layout: Adaptive GUI Layout with OR-Constraints (Jiang, Du, Lutteroth and Stuerzlinger 2019) | paper | `10.1145_3290605.3300643` | read | RQ5, RQ1: one layout specification that reflows, drops optional widgets by priority and swaps widget forms as the window shrinks. |
| Promoting Universal Usability with Multi-Layer Interface Design (Shneiderman 2003) | paper | `10.1145_957205.957206` | read | RQ5, RQ1: the argument for user-controlled feature layers, and against system-initiated change of chrome. |
| TaskLENS: Generating Task-Conditioned Scaffolded Interfaces for… (Liu and Sra 2026) | paper | `10.1145_3800645.3813081` | read | RQ5, RQ1: a task-conditioned subset of a professional tool with user-chosen levels of complexity; measured on beginners and experts. |
| Level Building Sidekick: An AI-Assisted Level Editor Package for Unity (Aliaga, Vidal, Sepulveda, Romero, Gonzalez and Barriga 2023) | paper | `10.1609_aiide.v19i1.27535` | read | RQ4, RQ5: a mixed-initiative level editor inside a commercial engine, with think-aloud findings on layers, feedback and expert mode. |
| Computational Adaptation of Extended Reality Interfaces Through… (Todi, Lafreniere and Jonker 2022) | paper | `10.48550_arXiv.2204.09162` | read | RQ5: when an adaptive interface should and should not guess, by the cost of a wrong guess. |
| Designing the User Experience of Game Development Tools (Lightbown 2015) | book | `lightbown_designing_ux_of_game_dev_tools_2015` | read | RQ5, RQ3, RQ4: the design rules for game tools: progressive disclosure, excise, contextual menus, feedback, and the learning curve. |
| Ether-Toolbars: Evaluating Off-Screen Toolbars for Mobile Interaction (Rateau, Rekik, Lank, Grisoni 2018) | paper | `10.1145_3172944.3172978` | read | RQ1, RQ2, RQ5: a toolbar with no pixels at all (invisible, remembered) versus on-screen; accuracy cost; novice reveal path. |
| Delineato: Designing Distraction-Free GUIs (Campos, Aguilar, Campos) | paper | `10.5281_zenodo.1108435` | read | RQ1, RQ3: a commercial diagramming app with no palettes by default, tools on right-click or one key, and palettes… |
| Malleable Overview-Detail Interfaces (Min, Chen, Cao, Xia 2025) | paper | `10.1145_3706598.3714164` | read | RQ1, RQ5: user-controlled show/hide of information and layout; how people vary between minimalists and hoarders. |
| Head-up displays in action video games: the effects of physical… (Caroux, Delmas, Cahuzac, Ader, Gazagne, Ravassa 2023) | paper | `10.1080_0144929x.2022.2081609` | read | RQ1, RQ2: four within-subject experiments on commercial games; size, colour and amount of HUD; what removing HUD elements costs. |
| Removing the HUD: The Impact of Non-Diegetic Game Elements and… (Iacovides, Cox, Kennedy, Cairns, Jennett 2015) | paper | `10.1145_2793107.2793120` | read | RQ1, RQ5: removing the whole HUD from Battlefield 3: playability, immersion, and the novice/expert split. |
| Do Players Prefer Integrated User Interfaces? A Qualitative Study… (Llanos & Jørgensen 2011) | paper | `10.26503_dl.v2011i1.514` | read | RQ1: what players say about having the interface removed, and when overlay UI is welcome or annoying. |
| A crowding model of visual clutter (van den Berg, Cornelissen, Roerdink 2009) | paper | `10.1167_9.4.24` | read | RQ1, RQ2: a perceptual account of why dense chrome hurts, and what spacing and similarity do. |
| Blender `UserDef` pie menu and UI scale defaults (Blender Foundation) | code | https://github.com/blender/blender/blob/218c84a825788f461d4dd6c7183653f1dad868e3/source/blender/makesdna/DNA_userdef_types.h#L1289-L1306 | read | RQ3, RQ2, RQ5: the shipped defaults of a pie menu: radius, dead zone, tap and animation timeouts. |
| Blender pie menu handler, `pie_handler` (Blender Foundation) | code | https://github.com/blender/blender/blob/218c84a825788f461d4dd6c7183653f1dad868e3/source/blender/editors/interface/interface_handlers.cc#L12535-L12700 | read | RQ3, RQ5: how a pie handles tap versus hold, click versus drag, and reduced motion. |
| Godot distraction-free mode, `EditorNode` (Godot Engine contributors) | code | https://github.com/godotengine/godot/blob/7c97c297793ce4711679491d34693a5719a79ebe/editor/editor_node.cpp#L7046-L7085 | read | RQ1: exactly what a shipped distraction-free mode hides (the docks), and its optional separate state for the Script tab. |
| Design Paradigms, Bevy editor design book (Bevy editor working group) | docs (repo) | https://github.com/bevyengine/bevy_editor_prototypes/blob/55723a3e74fc43af0ffbf8b62ca5dcf4b81385fe/design-book/src/design-paradigms.md#L1-L48 | read | RQ1, RQ3, RQ5: a sibling Bevy editor's stated paradigms: non-overlapping panes, redundancy, non-modal, workspaces. |
| Bevy editor prototypes: toolbar, pane, menu, footer, palette crates (Bevy contributors) | code | https://github.com/bevyengine/bevy_editor_prototypes/blob/55723a3e74fc43af0ffbf8b62ca5dcf4b81385fe/bevy_widgets/bevy_toolbar/src/lib.rs#L104-L156 | read | RQ1, RQ2: concrete chrome heights and control sizes in a Bevy-UI editor prototype. |
| Fyrox editor scene viewer (Fyrox contributors) | code | https://github.com/FyroxEngine/Fyrox/blob/9ac2608962a78d4088e70e6cacf0bb592283c4d5/editor/src/scene_viewer/mod.rs#L298-L510 | read | RQ1, RQ2: a Rust editor's viewport toolbar sizes and its in-viewport gizmo overlay. |
| egui `Spacing`, `Interaction` and scroll defaults (Emil Ernerfeldt and contributors) | code | https://github.com/emilk/egui/blob/de7af55b36227f87e307b4cae521d4056fbcaef6/crates/egui/src/style.rs#L1702-L1725 | read | RQ2, RQ5: the default sizes of an immediate-mode GUI that Bevy editors commonly embed, with explicit minimum-target doc. |
| Principles of Mixed-Initiative User Interfaces (Horvitz 1999) | paper | `10.1145_302979.303030` | read | RQ4, RQ3: when an agent should act, ask or stay quiet; attention-aware timing; a quiet indicator with a hover summary. |
| Balancing Awareness and Interruption: Investigation of… (Horvitz, Apacible and Subramani 2005) | paper | `10.1007_11527886_59` | read | RQ4: how long a non-urgent notification can wait for the person to reach a break; numbers for bounded deferral. |
| Need Help? Designing Proactive AI Assistants for Programming (Chen, Zhu, Zhao, Mozannar, Sontag and Talwalkar 2025) | paper | `10.1145_3706598.3714002` | read | RQ4: measured effect of how often and when an agent volunteers suggestions; collapsed one-line summaries. |
| Assistance or Disruption? Exploring and Evaluating the Design and… (Pu, Lazaro, Arawjo, Xia, Xiao, Grossman and Chen 2025) | paper | `10.1145_3706598.3713357` | read | RQ4, RQ1: which moments to interrupt at, what agent presence cues cost and buy, and salience matched to significance. |
| Agent Transparency, Situation Awareness, Mental Workload, and… (van de Merwe, Mallam and Nazir 2024) | paper (review) | `10.1177_00187208221077804` | read | RQ4: how much to show of what an agent is doing and why; where the transparency information should live. |
| Do It For Me vs. Do It With Me: Investigating User Perceptions of… (Khurana, Su, Wang and Chilana 2025) | paper | `10.1145_3706598.3713431` | read | RQ4, RQ5: full against step-guided automation of a requested task in a feature-rich tool; cost of undoing wrong automation. |
| Direct manipulation vs. interface agents (Shneiderman and Maes 1997) | talk (transcript) | `10.1145_267505.267514` | read | RQ4: the foundational argument on understanding, control and showing an agent's work. |
| Promoting Hotkey Use through Rehearsal with ExposeHK (Malacria, Bailly, Harrison, Cockburn, Gutwin 2013) | paper | `10.1145_2470654.2470735` | read | RQ3, RQ5: holding a modifier overlays each control's own hotkey; speeds hotkey adoption without cluttering the chrome. |
| Using Strokes as Command Shortcuts: Cognitive Benefits and Toolkit… (Appert and Zhai 2009) | paper | `10.1145_1518701.1519052` | read | RQ3, RQ5: stroke shortcuts vs keyboard shortcuts for learning and recall; the cost is that strokes are not self-revealing. |
| Augmenting Scientific Papers with Just-in-Time, Position-Sensitive… (Fok, Kim, Head, Hearst et al. 2021) | paper | `10.1145_3411764.3445648` | read | RQ3, RQ4: compact on-demand tooltips placed where the eye already is, with a visible cue that something is clickable. |
| Fortunettes: Feedforward about the Future State of GUI Widgets (Coppers, Luyten, Vanacken, Navarre, Palanque, Gris 2019) | paper | `10.1145_3331162` | read | RQ3, RQ4, RQ5: on-demand preview of what a control will change, shown only for affected widgets and only on intent. |
| Supporting Novice to Expert Transitions in User Interfaces (Cockburn, Gutwin, Scarr, Malacria 2014) | paper (review) | `10.1145_2659796` | read | RQ5, RQ3: why novices stall, how to reveal, guide and rehearse expert methods, and what adaptive layers cost. |
| Visual Menu Techniques (Bailly, Lecolinet, Nigay 2017) | paper (review) | `10.1145_3002171` | read | RQ3, RQ5: taxonomy and trade-offs of on-demand menus, marking and pie menus, and how menus hand over to shortcuts. |
| Expanding Targets in Virtual Reality Environments: A Fitts' Law Study (Shi, Wei, Li, Yu and Liang 2023) | paper | `10.48550_arXiv.2308.12515` | read | RQ2, RQ3: a target that grows near the cursor is hit faster, so a small resting size is cheap. |
| DynaSpot: Speed-Dependent Area Cursor (Chapuis, Labrune and Pietriga 2009) | paper | `10.1145_1518701.1518911` | read | RQ2, RQ3: a cursor-side technique that makes tiny targets cheap without drawing anything bigger or adding a mode. |
| Understanding performance in touch selections: Tap, drag and… (Cockburn, Ahlström and Gutwin 2012) | paper | `10.1016_j.ijhcs.2011.11.002` | read | RQ2, RQ3: finger taps on 5 mm targets err 13-14% of the time; pie-menu time grows with item count. |
| Text readability in augmented reality: a multivocal literature review (Cauz, Clarinval and Dumas 2024) | paper (review) | `10.1007_s10055-024-00949-6` | read | RQ2: how big text must be in angular units, contrast, and what to put behind labels drawn over a scene. |
| Design standards for icons: The independent role of aesthetics,… (Collaud et al. 2022) | paper | `10.1016_j.displa.2022.102290` | read | RQ2: what makes an icon understood (concreteness), and the grid and stroke rules for a small icon set. |
| The Perils of Confounding Factors: How Fitts' Law Experiments can… (Gori, Rioul, Guiard and Beaudouin-Lafon 2018) | paper | `10.1145_3173574.3173770` | read | RQ2: how far to trust a Fitts' law fit when choosing minimum target sizes from published studies. |
| Effects of Local Latency on Game Pointing Devices and Game… (Long and Gutwin 2019) | paper | `10.1145_3290605.3300438` | read | RQ2, RQ3: a latency budget for hover readouts, in-viewport handles and transient overlays; target sizes here are large. |
| Understanding Success Criterion 2.5.8: Target Size (Minimum) (W3C WAI) | standard | `0bc2230aa56987d4f2ad05e2786068a2` | read | RQ2: the 24 CSS px floor, its spacing and essential exceptions, and the user-controlled enlargement route. |
| Understanding Success Criterion 2.5.5: Target Size (Enhanced) (W3C WAI) | standard | `4b832cd9e38b5b601315bf24fe5cccbc` | read | RQ2: the Level AAA 44 x 44 CSS px target and when bigger matters. |
| Understanding Success Criterion 1.4.4: Resize Text (W3C WAI) | standard | `e672ede0a46c24a55e8be2aea30388fb` | read | RQ2, RQ5: text must scale to 200 percent without loss; the author must not block scaling. |
| Understanding Success Criterion 1.4.10: Reflow (W3C WAI) | standard | `ee418d8caaaec05f754fb96473a0e992` | read | RQ1, RQ5: content must reflow at 320 CSS px; named exceptions where two-dimensional layout is essential (maps, games, toolbars). |
| Grids & spacing, Material Design 3 (Google) | web docs | `6fe0864d402708b154a2c9657c788b29` | read | RQ2, RQ5: density scale, 4dp steps, 48 dp default target, opt-in dense, no automatic density change. |
| Accessibility designing, Material Design 3 (Google) | web docs | `93068ee45e4d13413160ebe02efb18f9` | read | RQ2: visual size and touch size are separate (24 dp icon in a 48 dp target); 44 dp for pointers. |
| Accessibility, Human Interface Guidelines (Apple) | web docs | `b5ffb926a63838f785c30e2bb54d8c9b` | read | RQ2: control sizes per platform (macOS 28 pt default, 20 pt minimum) and spacing around bezelled and bare elements. |
| Typography, Human Interface Guidelines (Apple) | web docs | `fd378311ca9d79236d2ddad30a8d72ad` | read | RQ2: default and minimum text sizes (macOS 13 / 10 pt); thin weights need larger sizes. |
| Layout, Human Interface Guidelines (Apple) | web docs | `84fad26444fcd3c8f4abae365665d2ce` | read | RQ1, RQ3: progressive disclosure as the remedy for too many choices; disclosure triangles, menus and nested views. |
| Pointing devices, Human Interface Guidelines (Apple) | web docs | `ee8a0183824c0a7a48438e31c6febc72` | read | RQ1, RQ2, RQ3: hit regions that are neither too small nor too large; pointer-revealed controls that hide again. |
| Designing for macOS, Human Interface Guidelines (Apple) | web docs | `2f159954d409bda3034723990738e750` | read | RQ1, RQ5: support hiding, resizing and full-screen for a distraction-free context; customisation of toolbars. |
| Toolbars, Human Interface Guidelines (Apple) | web docs | `86676f5db95715232055f602fbd00b2a` | read | RQ1, RQ3: hiding toolbars for focus, with a reliable way back; every toolbar item is also a menu command. |
| Compact sizing for controls, Windows apps (Microsoft) | web docs | `fd36fc562ed13b090dfbed934efa4287` | read | RQ2, RQ5: a two-level density (default, compact) for mouse/keyboard desktop apps, scoped per area. |
| Targeting, Windows apps (Microsoft) | web docs | `ccd1aac3d0964474d981946716d4bf35` | read | RQ2: 7.5 mm / 40 px touch target; larger if pressed often, more padding if a mis-press is costly. |
| Touch interactions, Windows apps (Microsoft) | web docs | `21550f3d5db16779643316f39cf472d6` | read | RQ2: a 40 x 40 epx touchable minimum and 44 x 44 epx with 4 epx gap for touch-optimised UI. |
| Layout, Fluent 2 (Microsoft) | web docs | `78ab9a762ff7f3eeb663842a9df0bc5c` | read | RQ1, RQ2, RQ5: spacing sets perceived importance; dense information disorients; adjust spacing within components by device scale. |
| Breakpoints, Material Design 3 (Google) | web docs | `dfb8967dd0001cd7dbae5321eb2cadf0` | read | RQ5: window-size classes; mobile-oriented; nothing here bears on a desktop editor. |
| User Interface: 2.8 and beyond (William Reynish 2018) | talk (transcript) | `d6779943cebb4786535ffa2cb42c5c16` | read | RQ1, RQ3, RQ5: Blender 2.8's subdued chrome, popovers, pie menus, contextual status bar, templates; stripped versions proposed, not shipped. |
| UX Details in Game Development Tools (Robin-Yann Storm 2018) | talk (transcript) | `eeba4fcbcc192cc20f027885b5c4037e` | read | RQ2, RQ3: a gizmo case study: hard-to-grab axes found by field study, resizable gizmos for 4K, mock before coding. |
| How we redesigned Figma (KC Oh, Ryhan Hassan and Joel Miller 2024) | talk (transcript) | `d19e794cc9d6f6199d0664788b3a1060` | read | RQ1, RQ3, RQ5: Figma UI3 gave canvas space back; contextual cursor-adjacent controls were prototyped and rejected as unpredictable. |
| How to Improve Blender's UI (Andrew Price 2024) | talk (transcript) | `d1318cd4497f89aab66ece47e4b798de` | read | RQ1, RQ3, RQ4: reports hidden state and accidental shortcuts costing users hours; show non-default state, only when wrong. |
| UI3 IS NOT AN IMPROVEMENT! can you not force us to switch PLEASE?!… (Jon Towers and 18 repliers 2025) | forum | `a3bb0abca7c64c31830fcf843d1fa33a` | reported | RQ1, RQ5: what users say when chrome is moved and made less discoverable: forced migration, bottom toolbar, hidden controls. |
| 20 Days until we are forced onto UI3 and no word about being able… (Matthew Atkinson and 3 repliers 2025) | forum | `f98a6703ba777232fac96be2fe2f207b` | reported | RQ1, RQ2: a floating toolbar over the work: distraction and lost room; many experts use shortcuts, not the toolbar. |
| Pie Menus: A 30-Year Retrospective, Hacker News thread (DonHopkins and commenters 2018) | forum | https://news.ycombinator.com/item?id=17098179 | reported | RQ3: the author's claim of about 15 percent faster and fewer errors than linear menus; user objections. |
| Blender 2.80 release, Hacker News thread (commenters 2019) | forum | https://news.ycombinator.com/item?id=20566139 | reported | RQ1, RQ5: users' reactions to a large chrome redesign: it lowered the barrier for some, was still unintuitive to others. |
| Menus with radial and linear portions, US5689667A and family (Kurtenbach, Alias) | patent | https://patents.google.com/patent/US5689667A/en | reported | RQ3: marking and pie menus combined with a linear list; the patents record the problem of long menus. |
| Floating command object and contextual toolbars, US7895531B2 and family (Microsoft) | patent | https://patents.google.com/patent/US7895531B2/en | reported | RQ3: prior art: a floating command bar near a selection, more translucent as the pointer moves away, with tiny controls. |
| Menus, Blender manual (Blender Foundation 2026) | web docs | `ce8ed453bcf2c907ab8822a9e6a6ccc7` | read | RQ3, RQ1: how Blender's pie menu is operated (hold, flick, release) and how a header's menus collapse to buy space. |
| Areas, Blender manual (Blender Foundation 2026) | web docs | `bb2aa3d9631a8afc3b2e5d096851986a` | read | RQ1: two named levels of hiding chrome (Maximize Area, Focus Mode), their chords and what each keeps. |
| Regions, Blender manual (Blender Foundation 2026) | web docs | `abe52834aeb957cad9a3fcf6cb7b5936` | read | RQ1, RQ5: per-region hide, the leftover arrow, region toggle keys and scale-in-place. |
| Interface preferences, Blender manual (Blender Foundation 2026) | web docs | `95b10d309ba391978ff2895bb5069c6d` | read | RQ2, RQ3, RQ5: UI scale, overlapping regions, navigation-gizmo opt-out, border width. |
| Layouts, Blender human interface guidelines (Blender Foundation 2026) | web docs | `73a1e8b9b6b95bed4df9253649040b5f` | read | RQ3, RQ2: the rules for pie menus (8 items, no sub-menus, fixed positions) and for ordering widgets by importance. |
| Icons, Blender human interface guidelines (Blender Foundation 2026) | web docs | `f404f071eadfa9b91247b576a39b336d` | read | RQ2: when an icon without a label is allowed, tooltips for icon-only controls, icons as anchors not decoration. |
| Paradigms, Blender human interface guidelines (Blender Foundation 2026) | web docs | `fd9e8a53a14f8aceca6c822872fb7d2f` | read | RQ1, RQ4: Blender's non-overlapping, non-blocking, non-modal rules; the source of P2. |
| Best Practices, Blender human interface guidelines (Blender Foundation 2026) | web docs | `05cb74b5b6f1b676b41d988f60519d35` | read | RQ4, RQ1: keep the UI calm, a rule against popping elements and strong hover highlights. |
| Overlays (Unity Technologies 2026) | web docs | `231434f711dd8581d20a06451e81eefd` | read | RQ1, RQ3, RQ5: Scene-view overlays are persistent, movable, hideable panels and toolbars that also show context for the selection. |
| Display or hide an overlay (Unity Technologies 2026) | web docs | `25d74723c71280e31950d70f58882944` | read | RQ1, RQ3: one-key transient menu to toggle each overlay, eye icons, hover-to-locate, a way to hide all. |
| Position an overlay (Unity Technologies 2026) | web docs | `bf8246f355a0b213c99de5f6be3dc166` | read | RQ1, RQ5: floating versus docked overlays, collapse-on-dock, z-order. |
| Change the layout of an overlay (Unity Technologies 2026) | web docs | `9d08232a14b106d6a87a716443f4e7aa` | read | RQ1, RQ2: three layouts (Panel, Horizontal, Vertical) and a collapsed state that shows only an icon and an arrow. |
| First look at Godot's interface (Godot Engine contributors 2026) | web docs | `75e262207253b64c5e83e58aa319f5ac` | read | RQ1: distraction-free mode button and default-folded bottom panels. |
| Customizing the interface (Godot Engine contributors 2026) | web docs | `f08e8e7884f14f58267c047ba57c38cd` | read | RQ5: user-saved named editor layouts per task, floating docks. |
| EditorSettings (Godot Engine contributors 2026) | web docs | `088f29091b41d45c26648955f4e335bf` | read | RQ1, RQ2: editor display scale (Auto/Custom) and a setting that gives the Script tab its own distraction-free state. |
| Radial menus (SideFX 2026) | web docs | `c2e68b764b9e12f334544e5c0c556c25` | read | RQ3: radial menus with hold/tap/drag styles, 8 slots, number-pad selection, scripted dynamic menus. |
| Hide or minimize the UI (Figma 2026) | web docs | `7dce6b7bbaa4f728aa0bc905ebe86470` | read | RQ1, RQ5: two named levels (Minimize UI, Hide UI), their chords, and the context-aware reappearance of the right panel. |
| Making the move to UI3: a guide to Figma's next chapter (Figma blog 2025) | web docs | `c263c05a6be711f309e1c0946a3b3d57` | read | RQ1, RQ2: UI3 moved the toolbar to the bottom to free canvas, made property labels optional, and added Minimize UI. |
| Boost workflows with the Contextual Task Bar (Adobe 2026) | web docs | `d59a1163c29ba4c0647ee070189c2ab4` | read | RQ3: an on-canvas contextual bar whose actions follow the selection. |
| Contextual Task Bar (Adobe 2026) | web docs | `217ee42693582158c811110a7003099c` | read | RQ3, RQ1, RQ5: the bar docks, floats or hides; a drag handle; Hide, Reset and Pin from a three-dot menu. |
| Hide or show all panels (Adobe 2026) | web docs | `e2054894fe203ebfe26a568eefb6dd4c` | read | RQ1: Tab hides every panel; Shift+Tab hides all but tools and options; hover near the edge brings panels back. |
| Change text size in panels and tooltips (Adobe 2026) | web docs | `e57f2076375b32988c97b8fabd86ae53` | read | RQ2: UI Font Size choices Tiny, Small, Medium, Large and a Scale UI To Font option. |
| Unreal Editor Interface (Epic Games 2026) | web docs | `0130feee64c6694dfb20e372c5e267f7` | read | RQ1, RQ3: Level Editor regions and what is temporary (Content Drawer) versus permanent. |
| Unreal Editor Preferences (Epic Games 2026) | web docs | `fc039d24e8c0c225f17e4fcb0ed78ceb` | read | RQ2, RQ3: Use Small Tool Bar Icons (smaller and without labels) and viewport hover highlight. |
| Viewport Controls in Unreal Engine (Epic Games 2026) | web docs | `46570cc200e103fd82b07d02e322b493` | read | RQ1: F11 immersive mode puts the viewport full-screen. |
| Viewport Toolbar (Epic Games 2026) | web docs | `be2c96c8da1693b66846c40a4121eb5f` | read | RQ1, RQ5: the 5.6+ viewport toolbar collapses items into an overflow menu on small viewports. |
| Impact of Screen Size on Performance, Awareness, and User… (Findlater and McGrenere 2008) | paper | `10.1145_1357054.1357249` | read | RQ5, RQ1, RQ3: adaptive split menus help more when space is tight; high accuracy costs awareness of the full menu. |
| Ephemeral Adaptation: The Use of Gradual Onset to Improve Menu… (Findlater, Moffatt, McGrenere and Dawson 2009) | paper | `10.1145_1518701.1518956` | read | RQ5, RQ4, RQ3: adapt in time, not in space, so layout never moves; abrupt onset draws attention without a banner. |
| Adaptable versus adaptive menus on the desktop: Performance and… (Park, Han, Park and Cho 2007) | paper | `10.1016_j.ergon.2007.04.006` | read | RQ5, RQ3: user-controlled reordering beat both system adaptations; the moving split menu failed when habits shifted. |
| Training Wheels in a User Interface (Carroll and Carrithers 1984) | paper | `10.1145_358198.358218` | read | RQ5, RQ1: a reduced interface that blocks reachable errors and keeps the real one's layout speeds learning. |
| Automatically generating personalized user interfaces with SUPPLE (Gajos, Weld and Wobbrock 2010) | paper | `10.1016_j.artint.2010.05.005` | read | RQ5, RQ1: layout generated from a device and ability model; user customisation stored as editable plans; graceful narrowing. |
| What Role Can Adaptive Support Play in an Adaptable System? (Bunt, Conati and McGrenere 2004) | paper | `10.1145_964442.964465` | read | RQ5, RQ1: when does a person's own reduction of the interface pay, and where might the system step in. |
| Cloud Menus, a Circular Adaptive Menu for Small Screens (Vanderdonckt, Bouzit, Calvary and Chêne 2018) | paper | `10.1145_3172944.3172975` | read | RQ5, RQ3, RQ1: an overlay of up to six predicted items on a phone; fast when right, slow when wrong. |
| A Review of Overview+Detail, Zooming, and Focus+Context Interfaces (Cockburn, Karlson, Bederson 2009) | paper (review) | `10.1145_1456650.1456652` | read | RQ1, RQ5: overview+detail costs screen space; offer a toggle; hidden zoom commands are undiscoverable. |
| Keeping Things in Context: A Comparative Evaluation of Focus Plus… (Baudisch, Good, Bellotti, Schraedley 2002) | paper | `10.1145_503376.503423` | read | RQ1, RQ4: context in the periphery beats switching to a second view; peripheral monitoring while working. |
| Measuring visual clutter (Rosenholtz, Li, Nakano 2007) | paper | `10.1167_7.2.17` | read | RQ1, RQ2: a computable clutter measure for a screenshot; colour variability counts; use it as a regression check on chrome. |
| An Experimental Evaluation of Transparent User Interface Tools and… (Harrison, Kurtenbach, Vicente 1995) | paper | `10.1145_215585.215669` | read | RQ1, RQ2: how transparent a palette over content can be before it fails; adaptation to familiarity. |
| An Evaluation of a Multiple Interface Design Solution for Bloated… (McGrenere, Baecker, Booth 2002) | paper | `10.1145_503376.503406` | read | RQ1, RQ5: a small personal interface with one-click toggle to the full one; adaptable versus adaptive; field evidence. |
| User Interface Facades: Towards Fully Adaptable User Interfaces (Stuerzlinger, Chapuis, Phillips, Roussel 2006) | paper | `10.1145_1166253.1166301` | read | RQ1, RQ5: users want screen space for the artefact; let people cut, copy and reshape chrome. |
| The influence of clutter on real-world scene search: Evidence from… (Henderson, Chanceaux, Smith 2009) | paper | `10.1167_9.1.32` | read | RQ1, RQ2: tests the Rosenholtz clutter measures on photographs and eye movements; how much clutter explains. |
| Examining users' preferences towards vertical graphical toolbars… (Michalski 2012) | paper | `10.1016_j.chb.2011.07.010` | read | RQ1, RQ2: toolbar layout, button size and placement; preferences versus measured speed; preferences shift after use. |
| User learning and performance with marking menus, CHI '94 abstract (Kurtenbach and Buxton 1994) | paper | `10.1145_259963.260376` | read | RQ3: the marking menu as an on-demand menu with a no-display fast path, and experts drifting from menu to mark. |
| Constant Information Density in Zoomable Interfaces (Woodruff, Landay and Stonebraker 1998) | paper | `10.1145_948496.948505` | read | RQ1, RQ2: keeping the amount of detail on screen roughly constant as the view zooms. |
| User-centered evaluation of adaptive and adaptable systems: a… (Van Velsen, Van der Geest, Klaassen and Steehouder 2008) | paper (review) | `10.1017_s0269888908001379` | read | RQ5: what has been measured when adaptive or adaptable systems are evaluated with users, and what is missing. |
| Designing and Evaluating Glanceable Peripheral Displays (Matthews 2006) | paper | `10.1145_1142405.1142457` | read | RQ4, RQ2: what a glanceable peripheral display shows; abstraction; glanceability separated from attention capture. |
| Tradeoffs in Displaying Peripheral Information (Maglio and Campbell 2000) | paper | `10.1145_332040.332438` | read | RQ4: motion versus update feedback in a peripheral display, and its measured cost to a main task. |
| Leveraging Characteristics of Task Structure to Predict the Cost… (Iqbal and Bailey 2006) | paper | `10.1145_1124772.1124882` | read | RQ4: when to interrupt; the cost of interruption at subtask boundaries, as resumption lag. |
| Effects of Intelligent Notification Management on Users and Their… (Iqbal and Bailey 2008) | paper | `10.1145_1357054.1357070` | read | RQ4: defer-to-breakpoint notifications, measured frustration, reaction time and deferral cost; relevance decides timing. |
| A Descriptive Framework of Workspace Awareness for Real-Time Groupware (Gutwin and Greenberg 2002) | paper | `10.1023_a:1021271517844` | read | RQ4: what to show about another worker (who, what, where, how), how to place it, and how it is gathered. |
| Support for Multitasking and Background Awareness Using… (MacIntyre, Mynatt, Voida, Hansen, Tullio and Corso 2001) | paper | `10.1145_502348.502355` | read | RQ4, RQ1: a persistent peripheral surface for background work; visual encodings; sparing use of salient cues. |
| Peripheral interaction: characteristics and considerations (Bakker, van den Hoven and Eggen 2015) | paper | `10.1007_s00779-014-0775-2` | read | RQ4, RQ5: when interactions should sit in the periphery, how they shift to the centre, learning, personal differences. |
| User Learning and Performance with Marking Menus (Kurtenbach and Buxton 1994) | paper | `10.1145_191666.191759` | read | RQ3, RQ1: field data on menu-versus-mark speed, novice-to-expert drift and lay-off decay; no standing screen cost. |
| Some Design Refinements and Principles on the Appearance and… (Tapia and Kurtenbach 1995) | paper | `10.1145_215585.215973` | read | RQ3, RQ1: how to draw a transient menu so it hides the work least; feedback for gestures. |
| Simple vs. Compound Mark Hierarchical Marking Menus (Zhao and Balakrishnan 2004) | paper | `10.1145_1029632.1029639` | read | RQ3, RQ1: measured speed and accuracy of on-demand hierarchical menus, and how small an input area they can use. |
| The Hotbox: Efficient Access to a Large Number of Menu-items (Kurtenbach, Fitzmaurice, Owen and Baudel 1999) | paper | `10.1145_302979.303047` | read | RQ1, RQ3: a held-key, cursor-centred transparent menu for Maya, about 1,200 commands; 5 of 12 experienced users removed all menubars. |
| Toolglass and Magic Lenses: The See-Through Interface (Bier, Stone, Pier, Buxton and DeRose 1993) | paper | `10.1145_166117.166126` | read | RQ1, RQ3: tools on a transparent layer that cover no fixed area; lenses that reveal, filter or preview in place. |
| Instrumental Interaction: An Interaction Model for Designing… (Beaudouin-Lafon 2000) | paper | `10.1145_332040.332473` | read | RQ1, RQ3: names the cost of always-visible tools (screen space, attention) against modes; scores menus, handles, contextual menus. |
| Command Strokes with and without Preview: Using Pen Gestures on… (Kristensson and Zhai 2007) | paper | `10.1145_1240624.1240797` | read | RQ3: command entry faster than pull-down menus; a preview shown only when the user slows down; effect on errors. |
| Hover Widgets: Using the Tracking State to Extend the Capabilities… (Grossman, Hinckley, Baudisch, Agrawala and Balakrishnan 2006) | paper | `10.1145_1124772.1124898` | read | RQ3: an invisible command layer shown only on a gesture; speed, divided attention, fade-in, learning, discoverability. |
| ToolClips: An Investigation of Contextual Video Assistance for… (Grossman and Fitzmaurice 2010) | paper | `10.1145_1753326.1753552` | read | RQ3: a tooltip that grows into text and video help on demand; learning, retention, dismissal, obtrusiveness. |
| Side Views: Persistent, On-Demand Previews for Open-Ended Tasks (Terry and Mynatt 2002) | paper | `10.1145_571985.571996` | read | RQ3: tooltip-triggered live preview of a command, pinnable; timings; no formal test. |
| Evaluating the Usability of Unity Game Engine from Developers'… (Mercan and Onay Durdu 2017) | paper | `10.1109_icaict.2017.8687303` | read | RQ1, RQ2, RQ3: the only game-editor usability data: a crowded interface for novices, discoverability, lack of guidance. |
| Effects of Motor Scale, Visual Scale, and Quantization on Small… (Chapuis and Dragicevic 2011) | paper | `10.1145_1993060.1993063` | read | RQ2: the cost curve of shrinking; motor vs visual scale (HiDPI); zoom as the fix for tiny targets. |
| The Bubble Cursor: Enhancing Target Acquisition by Dynamic… (Grossman and Balakrishnan 2005) | paper | `10.1145_1054972.1055012` | read | RQ2, RQ3: making visually small targets motor-large; Voronoi activation; cost in dense layouts and in empty space. |
| Semantic Pointing: Improving Target Acquisition with… (Blanch, Guiard and Beaudouin-Lafon 2004) | paper | `10.1145_985692.985758` | read | RQ1, RQ2: a small drawn footprint with a large motor footprint; the 15 px to 3 px scroll-bar; menu labels. |
| 'Beating' Fitts' law: virtual enhancements for pointing facilitation (Balakrishnan 2004) | paper (review) | `10.1016_j.ijhcs.2004.09.002` | read | RQ2, RQ3: which tricks make small targets cheap, and which fail with many neighbours (dense chrome, menus). |
| Extending Fitts' Law to Two-Dimensional Tasks (MacKenzie and Buxton 1992) | paper | `10.1145_142750.142794` | read | RQ2: for a wide, short target (a toolbar button, a status chip, a thin handle) the smaller side sets difficulty. |
| Updating Fitts' Law to Account for Small Targets (Song, Clawson and Radu 2012) | paper | `10.1080_10447318.2011.618096` | read | RQ2: a critical point in visual angle where cost breaks, and why a pixel threshold depends on screen size. |
| bevy_dark_factory at origin/main `2ae918ea` (Dark Incorporated) | code | https://github.com/dark-incorporated/bevy_dark_factory/tree/2ae918ea | read | RQ1, RQ2, RQ4: the editor's own chrome rules, Zen mode, the Art share control and the status band. |

Acquired, not yet read: none.
All 60 acquisitions were converted and read; one of them, the CHI '94 abstract `10.1145_259963.260376`, holds only a one-page abstract, so its full paper `10.1145_191666.191759` carries the numbers.

Could not obtain:

- `10.1145/3411764.3445387` (Habib et al. 2021): `acquire` got HTTP 403 and the SciDB catalogue had no PDF.
- `10.1177/00187208211037457` (Calhoun 2021): `acquire` got HTTP 403 from SAGE and SciDB had no copy.
- `10.1145/3544548.3580891`, `10.17077/drivingassessment.1605`, `10.11575/prism/31441`, `10.1016/j.jss.2025.112598`: no open PDF and no SciDB copy.
- Web pages: Blender's manual on docs.blender.org returned 403 (its source on projects.blender.org was read instead); Unreal's toolbar page rendered empty; Figma's UI3 article, Godot's distraction-free page and SideFX's panes page returned 404; the Williamson and Denning talk, the GDC Vault talk pages (listings only) and Lightbown's 2016 talk were not captured; no Adobe Contextual Task Bar patent, no Hotbox patent and no Hacker News thread on Figma UI3 were found.

## What the sources say

Labels: **measured** (a number from a study, benchmark or the running editor), **reasoned** (argued, designed or demonstrated without a measurement), **reported** (what a vendor, talk, forum or patent says, unchecked).

### RQ1 Screen budget

- A separate view costs time even when the pixels are the same, and the authors saw the cost in the glances between views (measured, two lab studies; the cause is the authors' reading, so reasoned).
  "In the map task, task completion took 39% longer when subjects used the z+p interface and 27% longer when they used the o+d interface." (Baudisch et al. 2002, `10.1145_503376.503423`)
  "the switching effort between the two views seemed to be the major factor influencing the f+c interface performance advantage over o+d." (Baudisch et al. 2002, `10.1145_503376.503423`)
- A standing second view costs room, and the standard remedy is a toggle the person controls (reasoned, review of lab studies).
  "The real estate issue can often be addressed by offering users control over whether to display the overview." (Cockburn et al. 2009, `10.1145_1456650.1456652`)
- Chrome competes with the artefact, and people want the artefact (reasoned, system papers).
  "In most applications, a control panel competes for screen space with the work area of the application." (Bier et al. 1993, `10.1145_166117.166126`)
  "This quickly becomes a problem, as users often want to maximize the space available for the artifacts they are working on" (Stuerzlinger et al. 2006, `10.1145_1166253.1166301`)
- With every command a held key away, five of twelve experts removed all menu bars to gain screen space (measured, survey of 12 in-house users of a 3D package).
  "A more formal survey of 12 of our most experienced in-house users revealed that 5 of them are intensive users, removing all menu bars from their display to gain screen real estate" (Kurtenbach et al. 1999, `10.1145_302979.303047`)
- An overlay's size made no measured difference to play; removing the readouts the main task needs impaired it (measured, four experiments with commercial games).
  "The results did not show an effect of HUD size on players’ performance, regardless of their expertise" (Caroux et al. 2023, `10.1080_0144929x.2022.2081609`)
  "Performance and experience were impaired when these elements were removed." (Caroux et al. 2023, `10.1080_0144929x.2022.2081609`)
- Removing the HUD from a shooter raised experts' immersion and left novices' about the same (measured, n=24, between-subjects; the interaction only approached significance, p=.051); in interviews about another game, removal alone did not raise involvement (reasoned, qualitative study).
  "However, with respect to higher levels of involvement, the removal of the HUD was seen to increase immersion for expert players." (Iacovides et al. 2015, `10.1145_2793107.2793120`)
  "The HUD may initially provide important information to players, but can later act as a barrier to deeper levels of involvement when the player has gained sufficient expertise to continue without it." (Iacovides et al. 2015, `10.1145_2793107.2793120`)
  "The data shows that removing the superimposed interface of Assassin’s Creed does not in and of itself positively affect the respondents’ sense of involvement." (Llanos and Jørgensen 2011, `10.26503_dl.v2011i1.514`)
- Most people live in a small personal layer one click from the full one (measured, six-week field study, n=20).
  "During the four weeks that MSWord Personal was used, 14 out of 19 participants spent 50% or more of their word processing time in their Personal Interface" (McGrenere et al. 2002, `10.1145_503376.503406`)
  "The toggling mechanism had a mean rating of 4.5 out of 5 for its ease of use, indicating that a toggle is an effective way to switch between more than one interface." (McGrenere et al. 2002, `10.1145_503376.503406`)
- Clutter is a real cost but a small one (measured, lab search task in photographs, n=16), and crowding research holds that vision is limited by spacing more than by size (reasoned, a model paper's literature summary).
  "The influence of clutter in the present experiment, though statistically significant, generally accounted for a relatively small amount of the variance in each of the measures of search." (Henderson et al. 2009, `10.1167_9.1.32`)
  "has led to the view that vision is usually limited by object spacing rather than size." (van den Berg et al. 2009, `10.1167_9.4.24`)
- Clutter can be computed from a screenshot, so it can be watched like a regression (reasoned, measures validated on maps and object arrays; on photographs of scenes they explained little of the search time, Henderson et al. 2009).
  "Clutter is the state in which excess items, or their representation or organization, lead to a degradation of performance at some task." (Rosenholtz et al. 2007, `10.1167_7.2.17`)
- Half-transparent chrome over content costs about as little as opaque chrome in most conditions, though opaque was fastest overall; very transparent chrome fails (measured, lab study).
  "In most cases transparency levels of 50% and 0% (opaque) seem to work about equally well, independent of icon type or background." (Harrison et al. 1995, `10.1145_215585.215669`)
  "Given the response time and error rates combined, 90% (highly transparent) palettes seem unusable." (Harrison et al. 1995, `10.1145_215585.215669`)
  "For overall response time performance per transparency level (across all data points), the groupings were: 90% + 75% (slowest), 50%, and 0% (opaque - fastest)." (Harrison et al. 1995, `10.1145_215585.215669`)
- Hiding the commands hides them from beginners (reasoned, review).
  "the corollary of making novice functionality visible is that expert functions are often suppressed, thus reducing the likelihood that they will be discovered" (Cockburn et al. 2014, `10.1145_2659796`)
- Vendors ship two levels of hiding, each with a visible way back (reported, vendor docs).
  "A hidden region leaves a little arrow sign." (Blender Foundation 2026, `abe52834aeb957cad9a3fcf6cb7b5936`)
  "Once all objects are deselected, the right sidebar minimizes again." (Figma 2026, `7dce6b7bbaa4f728aa0bc905ebe86470`)
  "you can temporarily display hidden panels by hovering near the edge of the application window (Windows) or monitor (macOS)." (Adobe 2026, `e2054894fe203ebfe26a568eefb6dd4c`)
  "Because people can customize the toolbar or hide it, it can’t be the only place that presents a command." (Apple 2026, `86676f5db95715232055f602fbd00b2a`)
- Overlapping chrome is a shipped option in the two largest editors read (reported, vendor docs).
  "This makes regions overlap the viewport." (Blender Foundation 2026, `95b10d309ba391978ff2895bb5069c6d`)
  Unity's Scene view overlays float or dock over the view (`231434f711dd8581d20a06451e81eefd`, `bf8246f355a0b213c99de5f6be3dc166`).
- Godot's distraction-free mode hides the docks only, remembers their split, and is shared across tabs by default (reported, docs; code read).
  "the distraction-free mode toggle is shared between all tabs." (Godot Engine contributors 2026, `088f29091b41d45c26648955f4e335bf`)
- Users object when chrome is moved or hidden without a choice (reported, forum threads).
  "I’d much prefer to just hide the toolbar and leave the rest of the UI intact." (Figma Forum 2025, `f98a6703ba777232fac96be2fe2f207b`)
- No source sets a percentage of the screen for chrome (reasoned): every source gives a mechanism (toggle, layer, overlap, two levels), not a number.

### RQ2 Small and legible

- Shrinking costs little until a few millimetres, then the cost doubles (measured, lab study).
  "But we observe an important deterioration from scale 4 (targets of 4-32 pixels) to scale 1 (targets of 1-8 pixels): there are twice as many errors and a reduction in speed of about 25%." (Chapuis and Dragicevic 2011, `10.1145_1993060.1993063`)
  "We find that quantization is not a problem, but both motor and visual sizes are limiting factors." (Chapuis and Dragicevic 2011, `10.1145_1993060.1993063`)
- The limit is an angle at the eye, not a pixel count (measured, lab study).
  "Thus, our results show that Fitts' law begins to breakdown when the VAS of W is smaller than 17.1', which is close to the minimum recommended visual angle, 16'" (Song et al. 2012, `10.1080_10447318.2011.618096`)
- For a wide, short control the smaller side sets the difficulty, and the width along the approach predicts it as well (measured, lab study).
  "This pragmatic approach has intuitive appeal in that the smaller of the two dimensions seems more indicative of the accuracy demands of the task." (MacKenzie and Buxton 1992, `10.1145_142750.142794`)
  "The SMALLER-OF model had the highest correlation and the lowest standard error, while the STATUS QUO model (W) had the lowest r and the highest SE." (MacKenzie and Buxton 1992, `10.1145_142750.142794`)
- Bigger toolbar buttons were faster, and compact grids beat spread-out ones (measured, 22, 30 and 38 px buttons).
  "They clearly show that the bigger the target stimuli are, the shorter acquisition times are obtained." (Michalski 2012, `10.1016_j.chb.2011.07.010`)
  "As for the layout variable, the efficiency results showed the superiority of more compact arrangements (e.g., squares) over the more dispersed layouts." (Michalski 2012, `10.1016_j.chb.2011.07.010`)
- A control can be drawn small and hit large (measured, two lab studies; reported, Material guideline).
  "The overall mean movement times were 1.250 seconds for the point cursor and 0.879 seconds for the bubble cursor." (Grossman and Balakrishnan 2005, `10.1145_1054972.1055012`)
  "DynaSpot provides an average speed-up of 18% over a conventional point cursor" (Chapuis et al. 2009, `10.1145_1518701.1518911`)
  "For example, an icon may appear to be 24 x 24dp, but the padding surrounding it comprises the full 48 x 48dp touch target." (Google 2026, `93068ee45e4d13413160ebe02efb18f9`)
- These tricks weaken where targets crowd (reasoned: a review, and one lab paper's future work).
  "In particular, those techniques that attempt to facilitate pointing by increasing W do not scale well to selection from multiple targets." (Balakrishnan 2004, `10.1016_j.ijhcs.2004.09.002`)
  "The presence of a potential target on the path of a pointing movement increases the distance to the real target, thus reducing the benefit of semantic pointing." (Blanch et al. 2004, `10.1145_985692.985758`)
- Labels set a floor that icons do not (reasoned, lab system paper; reported, Blender guideline).
  "The main real-estate constraint for menus is that labels must be readable, so the visual size of menu items cannot be reduced significantly (Figure 13a)." (Blanch et al. 2004, `10.1145_985692.985758`)
  "Labels avoid such issues and should generally be the first choice." (Blender Foundation 2026, `f404f071eadfa9b91247b576a39b336d`)
  "Icons without label may be used if space is clearly limited." (Blender Foundation 2026, `f404f071eadfa9b91247b576a39b336d`)
- The accessibility floor is 24 px with two exceptions that matter in a map editor (reported, standard).
  "It is still possible to have very small, and difficult to activate, targets and meet the requirements of this success criterion, provided that the targets don't have any adjacent targets that are too close." (W3C WAI, `0bc2230aa56987d4f2ad05e2786068a2`)
  "in digital maps, the position of pins is analogous to the position of places shown on the map." (W3C WAI, `0bc2230aa56987d4f2ad05e2786068a2`)
  "It can be beneficial to provide an option to increase the active target area without increasing the visible target size." (W3C WAI, `0bc2230aa56987d4f2ad05e2786068a2`)
- Platform guides agree that density is a choice for mouse users, not an automatic change (reported, vendor guides).
  "Density shouldn’t automatically change across breakpoints or orientation unless a person changes it." (Google 2026, `6fe0864d402708b154a2c9657c788b29`)
  "For desktop applications where users primarily use a mouse or keyboard, you can apply a compact density style to reduce the height and padding of controls." (Microsoft 2026, `fd36fc562ed13b090dfbed934efa4287`)
- Small text needs contrast and weight (reasoned, review; reported, Apple guideline).
  "If you use a custom font with a thin weight, aim for larger than the recommended sizes to increase legibility." (Apple 2026, `fd378311ca9d79236d2ddad30a8d72ad`)
  "The lower the contrast, the larger the font-size needs to be." (Cauz et al. 2024, `10.1007_s10055-024-00949-6`)
- Shipped editors sit between 18 and 26 px per control (measured from code): egui's interact height is 20 px (`style.rs:1710` at `de7af55b`), Blender's widget unit is 20 px at scale 1 (`source/blender/windowmanager/intern/wm_window.cc:778-780` at `218c84a8`), the Bevy prototypes draw 18 px buttons (`bevy_toolbar/src/lib.rs:138` at `55723a3e`) and Fyrox 26 px wide icon buttons (`editor/src/scene_viewer/mod.rs:390` at `9ac26089`).
- Handles in the viewport are hard to grab; one studio flipped the axes toward the camera rather than enlarge them, and Maya and Blender let a person resize the gizmo (reported, talk).
  "It can be hard to grab the correct gizmo axis" (Storm 2018, `eeba4fcbcc192cc20f027885b5c4037e`)
  "So no changes are necessary here at all." (Storm 2018, `eeba4fcbcc192cc20f027885b5c4037e`)
- A rarely wanted, harmful target may be small on purpose (reasoned, game-tools book).
  "By comparison, the close button for a sequence is only a few pixels across, making it difficult to click by accident." (Lightbown 2015, `lightbown_designing_ux_of_game_dev_tools_2015`)

### RQ3 On demand

- Menus that appear on demand cost no standing room (reasoned, review and field study).
  "Menus do not require permanent screen space because they appear on demand and are closed immediately after the selection of an item." (Bailly et al. 2017, `10.1145_3002171`)
  "A user is not delayed by the display of the menu, and a mark obscures very little of the screen." (Kurtenbach and Buxton 1994, `10.1145_191666.191759`)
- A learnt mark is several times faster than the same menu, and people drift to marks with use (measured, field study of two users).
  "Selection time, for both users, was substantially faster when drawing a mark than when using the menu." (Kurtenbach and Buxton 1994, `10.1145_191666.191759`)
  "The ability to switch back and forth between menus and marks is important." (Kurtenbach and Buxton 1994, `10.1145_191666.191759`)
- Radial menus hold about eight items in expert use, a nested choice drawn as one zigzag stroke is less accurate than the same choice drawn as separate strokes, and lists that change do not suit them (measured, lab studies, the first as a review reports it; the last reasoned).
  "Marking menus can hardly contain more than eight items in expert mode (twelve at the price of degraded performance)" (Bailly et al. 2017, `10.1145_3002171`)
  "with the simple mark technique having an accuracy of 93%, while the compound mark technique was 80%." (Zhao and Balakrishnan 2004, `10.1145_1029632.1029639`)
  "Marking menus, however, are not appropriate when the list of items changes dynamically." (Kurtenbach and Buxton 1994, `10.1145_191666.191759`)
- Blender's rules for pies match the lab limit (reported, guideline; code read).
  "Pie menus should generally be limited to 8 items." (Blender Foundation 2026, `73a1e8b9b6b95bed4df9253649040b5f`)
  "The same item should always appear at the same position." (Blender Foundation 2026, `73a1e8b9b6b95bed4df9253649040b5f`)
- Novice use should rehearse expert use (reasoned for the Hotbox; measured for ExposeHK).
  "We wanted to produce a menu access technique where novice operation was a rehearsal of expert behavior." (Kurtenbach et al. 1999, `10.1145_302979.303047`)
  "With ExposeHKT, 94% of correct selections were completed using hotkeys, compared with 50% with audio and only 35% with tooltips" (Malacria et al. 2013, `10.1145_2470654.2470735`)
- A preview shown only when the person hesitates cuts errors on unfamiliar commands (measured, lab study).
  "Through testing we found it better to display a preview only if the stroke movement is relatively slow." (Kristensson and Zhai 2007, `10.1145_1240624.1240797`)
  "Error rate differed dramatically between the conditions with average error rates as low as 1% in both trials in the Preview condition (Figure 8) but on average 10.5% in the No Preview condition." (Kristensson and Zhai 2007, `10.1145_1240624.1240797`)
- Invisible gesture widgets keep the eyes on the work, at the price of more misses (measured, lab study).
  "Overall movement times were 2.19s for Icon, and 1.76s for Hover Widget." (Grossman et al. 2006, `10.1145_1124772.1124898`)
  "The data shows that users have the ability to maintain their focus of attention on the grid while activating the Hover Widget, while selecting the icon causes divided attention." (Grossman et al. 2006, `10.1145_1124772.1124898`)
  "The error rate was 5.6% with the Hover Widgets, and 1.3% with the icon." (Grossman et al. 2006, `10.1145_1124772.1124898`)
- A tooltip that grows into help raised first-session task completion sevenfold; a week later, against help rewritten to match it, the gap was smaller and not significant (measured, lab study with novices).
  "with completion rates of 10% for Help and 70% for ToolClip" (Grossman and Fitzmaurice 2010, `10.1145_1753326.1753552`)
  "In this session, the completion rates were closer." (Grossman and Fitzmaurice 2010, `10.1145_1753326.1753552`)
  "Just like traditional tooltips, ToolClips fade in when the cursor dwells over an associated visual user interface component for 400ms, providing a low transaction cost." (Grossman and Fitzmaurice 2010, `10.1145_1753326.1753552`)
- Transient help must not cover the work it explains (reasoned; readers in one study said so).
  "A contextual help system should not persistently occlude the user's working data, as users may want to visually compare provided examples to their own work [20]." (Grossman and Fitzmaurice 2010, `10.1145_1753326.1753552`)
  "Readers reported that these tooltips occluded text that they wished to see (T4, T6, E7) without providing much value beyond the first definition (T1, T4-6)." (Fok et al. 2021, `10.1145_3411764.3445648`)
- Showing what a control will change, only where it will change, cut clicks while completion times tended to rise, with people told to use as few clicks as possible (measured, online study, n=94).
  "In our evaluation, we found that users require less clicks to achieve tasks and are more confident about their actions when feedforward information was available." (Coppers et al. 2019, `10.1145_3331162`)
  "Completion times, on the other hand, tend to increase in the condition with the feedforward layer." (Coppers et al. 2019, `10.1145_3331162`)
- Contextual commands are near the work but hard to discover (reasoned).
  "Contextual menus have a small spatial offset and are therefore more efficient than toolbars and menu bars." (Beaudouin-Lafon 2000, `10.1145_332040.332473`)
  "Because contextual menus are not always visible, they are difficult to discover for beginners." (Lightbown 2015, `lightbown_designing_ux_of_game_dev_tools_2015`)
- Figma prototyped controls that follow the cursor and dropped them as unpredictable (reported, talk).
  "as played with it we felt like it made it difficult to anticipate where your controls would appear next" (Oh et al. 2024, `d19e794cc9d6f6199d0664788b3a1060`)
- A pie flick can toggle hidden state by accident (reported, talk).
  "if you just hold period key brings up the pi menu and then if you just accidentally flick to the top right it'll just turn it on" (Price 2024, `d1318cd4497f89aab66ece47e4b798de`)
- Contextual bars and radial menus ship in Adobe and Houdini (reported, vendor docs).
  "It dynamically updates to show the most relevant actions directly on the canvas, helping you complete common workflows faster without navigating multiple panels." (Adobe 2026, `d59a1163c29ba4c0647ee070189c2ab4`)
  "Radial menus appear at the mouse pointer, feature large hit targets, and put all options equidistant from the pointer, requiring less mouse movement." (SideFX 2026, `c2e68b764b9e12f334544e5c0c556c25`)

### RQ4 The Night Shift at a glance

- A cue inside the field of view is seen while working; a cue on a separate screen is missed more often (measured, lab study, n=8).
  "The two-monitor setup provided much less support for peripheral vision and which led to a 254% higher collision rate." (Baudisch et al. 2002, `10.1145_503376.503423`)
- Motion is the expensive part of a peripheral display (measured, three experiments).
  "Taken together, these results demonstrate that motion of a scrolling display dominates performance on concurrent tasks." (Maglio and Campbell 2000, `10.1145_332040.332438`)
  "Motion or animation (when used) should not be continuous." (Maglio and Campbell 2000, `10.1145_332040.332438`)
- Show what is relevant to the task (measured, an earlier lab study a thesis proposal reports); a form read at a glance is that proposal's next study, not yet measured (reasoned).
  "Results show that task-relevant information gives the most benefit and that task-relevant information plus change detection adds slightly more benefit." (Matthews 2006, `10.1145_1142405.1142457`)
- Interrupting at random costs time and errors, by the count of earlier studies Iqbal and Bailey 2006 cite; waiting for a break pays (measured, lab studies and field logs of busy states).
  "interrupting tasks at random moments can cause users to take up to 30% longer to resume the tasks, commit up to twice the errors" (Iqbal and Bailey 2006, `10.1145_1124772.1124882`)
  "Results showed that scheduling notifications at breakpoints reduces frustration and reaction time relative to delivering them immediately." (Iqbal and Bailey 2008, `10.1145_1357054.1357070`)
  "For Scheduled notifications that were delivered, the mean deferral time (the time from when they were generated to when they were delivered) was 88.6s (S.D. 139.3s)." (Iqbal and Bailey 2008, `10.1145_1357054.1357070`)
  "The mean duration of the busy sessions was found to be 43.12 seconds with a standard deviation of 51.79 seconds." (Horvitz et al. 2005, `10.1007_11527886_59`)
- Relevance decides how long a message may wait (measured, lab study).
  "The key implication of these results is that notifications deemed relevant to the ongoing activity should be scheduled at Medium or Fine, while notifications of general interest should be scheduled at Coarse." (Iqbal and Bailey 2008, `10.1145_1357054.1357070`)
- An agent should model attention and defer what can wait (reasoned, principles).
  "Agents should employ models of the attention of users and consider the costs and benefits of deferring action to a time when action will be less distracting." (Horvitz 1999, `10.1145_302979.303030`)
- Most people wanted proactive AI help, but under half once it came sooner, offered more and dropped its guiding prompts (measured, online study); its salience should match the action (reasoned, in-person study).
  "less than half of participants (47%) in the Persistent Suggest proactive condition preferred having the proactive assistant." (Chen et al. 2025, `10.1145_3706598.3714002`)
  "We find that the vast majority of participants prefer the proactive variant over the baseline for both the Suggest and Suggest and Preview proactive assistants (90% and 80% of participants respectively)." (Chen et al. 2025, `10.1145_3706598.3714002`)
  "reducing the amount of time that an assistant waits to provide a suggestion (from 20 seconds to 5 seconds), increasing the number of suggestions shown (from 3 to 5), and removing guiding prompts." (Chen et al. 2025, `10.1145_3706598.3714002`)
  "participants reported that the salience of the AI presence should match the significance of the action" (Pu et al. 2025, `10.1145_3706598.3713357`)
- Showing what automation does looks promising for awareness and performance without adding workload where people supervise it or answer its proposals, and one reviewed study found more text added reading (measured, systematic review of 17 studies).
  "Our data suggests a promising effect of automation transparency on Situation Awareness and operator performance, without the cost of added mental workload" (van de Merwe et al. 2024, `10.1177_00187208221077804`)
  "The authors concluded that an increase in the amount of text led to additional reading load" (van de Merwe et al. 2024, `10.1177_00187208221077804`)
- Awareness belongs at the object, where the work is (reasoned, framework).
  "Of these divisions, the approach that holds perhaps the most promise for natural and effective awareness support is the situated-literal approach." (Gutwin and Greenberg 2002, `10.1023_a:1021271517844`)
  "Without workspace awareness information, people will miss opportunities to collaborate, and will often interrupt the other person inappropriately." (Gutwin and Greenberg 2002, `10.1023_a:1021271517844`)
- People must never feel out of control of an agent (reported, debate transcript).
  "users must be able to turn over control of tasks to agents but users must never feel out of control" (Shneiderman and Maes 1997, `10.1145_267505.267514`)
- Screen room is the limit for background awareness, and salient cues are spent sparingly (reasoned, system paper).
  "Limited screen real estate makes it impossible to maintain an awareness of background activities." (MacIntyre et al. 2001, `10.1145_502348.502355`)
  "As faces are extremely salient visual cues, our intention is to use them sparingly." (MacIntyre et al. 2001, `10.1145_502348.502355`)
- An abrupt onset draws the eye without a banner (reasoned from cited work, measured in menus).
  "the attention-capturing behavior of abrupt onset can occur below the threshold of subjective awareness [13], suggesting that abrupt onset can be used unobtrusively." (Findlater et al. 2009, `10.1145_1518701.1518956`)
- Wrong automation, and the trial and error of undoing it, drove some people off a copilot that did the whole task (measured, lab study).
  "These challenges led some participants (6/20) to abandon AutoCopilot entirely." (Khurana et al. 2025, `10.1145_3706598.3713431`)

### RQ5 Adapting

- People prefer to control the change; changes the machine starts trouble them (reasoned and measured).
  "machine initiated changes to user interface features seem to be troubling to users." (Shneiderman 2003, `10.1145_957205.957206`)
  "The results showed that the adaptable menu was the best in terms of both performance and satisfaction." (Park et al. 2007, `10.1016_j.ergon.2007.04.006`)
  "three-fourths of the subjects (75%) complained that it was confusing when the selection frequency changed" (Park et al. 2007, `10.1016_j.ergon.2007.04.006`)
- Yet people seldom keep a customisation up to date: in a field study they added functions but never removed any (measured, field study), and one paper states, citing others, that people rarely customise at all (reasoned).
  "Furthermore, even when given the opportunity, people do not customize [50,63,65], and even more rarely re-customize as their work habits change [52]." (Gajos et al. 2010, `10.1016_j.artint.2010.05.005`)
  "in the field study, users never removed functions from their Personal Interfaces and those users who adopted the As You Go strategy often had trouble continuing to customize as the study progressed." (Bunt et al. 2004, `10.1145_964442.964465`)
- People may not notice an adaptation at all (measured, field study).
  "Seven of the 20 participants had to be informed that the short menus were in fact adapting to their personal usage." (McGrenere et al. 2002, `10.1145_503376.503406`)
- Adaptation that moves things fails when habits change, and a wrong guess costs more than no guess (measured).
  "When frequently used items changed in Block 4, the selection time noticeably increased and it became slower than any other menu types regardless of the location of frequent items." (Park et al. 2007, `10.1016_j.ergon.2007.04.006`)
  "In row 5, we observe that users are also significantly faster (W(22)=4.17, p=.0003) in Control condition (μ=3.40, σ=1.07) than in Cloud condition with low prediction (P–: μ=5.60, σ=1.65)." (Vanderdonckt et al. 2018, `10.1145_3172944.3172975`)
- Automatic changes cause a performance dip while the person learns them (reasoned, review).
  "automatic adaptations are likely to cause a temporary performance dip (Section 5) due to the need for the user to identify and comprehend the interface adaptation." (Cockburn et al. 2014, `10.1145_2659796`)
- A reduced layer built from the real system speeds learning (measured, lab study, n=12); layers for novices and experts are proposed beyond that (reasoned, essay).
  "Training wheels users took an average of 92 minutes to complete the letter-typing task; complete system users took 116 minutes." (Carroll and Carrithers 1984, `10.1145_358198.358218`)
  "First-time and novice users can start at layer 1 and move on to higher layers at any time." (Shneiderman 2003, `10.1145_957205.957206`)
  "Even expert users might appreciate lower layers since frequent operations might be accomplished with fewer steps." (Shneiderman 2003, `10.1145_957205.957206`)
- Experts given a reduced Blender fell back to their shortcuts (reasoned, an observation of four experts in a lab study).
  "Instead, they accessed tools via keyboard shortcuts or the default Blender interface—the operations they were familiar with." (Liu and Sra 2026, `10.1145_3800645.3813081`)
- Expert methods hidden for beginners slow experts later (reasoned, review).
  "Making an interface method visually salient can improve initial performance. However, long-term performance with advanced methods (e.g., shortcuts) will be impaired if they are removed from the display to raise the prominence of novice methods." (Cockburn et al. 2014, `10.1145_2659796`)
- Adapting to window size ships in the Ribbon as versions designed by hand, and research layouts give each control a weight that sets what goes first (reported and reasoned).
  "Thus, when the window gets smaller, widgets with lower weights disappear before those with higher weights." (Jiang et al. 2019, `10.1145_3290605.3300643`)
  "The size adaptation of the Microsoft Ribbon is not automatic—versions for different window widths were designed by hand." (Gajos et al. 2010, `10.1016_j.artint.2010.05.005`)
- What people say before using a layout misleads (measured).
  "Before the experimental trials more compact layouts were rated lower, which was in contradiction with the objective results." (Michalski 2012, `10.1016_j.chb.2011.07.010`)
- People want more transparency as a layout grows familiar (reasoned, an informal prototype observation without numbers).
  "Results from a prototype system suggest that as familiarity with the interactive window layout improved, users preferred corresponding increases in transparency." (Harrison et al. 1995, `10.1145_215585.215669`)
- Game editors look crowded to newcomers, who get used to them (reasoned, think-aloud remarks of the four novices among seven developers).
  "Novice developers reported that Unity user interface seemed crowded at first sight." (Mercan and Onay Durdu 2017, `10.1109_icaict.2017.8687303`)
- Adaptive interfaces are seldom tested well, and predictability and control are the gaps (reasoned, review of 63 studies).
  "Comparing a personalized system with one where the personalization has been removed is deemed a false comparison." (Van Velsen et al. 2008, `10.1017_s0269888908001379`)
  "The reports we read did not generally assess these usability issues (predictability, controllability, unobtrusiveness, privacy and breadth of experience), as compiled by Jameson (2003, 2006)." (Van Velsen et al. 2008, `10.1017_s0269888908001379`)

## The Dark Factory today

Read at bevy_dark_factory origin/main `2ae918ea` through `git show`, and seen running at the same commit on big (Xvfb, 1280 × 720, map `bedroom`).

- Navigation has two axes: ten fixed workspaces, and a dock tree per workspace (`docs/ui/vision.md:56-62`).
- Docks hold panels; there are no floating windows; Reset layout restores one workspace's default (`docs/ui/vision.md:140-146`).
- Layouts resolve user layer, then project layer, and a project's `DockLayout` for a workspace replaces the person's whole (`crates/bevy_dark_factory/src/settings.rs:878-921`).
- The toolbar stands only on Map, World and Kit (`docs/ui/vision.md:92-96`); the workspace strip folds into the chrome bar when a workspace has one panel (`docs/ui/vision.md:98-100`).
- The status bar carries project, map, workspace and selection on the left, and live link, reload, jobs and problems on the right (`docs/ui/vision.md:147-148`).
- The activity bar has one icon per workspace, with badges for problems and waiting wishes (`docs/ui/vision.md:149-156`).
- Zen (`Shift+Cmd+M`) hides the menu bar, chrome bar, toolbar, strip, both docks, terminal, status band and empty-map prompt, with a toast on entry (`crates/bevy_dark_factory/src/shell_view.rs:1-11`).
- Zen is session state, so the editor never opens bare (`crates/bevy_dark_factory/src/shell_view.rs:40`).
- The `Art NN%` control shows the art's share of the window; a click toggles Work and Look, and in Look it floats over the art as the only chrome left (`crates/bevy_dark_factory/src/shell_view.rs:552-590`).
  The owner chose two states, Work and Look, on 2026-11-27 (`crates/bevy_dark_factory/src/shell_view.rs:558-561`).
- Measured in the running editor: **Art 41%** on Map with default docks, **Art 29%** with the terminal open, **Art 100%** in Zen.
- A floor on the viewport already exists as layout data: `viewport_min_w` 420 and `workbench_floor_h` 420, beside the owner's 12 px divider (`crates/bevy_dark_factory/src/style/editor.yaml:97-108`).
- The rules: P2 says regions do not overlap, work goes on while something loads, and a dialog is for a question only the user can answer (`docs/ui/vision.md:22`); P4 shows hotkey badges while a modifier is held (`docs/ui/vision.md:24`); P5 never reorders menus (`docs/ui/vision.md:25`); P8 sends low-priority progress to the status bar (`docs/ui/vision.md:28`); P9 keeps agent work visible (`docs/ui/vision.md:29`); P11 sets a 24 px target floor in compact density (`docs/ui/vision.md:31`).
- Badges are shown while the letter **K** is held, not a modifier as P4 states (`crates/bevy_dark_factory/src/keys.rs:1697-1698`).
- The editor's shipped sheet is compact density, gooey's `Density::Compact` with `SkinPreset::Tool` (`docs/ui/vision.md:184`, `crates/bevy_dark_factory/tests/a_panels_inset_follows_the_skins_density.rs:114`); settings layer defaults, user and project files with live reload (`docs/ui/vision.md:167-175`).
- Marks in fixed squares are 16 px atlas cells, and the atlas is full at 24 cells (`docs/ui/vision.md:261-272`).
- The editor's own research gap names docking, inspectors and settings UIs as resting on industry guidance only (`docs/ui/vision.md:282`).
- The editor follows the Night Shift: after an agent's change the camera eases to it, unless the person used the view in the last 2 s (`crates/bevy_dark_factory/src/follow.rs:57-63`).
  A look chip over the viewport names the oldest change not yet shown and how many more wait, and `Shift+Cmd+L` or its Look button looks at it (`crates/bevy_dark_factory/src/follow.rs:555-627`, `crates/bevy_dark_factory/src/keys.rs:2051-2059`, `docs/guide/keys.md:112`).
  The chip survives Look: seen running at the same commit, after a change the Night Shift made while the person held a key.
  The person's first gesture clears the queue of unshown changes (`crates/bevy_dark_factory/src/follow.rs:487-499`).
- A hand-back is a modal by default: answering in the AGENT block is off unless the person turns it on for the sitting (`crates/bevy_dark_factory/src/night_shift.rs:62-66`, `crates/bevy_dark_factory/src/ops_brp.rs:4305-4311`).
  The modal's Yes is Undo, and `Y` is also Tip about x on the Map (`docs/guide/keys.md:98`).
  Seen running in Look: the question covers the room, its highlighted button is Undo 2 operations, and its hint reads Y proceeds, N stops.
- The status band's agent light shows the self-test connection, not what the Night Shift is doing (`crates/bevy_dark_factory/src/terminal_agent.rs:576-584`).
- The agent can run any registered command, `shell.zen` included; the status note it writes is folded by the Zen it reports (`crates/bevy_dark_factory/src/ops_brp.rs:3562-3650`).
- Open notes are drawn as rectangles on the ground in every Map state, Look included; the notes list and its asks sit in the left Inspector, which Look folds (`crates/bevy_dark_factory/src/editor.rs:2321-2346`, `crates/bevy_dark_factory/src/shell_view.rs:479-486`).
  There is no note pill yet: point-and-note's I1 is adopted but unbuilt ([point-and-note](2026-11-28-point-and-note-agentic-editor-ui.md)).

## Ideas

Twenty-three raw ideas from six lenses (the Night Shift's interface; human authoring; procedural generation; provenance and the operation log; verification and seeing; performance) were merged into fourteen, M1 to M14.
A critic checked each against bevy_dark_factory origin/main `2ae918ea`, and two prior-art searchers checked each against engines and editors and against agentic tools and MCP servers, capturing every page they cite.
Four were dropped (below), ten survive, ranked by the sum of five scores from 1 to 5: Evidence, Novelty (the lower of the two searchers' scores), Vision fit, Leverage, Cost (5 is cheapest).
Evidence breaks a tie; where both tie, the idea the critic would build first ranks first.

| Rank | Idea | Evidence | Novelty | Vision fit | Leverage | Cost | Sum |
|---|---|---|---|---|---|---|---|
| I1 | Asks wait for a break | 5 | 4 | 4 | 4 | 4 | 21 |
| I2 | A target audit of the rendered layout | 5 | 3 | 5 | 3 | 4 | 20 |
| I3 | One Night Shift cue in Look | 4 | 3 | 4 | 4 | 4 | 19 |
| I4 | Art share net of overlays, and one sweep | 4 | 3 | 5 | 3 | 3 | 18 |
| I5 | Arrangements with a swap-back slot | 4 | 3 | 4 | 3 | 4 | 18 |
| I6 | Legibility over the art for floating chips | 4 | 3 | 5 | 2 | 4 | 18 |
| I7 | Since you looked | 3 | 3 | 5 | 4 | 3 | 18 |
| I8 | A dwell card at the piece | 4 | 3 | 4 | 3 | 3 | 17 |
| I9 | Reveal latency in milliseconds | 4 | 3 | 4 | 2 | 4 | 17 |
| I10 | A view the Night Shift changed is a lease | 3 | 4 | 4 | 3 | 3 | 17 |

Review note: I4's Evidence 4 was scored before review found that its overlay study does not support the net share (see I4); at 3 it would sum 17 and fall below I8 and I9 on the tie-break, out of the top seven, so whether it stays recommended is the owner's call.

The critic's cross-cutting finding shapes four of them.
Look is everything hidden except the Art control (`shell_view.rs:558-561`), and the look chip already survives it (`follow.rs:555-627`).
I3 makes that chip the one Night Shift cue, with a fixed place and a budget, and I7 and I10 are states of it rather than new survivors.
None of the ten extends `press_waiting`, which already synthesises key events for agent-run chords (`command_run.rs:131-150`) against goal 2.

### I1. Asks wait for a break: the hand-back is held until the person's gesture ends

**Recommended (owner, 2026-11-29).** Owner's annotation: none (Checkpoint D answered with the top seven, no annotations).

**Problem.** A hand-back opens as a modal the moment the Night Shift calls `blueprint_present`, because answering in the AGENT block is off by default (`night_shift.rs:62-66`, `ops_brp.rs:4305-4311`).
The modal's Yes is Undo (`present.rs:6-12`), and `Y` on the Map is Tip about x (`docs/guide/keys.md:98`).
A modal that opens mid-stroke can turn the person's next `Y` into an undo of the Night Shift's whole task.
With the block answer on, the inline test checks that the block exists, not that it is visible (`ops_brp.rs:4309`), so in Look a hand-back waits in a folded block nobody sees.

**Mechanism and source.** Interrupting at a random moment costs up to 30% longer resumption and twice the errors, by the earlier studies Iqbal and Bailey 2006 cite, and scheduling at breakpoints cut frustration and reaction time (Iqbal and Bailey 2006, `10.1145_1124772.1124882`; Iqbal and Bailey 2008, `10.1145_1357054.1357070`).
A message relevant to the current activity should come at a medium or fine breakpoint, between the smaller units of the task, rather than wait for a coarse one (Iqbal and Bailey 2008).
An agent should model attention and defer what can wait (Horvitz 1999, `10.1145_302979.303030`), and fewer than half of people preferred proactive help once it came sooner, offered more and dropped its guiding prompts (Chen et al. 2025, `10.1145_3706598.3714002`).

**Sketch.**

- The editor already knows when a person is mid-gesture: `Following.working` and `busy` hold the camera follow back (`follow.rs:188-195`, `follow.rs:228-231`, `FOLLOW_IDLE_S` at `follow.rs:57-63`).
- `editor_present` reads the same signal: while the person is busy, the hand-back is stored, and the modal opens on the first frame the person is idle.
- The hold applies to the modal, the default path, as well as to the block.
- The inline path asks whether the AGENT block is visible; a folded block hands the question to the modal.
- No new queue: `editor_present` already refuses a second hand-back while one waits (`ops_brp.rs:4254-4258`).
- Nothing about the person's gestures is exposed over MCP.

**Why new.** Do Not Disturb defers by app, clock or chosen condition, and agent tools fire their notification when the agent needs input; no editor or agent found holds an agent's question until the person's own gesture ends.

**Prior art.** [Windows Do not disturb](https://support.microsoft.com/en-us/windows/notifications-and-do-not-disturb-in-windows-feeca47f-0baf-5680-16f0-8801db1a8466) (capture `7d84ac7b62989746eebe63a4696a28a3`); [VS Code agent settings, `chat.notifyWindowOnConfirmation`](https://code.visualstudio.com/docs/agents/reference/ai-settings) (`4e8922d918b8ec871be0ae4a096c3783`); [a closed request to delay Claude Code alerts until the person has stopped interacting with it](https://github.com/anthropics/claude-code/issues/7460) (`b962d888914f348e00da00a4dcd711d8`).

**Test.** Headless: with a drag in progress, `blueprint_present` opens no confirm, and a `Y` pressed during the drag tips the piece and undoes nothing.
Once the drag ends and the idle time passes, the confirm is open with the hand-back's question.
With the block answer on and Look active, the hand-back asks in the modal, not in the folded block.

**Critic.** Keep with changes: reuse the follow's busy signal, apply it to the modal, gate inline on visibility, and drop the ask queue and stakes field.

**Scores.** Evidence 5, Novelty 4, Vision fit 4, Leverage 4, Cost 4.

### I2. A target audit of the rendered layout, with an allow-list the owner writes

**Recommended (owner, 2026-11-29).** Owner's annotation: none (Checkpoint D answered with the top seven, no annotations).

**Problem.** P11 sets a 24 px floor (`docs/ui/vision.md:31`), but nothing measures the layout the editor actually draws.
bevy_gooey checks the skin's own minimum, not the rendered rectangles, and the owner's divider is already 12 px (`style/editor.yaml:105`).
A floor that is not measured drifts, and a floor measured without its exceptions fails on day one.

**Mechanism and source.** For a wide, short target the smaller side sets the difficulty (MacKenzie and Buxton 1992, `10.1145_142750.142794`).
The cost of shrinking is set by the angle at the eye, not the pixel count (Song et al. 2012, `10.1080_10447318.2011.618096`).
WCAG 2.5.8 passes a target under 24 px when a 24 px circle on it touches no other target (`0bc2230aa56987d4f2ad05e2786068a2`).
Bigger toolbar buttons were faster in a lab study of 22, 30 and 38 px buttons (Michalski 2012, `10.1016_j.chb.2011.07.010`).

**Sketch.**

- A headless sweep lays the editor out at the reference window and at the interface sizes the settings allow (`settings.rs:57`).
- For every interactive node it records the smaller side in logical pixels and whether the WCAG spacing circle is clear.
- A target fails when its smaller side is under 24 px and its spacing circle touches another target.
- An allow-list in the repository names each exception with the owner's reason, the 12 px divider (#476) first.
- The millimetre floor and a screen-density setting are out; the interface-size setting already answers a dense screen.

**Why new.** Android's and Apple's audits check apps against a minimum size, set in the scanner or built in, and one splat editor tests that panels do not overlap its toolbars; none audits an editor's own chrome against the WCAG spacing rule with an owner's allow-list.

**Prior art.** [Android Accessibility Scanner](https://support.google.com/accessibility/android/answer/6376559) (`0c9ee0832bcd6ebed34b762516723194`); [Apple accessibility audits](https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app) (`143b84a6bdc643e8f0bb73eecb6d3cf1`); [LichtFeld Studio's layout test](https://github.com/MrNeRF/LichtFeld-Studio/pull/3387) (`163e60bcc421e14c76cee87180705230`).

**Test.** The audit is itself the test; it is checked by planting a 16 px button beside another target in a test layout and seeing it fail, then moving it 24 px away and seeing it pass.

**Critic.** Keep with changes: keep the rendered-rect audit with an explicit allow-list, and drop the millimetre marks and the density setting.

**Scores.** Evidence 5, Novelty 3, Vision fit 5, Leverage 3, Cost 4.

### I3. One Night Shift cue in Look: the look chip, blank at rest, with asking and refused

**Recommended (owner, 2026-11-29).** Owner's annotation: none (Checkpoint D answered with the top seven, no annotations).

**Problem.** In Look a note's ask sits in the folded Inspector's notes list (`editor.rs:4046-4055`, `editor.rs:7288-7308`, `shell_view.rs:479-486`), and a write refused while agent writes are paused shows nowhere.
The band's agent light is the self-test (`terminal_agent.rs:576-584`), and the band is folded anyway.
Each idea that wants a Look-time mark (a glyph, a card, a lease chip, a job chip) adds its own survivor, and together they rebuild the chrome the owner removed.

**Mechanism and source.** A cue inside the field of view is seen while working; a second screen led to 254% more rock hits and more than twice the nail hits (Baudisch et al. 2002, `10.1145_503376.503423`).
Motion is the expensive part of a peripheral display, so the cue appears and stays still (Maglio and Campbell 2000, `10.1145_332040.332438`), and an abrupt onset draws the eye without a banner (Findlater et al. 2009, `10.1145_1518701.1518956`).
The salience of the AI's presence should match the significance of the action (Pu et al. 2025, `10.1145_3706598.3713357`), and salient cues are spent sparingly (MacIntyre et al. 2001, `10.1145_502348.502355`).

**Sketch.**

- The look chip (`follow.rs:555-627`, top left, `follow.rs:1227-1230`, `follow.rs:1258`) is the one cue, with three states: changed (today's words), asking, refused.
- Asking covers a waiting note ask and a hand-back I1 is holding; refused covers a write refused under Pause agent writes.
- At rest it is not spawned, following the spawn-on-demand convention (`follow.rs:1196-1201`).
- Each state has its own word and shape, never colour alone, and it never pulses.
- The Art control gains nothing unless the owner asks for it.
- The band's agent light keeps meaning the self-test.

**Why new.** A single agent-status mark is common in code editors, and hide-all modes leave none; a cue that is the one survivor of a hide-all mode, blank at rest, was not found.

**Prior art.** [VS Code agent session status](https://code.visualstudio.com/docs/agents/run/chat-view) (`8b0e31562ea021ecc28dc243fd52c0a4`); [a Cursor request for a waiting mark](https://forum.cursor.com/t/display-question-mark-when-agent-is-wating-for-my-response/159172) (`0a609ae4dc6043db31caec3549f756be`); [JetBrains distraction-free mode](https://www.jetbrains.com/help/idea/ide-viewing-modes.html) (`640941b4bfda59b702cc3768d7e4f569`).

**Test.** Headless in Look: with no agent activity no chip entity exists; after a `note_ask` exactly one chip exists and its words name the ask; after the answer it is gone.
With agent writes paused, a refused write puts the refused state on the same chip, and the window never holds two Night Shift chips.

**Critic.** Keep with changes: only asking and refused are new, working is the look chip's, nothing goes on the Art control without the owner, and the band's light is not reused.

**Scores.** Evidence 4, Novelty 3, Vision fit 4, Leverage 4, Cost 4.

### I4. Art share net of overlays, and one sweep over window sizes

**Recommended (owner, 2026-11-29).** Owner's annotation: none (Checkpoint D answered with the top seven, no annotations).

**Problem.** The Art share is the viewport region's area over the window's (`ops_brp.rs:783-796`), so chips floating over the art do not count against it.
Four separate rules decide what folds: two by workspace (`workspace.rs:317`, `workspace.rs:333`), the bottom dock by the room the window leaves (`shell_view.rs:292-365`), and the layout by text size (`surface.rs:467-479`); floors already exist as data (`style/editor.yaml:97-108`), but no test walks window sizes against all of them at once.

**Mechanism and source.** ORC layouts give each widget a weight so the lower ones go first as the window shrinks (Jiang et al. 2019, `10.1145_3290605.3300643`); the Ribbon's sizes were designed by hand (Gajos et al. 2010, `10.1016_j.artint.2010.05.005`).
An overlay's size made no measured difference to play, and removing the readouts the main task needs did (Caroux et al. 2023, `10.1080_0144929x.2022.2081609`), so the net share corrects what the editor reports about the art and is not a measure of cost; that the number helps is reasoned.

**Sketch.**

- `blueprint_state` gains a second number beside `rects.art_share`: the viewport's area less the union of floating chips over it.
- The `Art NN%` label stays the region share, as its test pins (`tests/the_art_share_control_gives_the_art_the_window.rs:121-144`).
- A headless sweep over window sizes and interface sizes asserts the existing floors (`viewport_min_w`, `workbench_floor_h`) and that a pinned set (the Art control, the menu door, the Night Shift cue's place) stays on screen.
- The four fold rules stay as they are; a drop order held as data waits until a fifth rule is added.

**Why new.** Ordered collapse as data ships in the Ribbon and in UWP's CommandBar, and Unreal collapses its viewport toolbar into an overflow; no editor reports the art left net of its overlays.

**Prior art.** [Windows Ribbon ScalingPolicy](https://learn.microsoft.com/en-us/windows/win32/windowsribbon/windowsribbon-element-scalingpolicy) (`2b490cd17d8b56d7bbcb6cc9ed501510`); [UWP CommandBar `DynamicOverflowOrder`](https://learn.microsoft.com/en-us/uwp/api/windows.ui.xaml.controls.appbarseparator.dynamicoverfloworder) (`747453845db2539f0cdf72a4d7a5c66e`); [Unreal viewport toolbar](https://dev.epicgames.com/documentation/unreal-engine/viewport-toolbar) (`58f5eda8f317c0c7b25455c332bb6ae7`); [Unity overlays](https://docs.unity3d.com/Manual/display-and-hide-overlay.html) (`4e5ea3a1858de0e5916d9103994357e1`).

**Test.** In Look, the net share is below the region share by the floating chips' area, within a pixel; in Work with nothing floating over the viewport the two are equal.
The sweep fails when `viewport_min_w` is raised past what the reference window holds.

**Critic.** Keep with changes: reconcile with the existing floors, report the net share as a second reading, leave the label alone and defer the dock arithmetic rewrite.

**Scores.** Evidence 4, Novelty 3, Vision fit 5, Leverage 3, Cost 3.

### I5. Arrangements: named layouts with one swap-back slot, and the person's layout first

**Recommended (owner, 2026-11-29).** Owner's annotation: none (Checkpoint D answered with the top seven, no annotations).

**Problem.** Each workspace holds one saved layout (`settings.rs:483`, `ui.rs:372-400`), and Reset layout is the only way back, to the workspace's default rather than to an arrangement the person made (`docs/ui/vision.md:145-146`).
A person who opens the terminal for a task drops the Art share from 41% to 29% and must rebuild the docks afterwards.
The project's layout replaces the person's whole when both state one (`settings.rs:914-919`), which no recorded decision chose.

**Mechanism and source.** Most people lived in a small personal interface one click from the full one, and the toggle rated 4.5 out of 5 (McGrenere et al. 2002, `10.1145_503376.503406`).
The adaptable menu beat both adaptive ones on time and satisfaction, and three in four users found the adaptive split menu confusing once the selection frequencies changed (Park et al. 2007, `10.1016_j.ergon.2007.04.006`); machine-initiated changes seem to trouble users (Shneiderman 2003, `10.1145_957205.957206`).
People seldom keep a customisation up to date, so saving must be cheap (Bunt et al. 2004, `10.1145_964442.964465`).

**Sketch.**

- Save arrangement stores the current dock tree under a name, as a full copy in the person's settings.
- Switching to an arrangement keeps the one it replaced in a swap-back slot, and one command swaps them.
- Every action is a registered command, so keys, the palette and MCP reach it alike, with no refusal by source.
- The owner decides whether a project's layout sits under the person's or over it; this research favours under.
- The Night Shift does not propose arrangements.

**Why new.** Named layouts are standard (Unreal, Godot, JetBrains, Cursor); the swap-back slot and a recorded decision on the project's precedence are the only parts not found, and the novelty score is generous.

**Prior art.** [Unreal layout customisation](https://dev.epicgames.com/documentation/en-us/unreal-engine/layout-customization?application_version=4.27) (`329fece4cc6d72c99b4a07a5066144a1`); [Godot editor layouts](https://docs.godotengine.org/en/latest/tutorials/editor/customizing_editor.html) (`d1279a48175fee6c23647f10760a2c80`); [JetBrains layouts](https://www.jetbrains.com/help/idea/tool-window-layouts.html) (`4ebd0de58dc40937d0d0599a2909731d`); [Cursor layouts](https://cursor.com/changelog/2-3) (`160f8c26d1741aa47e2adb0ca9c4364e`).

**Test.** Save two arrangements, switch from one to the other, swap back: the dock tree equals the first byte for byte.
If the owner picks the person first, a project layer that states a layout for the workspace leaves the person's arrangement in force.

**Critic.** Keep with changes: one storage form, a full copy; no Night Shift proposal; no per-source refusal; decide the project-layer override explicitly.

**Scores.** Evidence 4, Novelty 3, Vision fit 4, Leverage 3, Cost 4.

### I6. Legibility over the art for every floating chip

**Recommended (owner, 2026-11-29).** Owner's annotation: none (Checkpoint D answered with the top seven, no annotations).

**Problem.** The Art control and the look chip float over whatever the map draws (`shell_view.rs:565-568`, `follow.rs:1256`), and I3, I8 and point-and-note's card add more.
Both chips carry a backing today (`shell_view.rs:586-590`, `follow.rs:1261`), but nothing checks that a chip stays readable over bright and dark art at every text size.

**Mechanism and source.** Picking from a half-transparent palette over content was in most conditions about as fast as from an opaque one, and a very transparent palette fails (Harrison et al. 1995, `10.1145_215585.215669`).
The lower the contrast, the larger text must be (Cauz et al. 2024, `10.1007_s10055-024-00949-6`), and thin type needs more size (Apple, `fd378311ca9d79236d2ddad30a8d72ad`).

**Sketch.**

- A capture test opens two reference maps, one bright and one dark, in Look and in Work, at the smallest, default and largest text sizes.
- It takes `blueprint_capture_still`, reads each floating chip's rectangle from the state, and measures text against backing and backing edge against art.
- It fails below the contrast ratios WCAG sets for text and for non-text marks.
- No clutter number and no new capture mode.

**Why new.** Contrast audits read app views and attention heatmaps and clarity scores read design stills; none measures an editor's floating chips over a changing 3D scene as a test.

**Prior art.** [Apple accessibility audits](https://developer.apple.com/documentation/accessibility/performing-accessibility-audits-for-your-app) (`143b84a6bdc643e8f0bb73eecb6d3cf1`); [Android Accessibility Scanner](https://support.google.com/accessibility/android/answer/6376559) (`0c9ee0832bcd6ebed34b762516723194`); [Attention Insight](https://attentioninsight.com/attention-insight-figma-plugin/) (`89861d936d2cbca1a4a20012b40ef8ab`).

**Test.** The check passes on today's two chips, and fails when the look chip's backing alpha is set to a tenth in a test skin.

**Critic.** Keep with changes: drop the clutter number and keep a legibility test on the floating chips and any new overlay, using the existing capture.

**Scores.** Evidence 4, Novelty 3, Vision fit 5, Leverage 2, Cost 4.

### I7. Since you looked: a watermark replaces the look chip's volatile queue

**Recommended (owner, 2026-11-29).** Owner's annotation: none (Checkpoint D answered with the top seven, no annotations).

**Problem.** The look chip's queue of unshown Night Shift changes is cleared on the first frame of the person's gesture (`follow.rs:487-499`).
The AGENT history lists three changes (`agent_view.rs:41-42`) in a dock that Look folds.
A person who worked through a long Night Shift run, or came back from Look, cannot tell what changed since they last looked.

**Mechanism and source.** Task-relevant information helps most, and change detection adds a little more (Matthews 2006, `10.1145_1142405.1142457`).
Without workspace awareness people interrupt inappropriately and miss chances to work together (Gutwin and Greenberg 2002, `10.1023_a:1021271517844`).
Across 17 studies, showing what automation does looked promising for awareness without adding workload where people supervise it, and in one of them more text added reading (van de Merwe et al. 2024, `10.1177_00187208221077804`).

**Sketch.**

- The person's session file for the project, kept outside the repository, holds the oplog `seq` the person last looked at (`ops.rs:126-128`, `crates/bevy_dark_factory/src/session.rs:22-27`).
- The I3 cue shows how many agent lines lie past it, from a full read, or as at least N when only the 64 KiB tail was read.
- `Shift+Cmd+L` walks them oldest first, framing placements; operations with nothing to frame (terrain, carve, style) are named in the cue.
- Looking at the last one moves the watermark; a gesture no longer throws the list away.
- Keep all and Undo all sit on the review, through the hand-back's own guard, never on the cue.

**Why new.** Google Docs flags a file someone updated since you last viewed it, and Figma compares a frame since you last viewed it; none returns an agent's hidden work in a 3D editor as one count and one walk.

**Prior art.** [Google Docs, what changed](https://support.google.com/docs/answer/190843) (`54fb6673493ca320d3ebc03d8859f3ed`); [Figma compare changes](https://help.figma.com/hc/en-us/articles/15023193382935-Compare-changes-in-Dev-Mode) (`0109c0e70c96363cd966efc6fc828c96`); [VS Code review of agent edits](https://code.visualstudio.com/docs/agents/run/review-code-edits) (`66b63b61765b1692ff326f6a8c7ec892`).

**Test.** Headless: the agent places three pieces while the person drags; after the drag the cue says three, and three presses of `Shift+Cmd+L` frame them in order and leave the cue blank.
Restarting the editor keeps the count.

**Critic.** Keep with changes: it must replace the look chip's queue rather than add a card, name the placement-only framing and the capped tail, and keep Keep all and Undo all off the toast.

**Scores.** Evidence 3, Novelty 3, Vision fit 5, Leverage 4, Cost 3.

### I8. A dwell card at the piece: which one the verbs will move, and their keys

Owner's annotation: none (not selected at Checkpoint D).

**Problem.** Which piece `R`, `T`, `Y` and `U` act on is shown only in the Inspector's UNDER CURSOR row (`editor.rs:17103-17132`), folded in Look.
The stack position from `H` goes to the status line, also folded, and the gold marker is drawn for a locked target only (`editor.rs:17525-17541`).

**Mechanism and source.** ToolClips fade in after a 400 ms dwell, a low transaction cost (Grossman and Fitzmaurice 2010, `10.1145_1753326.1753552`).
Showing what a control will change, where it will change, cut clicks while completion times tended to rise (Coppers et al. 2019, `10.1145_3331162`), and a preview shown only on hesitation cut errors (Kristensson and Zhai 2007, `10.1145_1240624.1240797`).

**Sketch.**

- After 400 ms still over a piece, a card under the piece's box names it, its place in the stack, and the verb keys.
- It is the same component as point-and-note's note card, anchored to the box, never to the pointer.
- The Inspector row stays, and the target marker is drawn for the unlocked target too.

**Why new.** Dwell tooltips on controls and fixed corner readouts are common; a card at the scene object on dwell was not found in an editor.

**Prior art.** [Unity editor tooltip rule](https://unityeditordesignsystem.unity.com/components/tooltip) (`7eab54790bff1ecca15e6a44bde65f15`); [Maya Heads Up Display](https://help.autodesk.com/cloudhelp/ENU/MayaCRE-Basics/files/GUID-0E9D9594-6664-4B69-B944-8B69E9551415.htm) (`ac77e90babaefd2b16d2d7a8b92e32ed`); [Unreal editor settings](https://docs.unrealengine.com/en-US/Engine/UI/EditorSettings/index.html) (`aa7b88f76c65b1ff00fc3b367bce0b8e`).

**Test.** Over a stack of three, the card names the piece that `R` then turns, in every case of the resolver's tests.

**Critic.** Keep with changes: one card shared with the note pill, anchored to the box, the Inspector row kept.

**Scores.** Evidence 4, Novelty 3, Vision fit 4, Leverage 3, Cost 3.

### I9. Reveal latency in milliseconds for transient overlays

Owner's annotation: none (not selected at Checkpoint D).

**Problem.** A transient overlay that lands a frame late reads as lag; one system was already reordered so the jobs band would not (`chrome.rs:3964`), but no test bounds how soon any overlay appears after its cause.

**Mechanism and source.** Added local latency slowed pointing with a mouse, a controller and a tablet, though not with touch, and the studies it cites found targeting hurt from 41 ms (Long and Gutwin 2019, `10.1145_3290605.3300438`).

**Sketch.**

- A test helper injects a cause and asserts that the overlay is in the first render after it, reporting the gap in milliseconds at the capture's frame rate.
- Overlays are spawned on demand (`follow.rs:1196-1201`), not kept hidden.
- No ledger and no BRP block.

**Why new.** Millisecond budgets are standard on the web; none was found for an editor's overlays.

**Prior art.** [web.dev RAIL](https://web.dev/articles/rail) (`e0dac1b87634b1886cb82267142573c5`); [Interaction to Next Paint](https://web.dev/articles/inp) (`594b275d01935111648acbe1bef6af57`).

**Test.** The helper passes on the jobs band as ordered today, and fails when its refresh is moved after the style pass.

**Critic.** Keep with changes: milliseconds, not frames, and the spawn-on-demand convention.

**Scores.** Evidence 4, Novelty 3, Vision fit 4, Leverage 2, Cost 4.

### I10. A view the Night Shift changed is a lease

Owner's annotation: none (not selected at Checkpoint D).

**Problem.** The Night Shift can hide surfaces and cut sections with no oplog line and no status note (`ops_brp.rs:3486-3488`, `ops_brp.rs:3524`), and it can run Zen, whose status note Zen then folds.
A person finds terrain missing and nothing says why.

**Mechanism and source.** Users must be able to hand tasks to agents but must never feel out of control (Shneiderman and Maes 1997, `10.1145_267505.267514`); a Blender trainer reports users losing hours, one of them three days, to hidden non-default state (Price 2024, `d1318cd4497f89aab66ece47e4b798de`).

**Sketch.**

- Each agent hide or cut is recorded with the value it replaced; the I3 cue shows a view-changed state while any differs.
- One press puts back the values the person has not changed since; a later choice of the person's is never overwritten.
- A hidden-surface lease ends on a workspace change, and a section-cut lease at the session's end, matching their owners.
- The Zen toast says when the Night Shift turned Zen on.

**Why new.** Following and presence ship between people, and Chrome marks automation; none gives an agent's view change an owner, a term and a way back.

**Prior art.** [Figma spotlight](https://help.figma.com/hc/en-us/articles/360040322673-Follow-Along-with-Observation-Mode) (`91e1b19fc87607ae60b50f3321033351`); [Chrome's automation bar](https://help.applitools.com/hc/en-us/articles/360007189411--Chrome-is-being-controlled-by-automated-test-software-notification) (`ff129fbdae056a4563d9c5ce90929e2c`); [VS Code, agent stealing focus](https://github.com/microsoft/vscode/issues/249921) (`ef1361d193903cf89fca20a34feaf5f8`).

**Test.** The agent hides terrain, the person hides a wall, and one press shows the terrain and leaves the wall hidden.

**Critic.** Keep with changes: hidden surfaces and section cuts only, leases that end with their owners, no put-back over the person's later change, and the cheaper Zen toast first.

**Scores.** Evidence 3, Novelty 4, Vision fit 4, Leverage 3, Cost 3.

## Dropped ideas

- **M4. Marking pies for the piece menu and the tools**: standard; Maya's marking menus open by object type on a right press and select on a drag toward the item, and Blender and Houdini ship pies (`4bc0ce3098b53bcbff925d02d35c694b`, `c2e68b764b9e12f334544e5c0c556c25`), so it is a practice to adopt, not a new idea; the tool pie also had no command for Place (`toolbar.rs:497-499`).
- **M6. A speed-coupled pick spot**: no measured miss rate on small pieces, `H` cycling and rectangle select cover the awkward cases (`editor.rs:17513-17523`), and a pick that depends on hand speed is hidden state.
- **M13. A constant mark count with zoom**: it presupposes note pills, which are unbuilt (notes are ground rectangles, `editor.rs:2321-2346`), and a cap could hide the note waiting on the person; clustering is standard in maps and Figma (`fe90bc2308143f64a6b8c2f39157868b`, `8f4d199e3fe9dd203c382eb8646d6616`).
- **M14. A generation run in the job band**: standard (Unity's progress priorities, Houdini's work-item counts; `d12cd83821550ccc22ffe259736efdef`, `9dba1087d616fad1a78613fca05d915f`), and `layout_propose` finishes inside one dispatch (`editor.rs:17996-18002`), so a job would never be seen; the job line's key-order naming (`jobs.rs:161-172`) is a bug to file, not an idea.
- **Parts cut from survivors**: the ask queue, stakes field and person block (I1); a four-state glyph on the Art control (I3); the agent-proposed arrangement, the edits-over-default form and a second layout ledger (I5); the millimetre floor and density setting (I2); the clutter number (I6); the reveal ledger and hidden-overlay convention (I9).

## Guidance this contradicts

Searched with `rg` in bevy_dark_factory, bevy_gooey and this repository's docs for overlap, floating, Zen, status bar, badge, modifier, target size, density and layout.
Lines are at bevy_dark_factory origin/main `2ae918ea`, bevy_gooey origin/main `11e7339` and .github `c36ec39`.
Nothing here was edited; `/dark-inc-feature-backlog` fixes guidance when ideas are adopted.

- `bevy_dark_factory/docs/ui/vision.md:22` — P2: regions do not overlap. — Picking from a half-transparent palette over the work was in most conditions about as fast as from an opaque one (Harrison et al. 1995, `10.1145_215585.215669`), tools that appear on demand take no permanent space (Bier et al. 1993, `10.1145_166117.166126`; Grossman et al. 2006, `10.1145_1124772.1124898`), and Blender's Region Overlap and Unity's overlays ship chrome over the view (`95b10d309ba391978ff2895bb5069c6d`, `231434f711dd8581d20a06451e81eefd`).
  The editor already floats the Art control and the look chip over the art (`bevy_dark_factory/crates/bevy_dark_factory/src/shell_view.rs:565-568`, `bevy_dark_factory/crates/bevy_dark_factory/src/follow.rs:555-627`), and the adopted note card is an overlay too.
  P2 could say that regions do not overlap and that a transient mark at an object may.
- `bevy_dark_factory/docs/ui/vision.md:142` and `bevy_gooey/docs/guide/docks.md:62` — there are no floating windows. — This research agrees for windows; it argues for cards pinned at an object, which these lines do not forbid but a reader may take them to.
- `bevy_dark_factory/docs/ui/vision.md:24` — P4: holding a modifier shows the badges, citing ExposeHK as Malacria, Bailly, Scarr, Cockburn et al. — The editor binds the badges to the letter K (`bevy_dark_factory/crates/bevy_dark_factory/src/keys.rs:1697-1698`), and ExposeHK's authors are Malacria, Bailly, Harrison, Cockburn and Gutwin (`10.1145_2470654.2470735`).
  Either P4 says a held key, or the editor moves the badges to a modifier as the study tested.
- `bevy_gooey/docs/guide/shortcuts.md:49` — `ShortcutBadges` show while a modifier is held. — Same as P4: the Dark Factory's host binding is a letter key, so the toolkit's description is narrower than its use.
- `bevy_dark_factory/docs/ui/vision.md:28` — P8 says where low-priority news goes (the status bar), not when anything may interrupt. — The cost of an interruption depends on when it lands: resumption lag differs between task boundaries (Iqbal and Bailey 2006, `10.1145_1124772.1124882`), and holding notifications for a breakpoint lowered frustration and reaction time (Iqbal and Bailey 2008, `10.1145_1357054.1357070`).
  The default hand-back modal opens the moment the agent asks (`bevy_dark_factory/crates/bevy_dark_factory/src/ops_brp.rs:4305-4311`), and Look hides the status bar P8 names.
- `bevy_dark_factory/docs/ui/vision.md:29` — P9: the UI says whether an agent is connected and what it is doing. — In Look the status band is folded (`bevy_dark_factory/crates/bevy_dark_factory/src/shell_view.rs:8-10`), and its agent light shows the self-test, not the Night Shift's work (`bevy_dark_factory/crates/bevy_dark_factory/src/terminal_agent.rs:576-584`).
  A cue in the field of view keeps awareness where a second screen loses it (Baudisch et al. 2002, `10.1145_503376.503423`), and an agent acting with no presence cues lowered people's awareness of it (Pu et al. 2025, `10.1145_3706598.3713357`).
- `bevy_dark_factory/crates/bevy_dark_factory/src/shell_view.rs:558-561` — the owner's Look: everything hidden except the Art control. — The look chip already survives Look (`bevy_dark_factory/crates/bevy_dark_factory/src/follow.rs:555-627`), and the evidence above says a person in Look still needs one cue for an ask or a refusal; I3 proposes the smallest such cue for the owner to decide.
- `bevy_dark_factory/docs/ui/vision.md:31` — P11: a target is at least 24 px in compact density. — The cost of a small target is set by its smaller side (MacKenzie and Buxton 1992, `10.1145_142750.142794`) and by its angle at the eye, not its pixels (Song et al. 2012, `10.1080_10447318.2011.618096`); WCAG passes a smaller target with enough spacing (`0bc2230aa56987d4f2ad05e2786068a2`).
  The owner's own divider is 12 px (`bevy_dark_factory/crates/bevy_dark_factory/src/style/editor.yaml:105`), so the rule already has an unstated exception.
- `bevy_gooey/docs/guide/skins.md:50` — compact density caps the least target at 24 px, called WCAG 2.2 SC 2.5.8's own floor. — In WCAG, 24 px is the size that needs no spacing check, not a floor; smaller targets pass with spacing or when essential (`0bc2230aa56987d4f2ad05e2786068a2`).
- `bevy_dark_factory/crates/bevy_dark_factory/src/settings.rs:914-919` — a project's layout replaces the person's whole. — The adaptable menu beat the adaptive ones, three in four users found the adaptive split menu confusing once selection frequencies changed, and machine-initiated changes seem to trouble users (Park et al. 2007, `10.1016_j.ergon.2007.04.006`; Shneiderman 2003, `10.1145_957205.957206`); people prefer interfaces they adapt themselves, by the studies one systems paper cites (Stuerzlinger et al. 2006, `10.1145_1166253.1166301`).
- `bevy_dark_factory/docs/ui/vision.md:282` — docking, inspectors and settings rest on industry guidance only, with no indexed papers. — Partly out of date: this research reads ORC layout (`10.1145_3290605.3300643`), multi-layer and personal interfaces (`10.1145_957205.957206`, `10.1145_503376.503406`) and constant information density (`10.1145_948496.948505`).
- `.github/docs/EDITOR-DESIGN.md:12` — the note card is non-modal and Zen keeps it. — Supported, not contradicted: it is the one adopted rule that already lets a transient card outlive Look.

## Alternatives and what would decide them

- **Hold the ask (I1) or move the modal's Yes off `Y`.** Moving the key removes the mis-press but not the interruption cost the breakpoint studies measured; counting how often a hand-back arrives mid-gesture in recorded sessions decides whether the hold earns its code.
- **A spacing audit (I2) or a flat 24 px floor with named exceptions.** The first run's failure count decides: if only the divider fails, a flat floor with one exception is simpler.
- **The look chip as the cue (I3) or a mark on the Art control.** The owner's call; the chip is already on screen in Look and the Art control is the owner's own, so the chip costs no new survivor.
- **A second share (I4) or a redefined Art label.** The label is pinned by a test and by the owner's decision; a second number lets the sweep compare both before anyone changes the label.
- **The person's layout over the project's (I5) or the reverse.** Whether any game repository commits a team layout decides it; if none does, the person's should win.
- **A capture test (I6) or a skin rule that every floating chip draws an opaque backing.** If every overlay stays opaque, the skin rule is enough; the test earns its place the day a translucent overlay is proposed.
- **A watermark per person (I7) or per repository.** Per person is right for two people on one repository; per repository would let the Night Shift read what the person has seen, which I1 keeps off MCP.
- **A dwell card (I8) or only the target marker on the unlocked piece.** The marker is cheaper; a timed task of turning the second of three stacked pieces in Look decides whether the card's words add anything.

## Method and limits

- Tier: --exhaustive (cap of 60 acquired DOIs, six lenses, five to ten recommended ideas).
- Checkpoint A (lenses and questions) and Checkpoint B (sources) were answered by the owner: keep all paywalled papers for SciDB, cut nothing, web plan as drafted.
- Deviation: the 60 `acquire` and SciDB fetches were made before Checkpoint B was asked, not after; the owner's answer kept every one.
- Checkpoint C (synthesis) was answered by the owner: accept, no notes.
- Checkpoint D (ideas), the owner's answer verbatim: selected I1, I2, I3, I4, I5, I6, I7; annotations: none.
- Review after Checkpoint D: claims, idea mechanisms and guidance lines were re-checked in several passes against each source's full text, not only the quoted line; claims that said more than the source were narrowed, two were reversed (compound against simple marks; removing the HUD raised experts' immersion rather than lowering it), and this file's git history lists each change; the last pass still found a reversal, so errors may remain, and the owner's Checkpoint C and D answers predate these corrections.
- Innovation: six lens agents wrote 23 raw ideas, merged into 14; one critic read every premise at origin/main; two prior-art searchers read 111 distinct vendor, forum and tool pages in the `web` store, most captured for this step, which are cited in Ideas and not counted in Sources.
- Corpus: two rounds of `discover` queries to the paper providers (39 queries listing 447 candidates, then 23 queries listing 262 new ones), plus `recall` over the academic, web and syntheses stores.
- Failures: CORE refused every request (API key required); Semantic Scholar was rate-limited and then its circuit breaker opened; the citation-graph walk failed for six seeds because the local OpenAlex corpus had no work for those DOIs; the batch screening helper failed with HTTP 401, so screening was done by reading titles and abstracts; six DOIs could not be obtained (listed in Sources); `cite` refused a few quotes, which were shortened or dropped.
- Acquisitions: 60, all converted and read in close reading by eleven readers, each writing notes whose quotes passed `cite`.
- Stop reason: cap of 60 acquisitions reached; the search was not saturated, since the second round still listed 262 new candidates.
- Web: 26 vendor pages, 17 standards and guideline pages, four talk transcripts and two forum threads captured to the `web` store; two Hacker News threads and two patent families read in place and labelled reported.
- Code: Blender, Godot, bevy_editor_prototypes, Fyrox and egui at pinned commits; bevy_dark_factory at origin/main `2ae918ea`, read through `git show` and run from a detached worktree for the stills, leaving the loop's clone untouched.
- Limits: only one study measures a game editor's usability (Unity, seven developers); most evidence comes from lab studies of menus, pointing and maps, not editors; no source measures an agent working in the same 3D scene as the person.

## Decision (2026-11-30)

- The owner adopted I1 to I7, as selected at Checkpoint D, in the session that planned the NS series. I8, I9 and I10 are not adopted.
- The owner's answers to the open questions: the amendment of P2 for anchored cards; the person's layout over the project's; badges on `K`, with P4's wording fixed; the hand-back's Undo off `Y`; the net art share kept.
- Adopted, as rows of the series [#730](https://github.com/dark-incorporated/bevy_dark_factory/issues/730):

  | Idea | Row |
  |---|---|
  | I1 | [#720](https://github.com/dark-incorporated/bevy_dark_factory/issues/720) (the hand-back waits for the gesture) and [#719](https://github.com/dark-incorporated/bevy_dark_factory/issues/719) (`Y` answers nothing on a hand-back) |
  | I2 | [#726](https://github.com/dark-incorporated/bevy_dark_factory/issues/726) (the target audit) |
  | I3 | [#723](https://github.com/dark-incorporated/bevy_dark_factory/issues/723) (one cue in Look) |
  | I4 | [#727](https://github.com/dark-incorporated/bevy_dark_factory/issues/727) (the net art share and the window sweep) |
  | I5 | [#729](https://github.com/dark-incorporated/bevy_dark_factory/issues/729) (arrangements) |
  | I6 | [#728](https://github.com/dark-incorporated/bevy_dark_factory/issues/728) (legible chips) |
  | I7 | [#724](https://github.com/dark-incorporated/bevy_dark_factory/issues/724) (since you looked) |
  | guidance | [#718](https://github.com/dark-incorporated/bevy_dark_factory/issues/718) (P4 and the research gap) and [bevy_gooey#131](https://github.com/dark-incorporated/bevy_gooey/issues/131) (shortcuts.md and skins.md) |

- The agent-side rows [#721](https://github.com/dark-incorporated/bevy_dark_factory/issues/721) (the pause in `blueprint_state`), [#722](https://github.com/dark-incorporated/bevy_dark_factory/issues/722) (the compact operation index) and [#725](https://github.com/dark-incorporated/bevy_dark_factory/issues/725) (operations by target kind), and [#703](https://github.com/dark-incorporated/bevy_dark_factory/issues/703) to [#716](https://github.com/dark-incorporated/bevy_dark_factory/issues/716), are worked in the series [#730](https://github.com/dark-incorporated/bevy_dark_factory/issues/730).
- The rules these issues make true: [`EDITOR-DESIGN.md`](../EDITOR-DESIGN.md).

## Decision (2026-12-01)

- Checkpoint 1 of `/dark-inc-feature-backlog` (which ideas to adopt): the owner adopted I8, I9 and I10, which the 2026-11-30 decision had left out, in the decision form of the session that planned the UX series. The 2026-11-30 decision stands for I1 to I7.
- Adopted, as rows of the UX series [#736](https://github.com/dark-incorporated/bevy_dark_factory/issues/736):

  | Idea | Row |
  |---|---|
  | I8 | [#740](https://github.com/dark-incorporated/bevy_dark_factory/issues/740) (a dwell card at the piece) |
  | I9 | [#741](https://github.com/dark-incorporated/bevy_dark_factory/issues/741) (reveal latency in milliseconds) |
  | I10 | [#742](https://github.com/dark-incorporated/bevy_dark_factory/issues/742) (a view the Night Shift changed is a lease) |

- The owner also answered the two questions the first audit left open. The skin's control height becomes 24 px and every `decided: first audit 2026-11-30` row of the allow-list is deleted ([#731](https://github.com/dark-incorporated/bevy_dark_factory/issues/731)); the docks' room at 1024 x 640 is worked in [#733](https://github.com/dark-incorporated/bevy_dark_factory/issues/733).
- The rules these issues make true: [`EDITOR-DESIGN.md`](../EDITOR-DESIGN.md).

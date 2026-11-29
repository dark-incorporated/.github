# Diminutive chrome in the Dark Factory: how small and how hidden the editor's interface can be

Written 2026-11-29 at .github commit c36ec3979cdc158fbfc5e8011824a6ba38c7ee70. **Status: findings and proposals, not a decision.** Adopted through /dark-inc-feature-backlog.
Tier: --exhaustive.
Seed: none.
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
| Godot distraction-free mode, `EditorNode` (Godot Engine contributors) | code | https://github.com/godotengine/godot/blob/7c97c297793ce4711679491d34693a5719a79ebe/editor/editor_node.cpp#L7046-L7085 | read | RQ1: exactly what a shipped distraction-free mode hides, and what it keeps, remembers and costs. |
| Design Paradigms, Bevy editor design book (Bevy editor working group) | code | https://github.com/bevyengine/bevy_editor_prototypes/blob/55723a3e74fc43af0ffbf8b62ca5dcf4b81385fe/design-book/src/design-paradigms.md#L1-L48 | read | RQ1, RQ3, RQ5: a sibling Bevy editor's stated paradigms: non-overlapping panes, redundancy, non-modal, workspaces. |
| Bevy editor prototypes: toolbar, pane, menu, footer, palette crates (Bevy contributors) | code | https://github.com/bevyengine/bevy_editor_prototypes/blob/55723a3e74fc43af0ffbf8b62ca5dcf4b81385fe/bevy_widgets/bevy_toolbar/src/lib.rs#L104-L156 | read | RQ1, RQ2: concrete chrome heights and control sizes in a Bevy-UI editor prototype. |
| Fyrox editor scene viewer and docking layout (Fyrox contributors) | code | https://github.com/FyroxEngine/Fyrox/blob/9ac2608962a78d4088e70e6cacf0bb592283c4d5/editor/src/scene_viewer/mod.rs#L298-L510 | read | RQ1, RQ2: a Rust editor's viewport toolbar sizes, in-viewport overlay, and default docking split. |
| egui `Spacing`, `Interaction` and scroll defaults (Emil Ernerfeldt and contributors) | code | https://github.com/emilk/egui/blob/de7af55b36227f87e307b4cae521d4056fbcaef6/crates/egui/src/style.rs#L1702-L1725 | read | RQ2, RQ5: the default sizes of an immediate-mode GUI that Bevy editors commonly embed, with explicit minimum-target doc. |
| Principles of Mixed-Initiative User Interfaces (Horvitz 1999) | paper | `10.1145_302979.303030` | read | RQ4, RQ3: when an agent should act, ask or stay quiet; attention-aware timing; a quiet always-present indicator with a hover summary. |
| Balancing Awareness and Interruption: Investigation of… (Horvitz, Apacible and Subramani 2005) | paper | `10.1007_11527886_59` | read | RQ4: how long a non-urgent agent message can wait for the person to reach a break; numbers for bounded deferral. |
| Need Help? Designing Proactive AI Assistants for Programming (Chen, Zhu, Zhao, Mozannar, Sontag and Talwalkar 2025) | paper | `10.1145_3706598.3714002` | read | RQ4: measured effect of how often and when an agent volunteers suggestions; collapsed one-line summaries. |
| Assistance or Disruption? Exploring and Evaluating the Design and… (Pu, Lazaro, Arawjo, Xia, Xiao, Grossman and Chen 2025) | paper | `10.1145_3706598.3713357` | read | RQ4, RQ1: which moments to interrupt at, what agent presence cues cost and buy, and salience matched to significance. |
| Agent Transparency, Situation Awareness, Mental Workload, and… (van de Merwe, Mallam and Nazir 2024) | paper (review) | `10.1177_00187208221077804` | read | RQ4: how much to show of what an agent is doing and why; where the transparency information should live. |
| Do It For Me vs. Do It With Me: Investigating User Perceptions of… (Khurana, Su, Wang and Chilana 2025) | paper | `10.1145_3706598.3713431` | read | RQ4, RQ5: how much an agent should do unasked in a feature-rich tool; cost of undoing wrong automation. |
| Direct manipulation vs. interface agents (Shneiderman and Maes 1997) | talk (transcript) | `10.1145_267505.267514` | read | RQ4: the foundational argument on understanding, control and showing an agent's work. |
| Promoting Hotkey Use through Rehearsal with ExposeHK (Malacria, Bailly, Harrison, Cockburn, Gutwin 2013) | paper | `10.1145_2470654.2470735` | read | RQ3, RQ5: holding a modifier overlays each control's own hotkey; speeds hotkey adoption without cluttering the chrome. |
| Using Strokes as Command Shortcuts: Cognitive Benefits and Toolkit… (Appert and Zhai 2009) | paper | `10.1145_1518701.1519052` | read | RQ3, RQ5: stroke shortcuts vs keyboard shortcuts for learning and recall; the cost is that strokes are not self-revealing. |
| Augmenting Scientific Papers with Just-in-Time, Position-Sensitive… (Fok, Kim, Head, Hearst et al. 2021) | paper | `10.1145_3411764.3445648` | read | RQ3, RQ4: compact on-demand tooltips placed where the eye already is, with a visible cue that something is clickable. |
| Fortunettes: Feedforward about the Future State of GUI Widgets (Coppers, Luyten, Vanacken, Navarre, Palanque, Gris 2019) | paper | `10.1145_3331162` | read | RQ3, RQ4, RQ5: on-demand preview of what a control will change, shown only for affected widgets and only on intent. |
| Supporting Novice to Expert Transitions in User Interfaces (Cockburn, Gutwin, Scarr, Malacria 2014) | paper (review) | `10.1145_2659796` | read | RQ5, RQ3: why novices stall, how to reveal, guide and rehearse expert methods, and what adaptive layers cost. |
| Visual Menu Techniques (Bailly, Lecolinet, Nigay 2017) | paper (review) | `10.1145_3002171` | read | RQ3, RQ5: taxonomy and trade-offs of on-demand menus, marking and pie menus, and how menus hand over to shortcuts. |
| Expanding Targets in Virtual Reality Environments: A Fitts' Law Study (Shi, Wei, Li, Yu and Liang 2023) | paper | `10.48550_arXiv.2308.12515` | read | RQ2, RQ3: a target that grows near the cursor is hit faster, so a small resting size is cheap. |
| DynaSpot: Speed-Dependent Area Cursor (Chapuis, Labrune and Pietriga 2009) | paper | `10.1145_1518701.1518911` | read | RQ2, RQ3: a cursor-side technique that makes tiny targets cheap without drawing anything bigger or adding a mode. |
| Understanding performance in touch selections: Tap, drag and… (Cockburn, Ahlström and Gutwin 2012) | paper | `10.1016_j.ijhcs.2011.11.002` | read | RQ2, RQ3: the physical floor for a finger target (5 mm), and pie-menu timing as the number of items grows. |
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
| Targeting, Windows apps (Microsoft) | web docs | `ccd1aac3d0964474d981946716d4bf35` | read | RQ2: 7.5 mm / 40 px touch target; larger for frequent and consequential targets. |
| Touch interactions, Windows apps (Microsoft) | web docs | `21550f3d5db16779643316f39cf472d6` | read | RQ2: a 40 x 40 epx touchable minimum and 44 x 44 epx with 4 epx gap for touch-optimised UI. |
| Layout, Fluent 2 (Microsoft) | web docs | `78ab9a762ff7f3eeb663842a9df0bc5c` | read | RQ1, RQ2, RQ5: spacing sets perceived importance; dense information disorients; adjust spacing within components by device scale. |
| Breakpoints, Material Design 3 (Google) | web docs | `dfb8967dd0001cd7dbae5321eb2cadf0` | read | RQ5: window-size classes; mobile-oriented; nothing here bears on a desktop editor. |
| User Interface: 2.8 and beyond (William Reynish 2018) | talk (transcript) | `d6779943cebb4786535ffa2cb42c5c16` | read | RQ1, RQ3, RQ5: Blender 2.8's subdued chrome, popovers, pie menus, context-sensitive status bar; stripped task-specific variants. |
| UX Details in Game Development Tools (Robin-Yann Storm 2018) | talk (transcript) | `eeba4fcbcc192cc20f027885b5c4037e` | read | RQ2, RQ3: a gizmo case study: hard-to-grab axes found by field study, resizable gizmos for 4K, mock before coding. |
| How we redesigned Figma (KC Oh, Ryhan Hassan and Joel Miller 2024) | talk (transcript) | `d19e794cc9d6f6199d0664788b3a1060` | read | RQ1, RQ3, RQ5: Figma UI3 gave canvas space back; contextual cursor-adjacent controls were prototyped and rejected as unpredictable. |
| How to Improve Blender's UI (Andrew Price 2024) | talk (transcript) | `d1318cd4497f89aab66ece47e4b798de` | read | RQ1, RQ3, RQ4: hidden state and accidental shortcuts cost hours; show non-default state, only when wrong. |
| UI3 IS NOT AN IMPROVEMENT! can you not force us to switch PLEASE?!… (Jon Towers and 18 repliers 2025) | forum | `a3bb0abca7c64c31830fcf843d1fa33a` | reported | RQ1, RQ5: what users say when chrome is moved and made less discoverable: forced migration, bottom toolbar, hidden controls. |
| 20 Days until we are forced onto UI3 and no word about being able… (Matthew Atkinson and 3 repliers 2025) | forum | `f98a6703ba777232fac96be2fe2f207b` | reported | RQ1, RQ2: a floating toolbar over the work: distraction and lost room; many experts use shortcuts, not the toolbar. |
| Pie Menus: A 30-Year Retrospective, Hacker News thread (DonHopkins and commenters 2018) | forum | https://news.ycombinator.com/item?id=17098179 | reported | RQ3: the author's claim of about 15 percent faster and fewer errors than linear menus; user objections. |
| Blender 2.80 release, Hacker News thread (commenters 2019) | forum | https://news.ycombinator.com/item?id=20566139 | reported | RQ1, RQ5: users' reactions to a large chrome redesign: it lowered the barrier for some, was still unintuitive to others. |
| Menus with radial and linear portions, US5689667A and family (Kurtenbach, Alias) | patent | https://patents.google.com/patent/US5689667A/en | reported | RQ3: marking and pie menus combined with a linear list; the patents record the problem of long menus. |
| Floating command object and contextual toolbars, US7895531B2 and family (Microsoft) | patent | https://patents.google.com/patent/US7895531B2/en | reported | RQ3: prior art for transient overlays near a selection: floating command bar, fade on pointer leave, a small indicator. |
| Menus, Blender manual (Blender Foundation 2026) | web docs | `ce8ed453bcf2c907ab8822a9e6a6ccc7` | read | RQ3, RQ1: how Blender's pie menu is operated (hold, flick, release) and how a header's menus collapse to buy space. |
| Areas, Blender manual (Blender Foundation 2026) | web docs | `bb2aa3d9631a8afc3b2e5d096851986a` | read | RQ1: two named levels of hiding chrome (Maximize Area, Focus Mode), their chords and what each keeps. |
| Regions, Blender manual (Blender Foundation 2026) | web docs | `abe52834aeb957cad9a3fcf6cb7b5936` | read | RQ1, RQ5: per-region hide, the leftover arrow, region toggle keys and scale-in-place. |
| Interface preferences, Blender manual (Blender Foundation 2026) | web docs | `95b10d309ba391978ff2895bb5069c6d` | read | RQ2, RQ3, RQ5: UI scale, overlapping regions, navigation-gizmo opt-out, border width, pie timing settings. |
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
| EditorSettings (Godot Engine contributors 2026) | web docs | `088f29091b41d45c26648955f4e335bf` | read | RQ1, RQ2: editor display scale (Auto/Custom) and a setting that splits distraction-free state per tab. |
| Radial menus (SideFX 2026) | web docs | `c2e68b764b9e12f334544e5c0c556c25` | read | RQ3: radial menus with hold/tap/drag styles, 8 slots, number-pad selection, scripted dynamic menus. |
| Hide or minimize the UI (Figma 2026) | web docs | `7dce6b7bbaa4f728aa0bc905ebe86470` | read | RQ1, RQ5: two named levels (Minimize UI, Hide UI), their chords, and the context-aware reappearance of the right panel. |
| Making the move to UI3: a guide to Figma's next chapter (Figma blog 2025) | web docs | `c263c05a6be711f309e1c0946a3b3d57` | read | RQ1, RQ2: UI3 moved the toolbar to the bottom to free canvas, made property labels optional, and added Minimize UI. |
| Boost workflows with the Contextual Task Bar (Adobe 2026) | web docs | `d59a1163c29ba4c0647ee070189c2ab4` | read | RQ3: an on-canvas contextual bar whose actions follow the selection. |
| Contextual Task Bar (Adobe 2026) | web docs | `217ee42693582158c811110a7003099c` | read | RQ3, RQ1, RQ5: the bar can be docked, floated, hidden; a drag handle; Hide, Reset and Pin from a three-dot menu. |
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
| User learning and performance with marking menus, CHI '94 abstract (Kurtenbach and Buxton 1994) | paper | `10.1145_259963.260376` | read | RQ3: the marking menu as an on-demand menu with a no-display fast path, and the expert drift from menu to mark. |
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
| The Hotbox: Efficient Access to a Large Number of Menu-items (Kurtenbach, Fitzmaurice, Owen and Baudel 1999) | paper | `10.1145_302979.303047` | read | RQ1, RQ3: a held-key, cursor-centred transparent menu for a 3D editor with about 1,200 commands; users hid their toolbars. |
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

- A separate view costs time even when the pixels are the same, and the cost is the glance between views (measured, two lab studies).
  "In the map task, task completion took 39% longer when subjects used the z+p interface and 27% longer when they used the o+d interface." (Baudisch et al. 2002, `10.1145_503376.503423`)
  "the switching effort between the two views seemed to be the major factor influencing the f+c interface performance advantage over o+d." (Baudisch et al. 2002, `10.1145_503376.503423`)
- A standing second view costs room, and the standard remedy is a toggle the person controls (reasoned, review of lab studies).
  "The real estate issue can often be addressed by offering users control over whether to display the overview." (Cockburn et al. 2009, `10.1145_1456650.1456652`)
- Chrome competes with the artefact, and people want the artefact (reasoned, system papers).
  "In most applications, a control panel competes for screen space with the work area of the application." (Bier et al. 1993, `10.1145_166117.166126`)
  "This quickly becomes a problem, as users often want to maximize the space available for the artifacts they are working on" (Stuerzlinger et al. 2006, `10.1145_1166253.1166301`)
- Experts give up standing chrome when commands stay a key away (measured, survey of 12 in-house users of a 3D package).
  "A more formal survey of 12 of our most experienced in-house users revealed that 5 of them are intensive users, removing all menu bars from their display to gain screen real estate" (Kurtenbach et al. 1999, `10.1145_302979.303047`)
- How big a game's overlay is barely mattered; what it carried did (measured, four experiments with commercial games).
  "The results did not show an effect of HUD size on players’ performance, regardless of their expertise" (Caroux et al. 2023, `10.1080_0144929x.2022.2081609`)
  "Performance and experience were impaired when these elements were removed." (Caroux et al. 2023, `10.1080_0144929x.2022.2081609`)
- Removing every overlay helped experts and not novices (measured, n=24, interaction p=.051).
  "The HUD may initially provide important information to players, but can later act as a barrier to deeper levels of involvement when the player has gained sufficient expertise to continue without it." (Iacovides et al. 2015, `10.1145_2793107.2793120`)
  "The data shows that removing the superimposed interface of Assassin’s Creed does not in and of itself positively affect the respondents’ sense of involvement." (Llanos and Jørgensen 2011, `10.26503_dl.v2011i1.514`)
- Most people live in a small personal layer one click from the full one (measured, six-week field study, n=20).
  "During the four weeks that MSWord Personal was used, 14 out of 19 participants spent 50% or more of their word processing time in their Personal Interface" (McGrenere et al. 2002, `10.1145_503376.503406`)
  "The toggling mechanism had a mean rating of 4.5 out of 5 for its ease of use, indicating that a toggle is an effective way to switch between more than one interface." (McGrenere et al. 2002, `10.1145_503376.503406`)
- Clutter is a real cost but a small one, and spacing matters more than size (measured, lab search tasks).
  "The influence of clutter in the present experiment, though statistically significant, generally accounted for a relatively small amount of the variance in each of the measures of search." (Henderson et al. 2009, `10.1167_9.1.32`)
  "has led to the view that vision is usually limited by object spacing rather than size." (van den Berg et al. 2009, `10.1167_9.4.24`)
- Clutter can be computed from a screenshot, so it can be watched like a regression (reasoned, measures validated on maps and photographs).
  "Clutter is the state in which excess items, or their representation or organization, lead to a degradation of performance at some task." (Rosenholtz et al. 2007, `10.1167_7.2.17`)
- Half-transparent chrome over content costs about as little as opaque chrome; very transparent chrome fails (measured, lab study).
  "In most cases transparency levels of 50% and 0% (opaque) seem to work about equally well, independent of icon type or background." (Harrison et al. 1995, `10.1145_215585.215669`)
  "Given the response time and error rates combined, 90% (highly transparent) palettes seem unusable." (Harrison et al. 1995, `10.1145_215585.215669`)
- Hiding the commands hides them from beginners (reasoned, a game-tools book and a review).
  "the corollary of making novice functionality visible is that expert functions are often suppressed, thus reducing the likelihood that they will be discovered" (Cockburn et al. 2014, `10.1145_2659796`)
- Vendors ship two levels of hiding, each with a visible way back (reported, vendor docs).
  "A hidden region leaves a little arrow sign." (Blender Foundation 2026, `abe52834aeb957cad9a3fcf6cb7b5936`)
  "Once all objects are deselected, the right sidebar minimizes again." (Figma 2026, `7dce6b7bbaa4f728aa0bc905ebe86470`)
  "you can temporarily display hidden panels by hovering near the edge of the application window (Windows) or monitor (macOS)." (Adobe 2026, `e2054894fe203ebfe26a568eefb6dd4c`)
  "Because people can customize the toolbar or hide it, it can’t be the only place that presents a command." (Apple 2026, `86676f5db95715232055f602fbd00b2a`)
- Overlapping chrome is a shipped option in the two largest editors read (reported, vendor docs).
  "This makes regions overlap the viewport." (Blender Foundation 2026, `95b10d309ba391978ff2895bb5069c6d`)
  Unity's Scene view overlays float or dock over the view (`231434f711dd8581d20a06451e81eefd`, `bf8246f355a0b213c99de5f6be3dc166`).
- Godot's distraction-free mode hides the docks only, remembers their split, and is shared across tabs by default (reasoned, code and docs read).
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
- For a wide, short control the smaller side sets the difficulty (measured, lab study).
  "This pragmatic approach has intuitive appeal in that the smaller of the two dimensions seems more indicative of the accuracy demands of the task." (MacKenzie and Buxton 1992, `10.1145_142750.142794`)
- Bigger toolbar buttons were faster, and compact grids beat spread-out ones (measured, 22, 30 and 38 px buttons).
  "They clearly show that the bigger the target stimuli are, the shorter acquisition times are obtained." (Michalski 2012, `10.1016_j.chb.2011.07.010`)
  "As for the layout variable, the efficiency results showed the superiority of more compact arrangements (e.g., squares) over the more dispersed layouts." (Michalski 2012, `10.1016_j.chb.2011.07.010`)
- A control can be drawn small and hit large (measured, several lab studies).
  "The overall mean movement times were 1.250 seconds for the point cursor and 0.879 seconds for the bubble cursor." (Grossman and Balakrishnan 2005, `10.1145_1054972.1055012`)
  "DynaSpot provides an average speed-up of 18% over a conventional point cursor" (Chapuis et al. 2009, `10.1145_1518701.1518911`)
  "For example, an icon may appear to be 24 x 24dp, but the padding surrounding it comprises the full 48 x 48dp touch target." (Google 2026, `93068ee45e4d13413160ebe02efb18f9`)
- These tricks weaken where targets crowd (reasoned, review).
  "In particular, those techniques that attempt to facilitate pointing by increasing W do not scale well to selection from multiple targets." (Balakrishnan 2004, `10.1016_j.ijhcs.2004.09.002`)
  "The presence of a potential target on the path of a pointing movement increases the distance to the real target, thus reducing the benefit of semantic pointing." (Blanch et al. 2004, `10.1145_985692.985758`)
- Labels set a floor that icons do not (reasoned, lab system and guideline).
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
- Small text needs contrast and weight (reasoned, guideline and review).
  "If you use a custom font with a thin weight, aim for larger than the recommended sizes to increase legibility." (Apple 2026, `fd378311ca9d79236d2ddad30a8d72ad`)
  "The lower the contrast, the larger the font-size needs to be." (Cauz et al. 2024, `10.1007_s10055-024-00949-6`)
- Shipped editors sit between 18 and 26 px per control (measured from code): egui's interact height is 20 px, Blender's widget unit is 20 px at scale 1, the Bevy prototypes draw 18 px buttons and Fyrox 26 px icon buttons (pinned rows in Sources).
- Handles in the viewport are hard to grab and grew bigger in practice (reported, talk).
  "It can be hard to grab the correct gizmo axis" (Storm 2018, `eeba4fcbcc192cc20f027885b5c4037e`)
- A rarely wanted, harmful target may be small on purpose (reasoned, game-tools book).
  "By comparison, the close button for a sequence is only a few pixels across, making it difficult to click by accident." (Lightbown 2015, `lightbown_designing_ux_of_game_dev_tools_2015`)

### RQ3 On demand

- Menus that appear on demand cost no standing room (reasoned, review and lab system).
  "Menus do not require permanent screen space because they appear on demand and are closed immediately after the selection of an item." (Bailly et al. 2017, `10.1145_3002171`)
  "A user is not delayed by the display of the menu, and a mark obscures very little of the screen." (Kurtenbach and Buxton 1994, `10.1145_191666.191759`)
- A learnt mark is several times faster than the same menu, and people drift to marks with use (measured, field study).
  "Selection time, for both users, was substantially faster when drawing a mark than when using the menu." (Kurtenbach and Buxton 1994, `10.1145_191666.191759`)
  "The ability to switch back and forth between menus and marks is important." (Kurtenbach and Buxton 1994, `10.1145_191666.191759`)
- Radial menus have a size limit, and many people never learn the fast path (measured and reviewed).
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
- Invisible gesture widgets keep the eyes on the work, at the price of more misses (measured, lab study).
  "Overall movement times were 2.19s for Icon, and 1.76s for Hover Widget." (Grossman et al. 2006, `10.1145_1124772.1124898`)
  "The data shows that users have the ability to maintain their focus of attention on the grid while activating the Hover Widget, while selecting the icon causes divided attention." (Grossman et al. 2006, `10.1145_1124772.1124898`)
  "The error rate was 5.6% with the Hover Widgets, and 1.3% with the icon." (Grossman et al. 2006, `10.1145_1124772.1124898`)
- A tooltip that grows into help raised task completion sevenfold (measured, lab study with novices).
  "with completion rates of 10% for Help and 70% for ToolClip" (Grossman and Fitzmaurice 2010, `10.1145_1753326.1753552`)
  "Just like traditional tooltips, ToolClips fade in when the cursor dwells over an associated visual user interface component for 400ms, providing a low transaction cost." (Grossman and Fitzmaurice 2010, `10.1145_1753326.1753552`)
- Transient help must not cover the work it explains (reasoned and observed).
  "A contextual help system should not persistently occlude the user's working data, as users may want to visually compare provided examples to their own work [20]." (Grossman and Fitzmaurice 2010, `10.1145_1753326.1753552`)
  "Readers reported that these tooltips occluded text that they wished to see (T4, T6, E7) without providing much value beyond the first definition (T1, T4-6)." (Fok et al. 2021, `10.1145_3411764.3445648`)
- Showing what a control will change, only where it will change, cuts clicks (measured, lab study).
  "In our evaluation, we found that users require less clicks to achieve tasks and are more confident about their actions when feedforward information was available." (Coppers et al. 2019, `10.1145_3331162`)
- Contextual commands are near the work but hard to discover (reasoned).
  "Contextual menus have a small spatial offset and are therefore more efficient than toolbars and menu bars." (Beaudouin-Lafon 2000, `10.1145_332040.332473`)
  "Because contextual menus are not always visible, they are difficult to discover for beginners." (Lightbown 2015, `lightbown_designing_ux_of_game_dev_tools_2015`)
- Figma prototyped controls that follow the cursor and dropped them as unpredictable (reported, talk).
  "we've tried to keep things in the same place as much as possible to avoid breaking your muscle memory" (Oh et al. 2024, `d19e794cc9d6f6199d0664788b3a1060`)
- A pie flick can toggle hidden state by accident (reported, talk).
  "if you just hold period key brings up the pi menu and then if you just accidentally flick to the top right it'll just turn it on" (Price 2024, `d1318cd4497f89aab66ece47e4b798de`)
- Contextual bars and radial menus ship in Adobe and Houdini (reported, vendor docs).
  "It dynamically updates to show the most relevant actions directly on the canvas, helping you complete common workflows faster without navigating multiple panels." (Adobe 2026, `d59a1163c29ba4c0647ee070189c2ab4`)
  "Radial menus appear at the mouse pointer, feature large hit targets, and put all options equidistant from the pointer, requiring less mouse movement." (SideFX 2026, `c2e68b764b9e12f334544e5c0c556c25`)

### RQ4 The Night Shift at a glance

- A cue inside the field of view is seen while working; a cue on a separate surface is missed (measured, lab study).
  "The two-monitor setup provided much less support for peripheral vision and which led to a 254% higher collision rate." (Baudisch et al. 2002, `10.1145_503376.503423`)
- Motion is the expensive part of a peripheral display (measured, three experiments).
  "Taken together, these results demonstrate that motion of a scrolling display dominates performance on concurrent tasks." (Maglio and Campbell 2000, `10.1145_332040.332438`)
  "Motion or animation (when used) should not be continuous." (Maglio and Campbell 2000, `10.1145_332040.332438`)
- Show what is relevant to the task in a form that is read at a glance (measured, lab study).
  "Results show that task-relevant information gives the most benefit and that task-relevant information plus change detection adds slightly more benefit." (Matthews 2006, `10.1145_1142405.1142457`)
- Interrupting at random costs time and errors; waiting for a break pays (measured, lab studies).
  "interrupting tasks at random moments can cause users to take up to 30% longer to resume the tasks, commit up to twice the errors" (Iqbal and Bailey 2006, `10.1145_1124772.1124882`)
  "Results showed that scheduling notifications at breakpoints reduces frustration and reaction time relative to delivering them immediately." (Iqbal and Bailey 2008, `10.1145_1357054.1357070`)
  "For Scheduled notifications that were delivered, the mean deferral time (the time from when they were generated to when they were delivered) was 88.6s (S.D. 139.3s)." (Iqbal and Bailey 2008, `10.1145_1357054.1357070`)
  "The mean duration of the busy sessions was found to be 43.12 seconds with a standard deviation of 51.79 seconds." (Horvitz et al. 2005, `10.1007_11527886_59`)
- Relevance decides how long a message may wait (measured, lab study).
  "The key implication of these results is that notifications deemed relevant to the ongoing activity should be scheduled at Medium or Fine, while notifications of general interest should be scheduled at Coarse." (Iqbal and Bailey 2008, `10.1145_1357054.1357070`)
- An agent should model attention and defer what can wait (reasoned, principles).
  "Agents should employ models of the attention of users and consider the costs and benefits of deferring action to a time when action will be less distracting." (Horvitz 1999, `10.1145_302979.303030`)
- Proactive AI help divides people, and timing decides it (measured, lab studies).
  "less than half of participants (47%) in the Persistent Suggest proactive condition preferred having the proactive assistant." (Chen et al. 2025, `10.1145_3706598.3714002`)
  "participants reported that the salience of the AI presence should match the significance of the action" (Pu et al. 2025, `10.1145_3706598.3713357`)
- Showing what the agent does helps awareness without adding load, but text adds reading (measured, systematic review).
  "Our data suggests a promising effect of automation transparency on Situation Awareness and operator performance, without the cost of added mental workload" (van de Merwe et al. 2024, `10.1177_00187208221077804`)
  "The authors concluded that an increase in the amount of text led to additional reading load" (van de Merwe et al. 2024, `10.1177_00187208221077804`)
- Awareness belongs at the object, where the work is (reasoned, framework).
  "Of these divisions, the approach that holds perhaps the most promise for natural and effective awareness support is the situated-literal approach." (Gutwin and Greenberg 2002, `10.1023_a:1021271517844`)
  "Without workspace awareness information, people will miss opportunities to collaborate, and will often interrupt the other person inappropriately." (Gutwin and Greenberg 2002, `10.1023_a:1021271517844`)
- People must never feel out of control of an agent (reasoned, debate).
  "users must be able to turn over control of tasks to agents but users must never feel out of control" (Shneiderman and Maes 1997, `10.1145_267505.267514`)
- Screen room is the limit for background awareness, and salient cues are spent sparingly (reasoned, system paper).
  "Limited screen real estate makes it impossible to maintain an awareness of background activities." (MacIntyre et al. 2001, `10.1145_502348.502355`)
  "As faces are extremely salient visual cues, our intention is to use them sparingly." (MacIntyre et al. 2001, `10.1145_502348.502355`)
- An abrupt onset draws the eye without a banner (reasoned from cited work, measured in menus).
  "the attention-capturing behavior of abrupt onset can occur below the threshold of subjective awareness [13], suggesting that abrupt onset can be used unobtrusively." (Findlater et al. 2009, `10.1145_1518701.1518956`)
- Doing too much unasked drives people away (measured, lab study).
  "These challenges led some participants (6/20) to abandon AutoCopilot entirely." (Khurana et al. 2025, `10.1145_3706598.3713431`)

### RQ5 Adapting

- People prefer to control the change; changes the machine starts trouble them (reasoned and measured).
  "machine initiated changes to user interface features seem to be troubling to users." (Shneiderman 2003, `10.1145_957205.957206`)
  "The results showed that the adaptable menu was the best in terms of both performance and satisfaction." (Park et al. 2007, `10.1016_j.ergon.2007.04.006`)
  "three-fourths of the subjects (75%) complained that it was confusing when the selection frequency changed" (Park et al. 2007, `10.1016_j.ergon.2007.04.006`)
- Yet people rarely customise (reported in a review; measured in a field study).
  "Furthermore, even when given the opportunity, people do not customize [50,63,65], and even more rarely re-customize as their work habits change [52]." (Gajos et al. 2010, `10.1016_j.artint.2010.05.005`)
  "in the field study, users never removed functions from their Personal Interfaces and those users who adopted the As You Go strategy often had trouble continuing to customize as the study progressed." (Bunt et al. 2004, `10.1145_964442.964465`)
- People may not notice an adaptation at all (measured, field study).
  "Seven of the 20 participants had to be informed that the short menus were in fact adapting to their personal usage." (McGrenere et al. 2002, `10.1145_503376.503406`)
- Adaptation that moves things fails when habits change, and a wrong guess costs more than no guess (measured).
  "When frequently used items changed in Block 4, the selection time noticeably increased and it became slower than any other menu types regardless of the location of frequent items." (Park et al. 2007, `10.1016_j.ergon.2007.04.006`)
  "In row 5, we observe that users are also significantly faster (W(22)=4.17, p=.0003) in Control condition (μ=3.40, σ=1.07) than in Cloud condition with low prediction (P–: μ=5.60, σ=1.65)." (Vanderdonckt et al. 2018, `10.1145_3172944.3172975`)
- Automatic changes cause a performance dip while the person learns them (reasoned, review).
  "automatic adaptations are likely to cause a temporary performance dip (Section 5) due to the need for the user to identify and comprehend the interface adaptation." (Cockburn et al. 2014, `10.1145_2659796`)
- Reduced layers speed learning when they keep the real layout (measured, lab study).
  "First-time and novice users can start at layer 1 and move on to higher layers at any time." (Shneiderman 2003, `10.1145_957205.957206`)
  "Even expert users might appreciate lower layers since frequent operations might be accomplished with fewer steps." (Shneiderman 2003, `10.1145_957205.957206`)
- Experts given a reduced Blender fell back to their shortcuts (measured, lab study).
  "Instead, they accessed tools via keyboard shortcuts or the default Blender interface—the operations they were familiar with." (Liu and Sra 2026, `10.1145_3800645.3813081`)
- Expert methods hidden for beginners slow experts later (reasoned, review).
  "Making an interface method visually salient can improve initial performance. However, long-term performance with advanced methods (e.g., shortcuts) will be impaired if they are removed from the display to raise the prominence of novice methods." (Cockburn et al. 2014, `10.1145_2659796`)
- Window size is the one adaptation shipped by hand, with an order of what goes first (reasoned and reported).
  "Thus, when the window gets smaller, widgets with lower weights disappear before those with higher weights." (Jiang et al. 2019, `10.1145_3290605.3300643`)
  "The size adaptation of the Microsoft Ribbon is not automatic—versions for different window widths were designed by hand." (Gajos et al. 2010, `10.1016_j.artint.2010.05.005`)
- What people say before using a layout misleads (measured).
  "Before the experimental trials more compact layouts were rated lower, which was in contradiction with the objective results." (Michalski 2012, `10.1016_j.chb.2011.07.010`)
- People want more transparency as a layout grows familiar (measured, prototype study).
  "Results from a prototype system suggest that as familiarity with the interactive window layout improved, users preferred corresponding increases in transparency." (Harrison et al. 1995, `10.1145_215585.215669`)
- Game editors look crowded to newcomers, who get used to them (measured, n=7).
  "Novice developers reported that Unity user interface seemed crowded at first sight." (Mercan and Onay Durdu 2017, `10.1109_icaict.2017.8687303`)
- Adaptive interfaces are seldom tested well, and predictability and control are the gaps (reasoned, review of 63 studies).
  "Comparing a personalized system with one where the personalization has been removed is deemed a false comparison." (Van Velsen et al. 2008, `10.1017_s0269888908001379`)
  "The reports we read did not generally assess these usability issues (predictability, controllability, unobtrusiveness, privacy and breadth of experience), as compiled by Jameson (2003, 2006)." (Van Velsen et al. 2008, `10.1017_s0269888908001379`)

## The Dark Factory today

Read at bevy_dark_factory origin/main `2ae918ea` through `git show`, and seen running at the same commit on big (Xvfb, 1280 × 720, map `bedroom`).

- Navigation has two axes: ten fixed workspaces, and a dock tree per workspace (`docs/ui/vision.md:56-62`).
- Docks hold panels; there are no floating windows; Reset layout restores one workspace's default (`docs/ui/vision.md:130-138`).
- The toolbar stands only on Map, World and Kit (`docs/ui/vision.md:92-96`); the workspace strip folds into the chrome bar when a workspace has one panel (`docs/ui/vision.md:98-100`).
- The status bar carries project, map, workspace and selection on the left, and live link, reload, jobs and problems on the right (`docs/ui/vision.md:139-140`).
- The activity bar has one icon per workspace, with badges for problems and waiting wishes (`docs/ui/vision.md:141-156`).
- Zen (`Shift+Cmd+M`) hides the menu bar, chrome bar, toolbar, strip, both docks, terminal, status band and empty-map prompt, with a toast on entry (`crates/bevy_dark_factory/src/shell_view.rs:1-11`).
- Zen is session state, so the editor never opens bare (`crates/bevy_dark_factory/src/shell_view.rs:40`).
- The `Art NN%` control shows the art's share of the window; a click toggles Work and Look, and in Look it floats over the art as the only chrome left (`crates/bevy_dark_factory/src/shell_view.rs:552-590`).
  The owner chose two states, Work and Look, on 2026-11-27 (`crates/bevy_dark_factory/src/shell_view.rs:558-561`).
- Measured in the running editor: **Art 41%** on Map with default docks, **Art 29%** with the terminal open, **Art 100%** in Zen.
- The rules: P2 says regions do not overlap (`docs/ui/vision.md:22`); P4 shows hotkey badges while a key is held (`docs/ui/vision.md:24`); P5 never reorders menus (`docs/ui/vision.md:25`); P8 sends low-priority progress to the status bar (`docs/ui/vision.md:28`); P9 keeps agent work visible (`docs/ui/vision.md:29`); P11 sets a 24 px target floor in compact density (`docs/ui/vision.md:31`).
- Badges are shown while **K** is held, not a modifier as P4 states (status band hint, running editor).
- Compact density is the default skin for tools (`docs/ui/vision.md:184`); settings layer defaults, user and project files with live reload (`docs/ui/vision.md:167-175`).
- Marks in fixed squares are 16 px atlas cells, and the atlas is full at 24 cells (`docs/ui/vision.md:261-272`).
- The editor's own research gap names docking, inspectors and settings UIs as resting on industry guidance only (`docs/ui/vision.md:282`).
- Point-and-note's I1 keeps note pills in Zen, but Zen folds the notes dock, so a note waiting on the person is unseen there ([point-and-note](2026-11-28-point-and-note-agentic-editor-ui.md)).

## Method and limits

- Tier: --exhaustive (cap of 60 acquired DOIs, six lenses, five to ten recommended ideas).
- Checkpoint A (lenses and questions) and Checkpoint B (sources) were answered by the owner: keep all paywalled papers for SciDB, cut nothing, web plan as drafted.
- Deviation: the 60 `acquire` and SciDB fetches were made before Checkpoint B was asked, not after; the owner's answer kept every one.
- Corpus: two rounds of `discover` queries to the paper providers (39 queries listing 447 candidates, then 23 queries listing 262 new ones), plus `recall` over the academic, web and syntheses stores.
- Failures: CORE refused every request (API key required); Semantic Scholar was rate-limited and then its circuit breaker opened; the citation-graph walk failed for six seeds because the local OpenAlex corpus had no work for those DOIs; the batch screening helper failed with HTTP 401, so screening was done by reading titles and abstracts; six DOIs could not be obtained (listed in Sources); `cite` refused a few quotes, which were shortened or dropped.
- Acquisitions: 60, all converted and read in close reading by eleven readers, each writing notes whose quotes passed `cite`.
- Stop reason: cap of 60 acquisitions reached; the search was not saturated, since the second round still listed 262 new candidates.
- Web: 26 vendor pages, 17 standards and guideline pages, four talk transcripts and two forum threads captured to the `web` store; two Hacker News threads and two patent families read in place and labelled reported.
- Code: Blender, Godot, bevy_editor_prototypes, Fyrox and egui at pinned commits; bevy_dark_factory at origin/main `2ae918ea`, read through `git show` and run from a detached worktree for the stills, leaving the loop's clone untouched.
- Limits: only one study measures a game editor's usability (Unity, seven developers); most evidence comes from lab studies of menus, pointing and maps, not editors; no source measures an agent working in the same 3D scene as the person.

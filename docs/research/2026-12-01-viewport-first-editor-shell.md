# A visibly different Dark Factory shell: the art fills the window and the chrome recedes until called

Written 2026-12-01 at .github commit 390e4e6. **Status: findings and proposals, not a decision.** Adopted through /dark-inc-feature-backlog.
Tier: --exhaustive.
Seed: none.
home-still synthesis: store `syntheses`, `76c631ee-what-would-a-visibly-different-dark-factory-shell-be-with-th`.
Guide: [2026-12-01-viewport-first-editor-shell.guide.md](2026-12-01-viewport-first-editor-shell.guide.md).

This run revisits [diminutive chrome, 2026-11-29](2026-11-29-diminutive-ui-design-in-game-editor.md), which asked how small the shell's parts can be and kept the shell; it asks what a different shell would be.
It also reads against [point-and-note, 2026-11-28](2026-11-28-point-and-note-agentic-editor-ui.md) and [undo grouping, 2026-11-28](2026-11-28-undo-grouping-for-agent-edits.md), whose adopted rules the UX series (bevy_dark_factory#736) is building.
Nothing in those documents is edited.

## The question

What would a visibly different Dark Factory shell be, with the art filling the window and the workspaces, docks, menu bar and status band receding until called, a skin and a type scale chosen from evidence, and the person and the Night Shift still seeing each other?

- RQ1 Canvas-first shells in practice: how do Blender, Unreal, Houdini, Unity, Godot, Figma (UI3), Photoshop, Procreate and Fusion or Maya give the canvas the screen? What hides, what stays, how is it summoned, and what do users report or what is measured (discoverability, mode errors, learning, speed)?
- RQ2 The always-visible set: for a person authoring a 3D world, what must always be visible or one action away (mode, selection, undo and save state, the Night Shift's state, time and place)? What does usage evidence say about which commands matter, and what does hiding the rest cost (menu bars, panels, toolbars, adaptive menus)?
- RQ3 Skin, type and density for long sessions over art: dark against light chrome around a bright or dark viewport; contrast, elevation and translucency over images; type scale, minimum sizes, HiDPI and density; legibility of overlays over complex backgrounds.
- RQ4 Seeing each other when chrome recedes: how do multi-user and agentic tools keep presence legible (cursors, selections, attention, intent) at the object, in the periphery and in panels, and what is measured about awareness and interruption? What does a person need to see of an agent working in the same scene?
- RQ5 Changing a shell without losing people: how do large redesigns land, what does evidence say about transition (opt-in, side-by-side, onboarding, user control of layout, change aversion), and what makes a shell read as visibly different yet stay fast?

## Sources

Every row below was read by a subagent that wrote a note with quotes checked by `cite`; the notes are summarised in the next section and every quotation there passed `cite` again at the end.
Papers are `read` unless a note says otherwise; vendor pages, posts and standards are `reported` at most, because they carry their authors' claims and no measurement.
The pages the prior-art searchers captured to the `web` store are cited in the Ideas and are not counted here.

| Source | Kind | Where from | Confidence | Relevance |
|---|---|---|---|---|
| van Dam 1997 | essay | 10.1145/253671.253708 | read | RQ1: chrome is a cost between intent and execution; 3D tasks suffer most from 2D widgets around the scene. |
| Schmidt 2008 | system with user evaluation | 10.1111/j.1467-8659.2008.01127.x | read | RQ1, RQ2: stroke-summoned 3D widgets cost nothing in clutter, but experts were twice as slow on them. |
| Declé 2009 | experiment | 10.1145/1613858.1613899 | read | RQ1, RQ2: a full-screen gesture viewport cost 18% longer completion, but left people less lost and occluded. |
| Seto 2012 | field study | 10.1145/2396636.2396647 | read | RQ1, RQ2: a border-shaped summon was deliberately found by under half the groups; a protruding button reached 97%. |
| Stoppel 2018 | system with user evaluation | 10.1109/pacificvis.2018.00014 | read | RQ1: handles drawn inside the rendered volume avoid dock chrome; participants found them too small to hit. |
| Toups 2019 | review | 10.1145/3336144 | read | RQ1, RQ2: catalogues always-available second surface versus full-screen summon for maps; screen cost unquantified. |
| Mitchell 1989 | experiment | 10.1145/67243.67247 | reported | RQ2: a reordering menu cost only first-exposure time; 81% preferred static order. |
| Findlater 2004 | experiment | 10.1145/985692.985704 | read | RQ2: self-arranged menus matched a static optimum; system-reordered menus stayed 8% slower. |
| Zolaktaf 2015 | model and data | 10.1109/icmla.2015.55 | read | RQ2: 1,098 commands across 897,714 Eclipse users; the paper asserts, never measures, a used fraction. |
| Bailly 2023 | model and data | 10.1145/3505557 | read | RQ2, RQ5: shortcuts are learned from the visible path; model fits 42 people's menu-to-shortcut choices. |
| Du 2025 | model and data | 10.1016/j.aei.2025.103574 | read | RQ2: Vectorworks logs are ~95% undo events; Tool and Menu commands are 28% of retained records. |
| Wilson 1989 | experiment | 10.1177/154193128903302002 | read | RQ3: 0.06 UCS separation gives d′ 2.8 at a glance; 0.03 gives only 1.2. |
| Spenkelink 1996 | experiment | 10.1889/1.1985002 | read | RQ3: hue adds no legibility once luminance contrast exists; ISO 3:1 minimum, about 7:1 optimum. |
| Leykin and Tuceryan 2004 | system with user evaluation | 10.1109/ismar.2004.22 | read | RQ3: a classifier on the background's texture predicted whether text over it was readable, with about 87% accuracy on greyscale labels. |
| Snowden 1998 | experiment | 10.1016/s0042-6989(97)00379-9 | read | RQ3: a high-contrast patterned surround suppresses adjacent contrast within cycles; a flat chrome bar is untested. |
| Ayama 2007 | experiment | 10.1007/s10043-007-0048-7 | read | RQ3: gives 3:1 simple contrast and 35 cd/m² together; a 23′ character is slightly deficient on white. |
| Buchner 2009 | experiment | 10.1080/00140130802641635 | read | RQ3: at equal luminance and contrast, polarity made no difference; only display luminance did. |
| Piepenbrock 2013 | experiment | 10.1080/00140139.2013.790485 | read | RQ3: dark-on-light won for older adults too, but their acuity gain was a quarter the younger size. |
| Merenda 2016 | experiment | 10.1109/percar.2016.7562419 | read | RQ3: interface hue survives three live backgrounds while brightness drifts; only blue, green, yellow named reliably. |
| Dobres 2017 | experiment | 10.1016/j.apergo.2016.11.001 | read | RQ3: white-on-black cost 23–38 ms in near-dark, worst at the smallest type; daylight removed the deficit. |
| Manghisi 2017 | experiment | 10.1162/pres_a_00285 | read | RQ3: legibility over texture is predictable from the background patch alone; contrast was deliberately excluded. |
| Erickson 2021 | experiment | 10.1145/3456874 | read | RQ3: light-on-dark beat black-on-white on an additive see-through display; preference tracked room light. |
| Xie 2021 | experiment | 10.1109/access.2021.3061770 | read | RQ3: eye measures favoured dark mode while people rated and preferred light; night contrast floor 0.725. |
| Beier et al. 2022 | review | 10.1561/1100000089 | read | RQ3: x-height, not point size, sets perceived size; lower light can cost dark-mode legibility. |
| Sawyer et al. 2020 | experiment | 10.1080/00140139.2020.1714748 | read | RQ3: eight typefaces at one cap height differed by about 20 ms at a glance, against a 38% age effect. |
| Huang 2023 | experiment | 10.3390/app13106037 | read | RQ3: clarity flips with surround light: dark background in the dark, light background in bright light. |
| While 2024 | experiment | 10.1109/vis55277.2024.00050 | read | RQ3: each polarity helps comparable numbers of people at both ages; stated preference does not predict performance. |
| Silvennoinen 2016 | experiment | 10.1145/2858036.2858462 | read | RQ5, RQ3: icon function is judged far more unanimously than beauty; icon usability has not improved since XP. |
| Gutwin, Roseman and Greenberg 1996 | experiment | 10.1145/240080.240298 | read | RQ4, RQ2: small corner awareness widgets in a page-layout task; the radar and miniature views were judged worth their screen space, the scrollbar was not. |
| Gutwin and Greenberg 1999 | experiment | 10.1145/329693.329696 | read | RQ4, RQ2: adding a viewport, cursors and live motion made pairs ~25% faster and 38–0 preferred. |
| Alexanderson 2004 | field study | 10.1145/1028014.1028057 | read | RQ4: operators reported known sounds carry status at the edge of attention; nothing visual was measured. |
| Piumsomboon 2019 | experiment | 10.3389/frobt.2019.00005 | read | RQ4: a ray ending on the looked-at object raised mutual gaze; task time did not shorten. |
| Sarrafzadeh 2020 | field study | 10.1145/3434180 | read | RQ4: stage is inferable from activity at 44.8% against 41.8%; writers split 40/40/20 on who infers. |
| Liu 2023 | system with user evaluation | 10.1145/3563657.3596098 | read | RQ4, RQ1: an assistant kept entirely in a side panel was still useful; three felt driven by it. |
| Zhou et al. 2024 | system with user evaluation | 10.1145/3613904.3642812 | read | RQ4: an agent read as legible when it kept a preview of its latest output, restated the request and offered three outcomes. |
| Chan 2024 | article | 10.1145/3630106.3658948 | read | RQ4: names three visibility channels: identifiers, live monitoring and logs, argued to be separable. |
| Masson 2024 | system with user evaluation | 10.1145/3613904.3642462 | read | RQ4, RQ2: pointing at a canvas made people 50% faster with 72% shorter prompts than chat. |
| Molina 2024 | experiment | 10.1016/j.jss.2024.112276 | read | RQ4: small state indicators cost least effort and were read least; authorship scored worst. |
| Zhang 2025 | system with user evaluation | 10.1145/3706598.3713289 | read | RQ4: AI hints and rationales on the shared surface worked, but clutter made people stop using them. |
| Lehmann 2026 | field study | 10.1145/3772318.3790648 | read | RQ4: agent comments anchored to text were accepted far more than agent work started outside the view. |
| Park 2026 | system with user evaluation | 10.1145/3772318.3790793 | read | RQ4, RQ2: cues at the locus of manipulation improved shared mental model; most still reported clutter. |
| Sonderegger 2010 | experiment | 10.1016/j.apergo.2009.09.002 | read | RQ5: identical function, different appearance — the appealing phone was faster, less error-prone, rated better. |
| Altaboli and Lin 2011 | experiment | 10.1155/2011/659758 | read | RQ5, RQ3: balance, unity and sequence raised rated aesthetics on abstract screens; only unity varied on real pages. |
| Cai 2019 | experiment | 10.1145/3359206 | read | RQ5, RQ4: 21 pathologists wanted an agent's global accuracy, failure cases and purpose before trusting predictions. |
| Edwards and Boellstorff 2020 | field study | 10.1177/0163443720968461 | read | RQ5: leaving after a governance change is partial and revocable; interpretive, one platform, no counts. |
| Otten 2020 | experiment | 10.1145/3404983.3409990 | read | RQ5, RQ3: clarity mediates aesthetics to usability, cutting 0.679 to 0.299; orderliness reads as both. |
| Blender manual: 3D Viewport views | vendor documentation | https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/editors/3dview/navigate/views.rst | reported | RQ1, RQ2: Quad View adds panes inside one viewport; orientation duplicated, settings shared, area cost unmeasured. |
| Blender manual: Areas | vendor documentation | https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/interface/window_system/areas.rst | reported | RQ1, RQ2: two escape levels, one keeping the menu and status bar; screen gained never measured. |
| Blender manual: Regions | vendor documentation | https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/interface/window_system/regions.rst | reported | RQ1, RQ2: every region hides by shrinking to nothing and leaves a pressable arrow at its edge. |
| Blender manual: Workspaces | vendor documentation | https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/interface/window_system/workspaces.rst | reported | RQ1, RQ2, RQ5: a workspace is a saved layout that also restores its mode and scene. |
| Blender HIG: Design Paradigms | vendor documentation | https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/features/interface/human_interface_guidelines/paradigms.md | reported | RQ1, RQ2, RQ5: seven stated paradigms, non-overlapping to select-then-operate, each with a reason and no evidence. |
| Godot manual: Customizing the interface | vendor documentation | https://docs.godotengine.org/en/stable/tutorials/editor/customizing_editor.html | reported | RQ1, RQ2, RQ5: named saved layouts over the same dock model, with an undeletable Default. |
| Godot manual: First look at the editor | vendor documentation | https://docs.godotengine.org/en/stable/getting_started/introduction/first_look_at_the_editor.html | reported | RQ1, RQ2: one distraction-free toggle hides docks only, and mode stays visible. |
| Houdini: Interface intro | vendor documentation | https://www.sidefx.com/docs/houdini/start/intro.html | reported | RQ1, RQ2: mode is made redundant in appearance; held Space turns the mouse buttons into view control. |
| Houdini: Desktops and panes | vendor documentation | https://www.sidefx.com/docs/houdini/basics/panes.html | reported | RQ1, RQ2: canvas given the screen at three scopes (pane, divider, desktop) plus per-pane pinning. |
| Procreate handbook: Gestures | vendor documentation | https://help.procreate.com/procreate/handbook/interface-gestures/gestures | reported | RQ1, RQ2: interface slides away on a four-finger tap; undo, redo and clipboard live only on gestures. |
| Unity manual: Overlays | vendor documentation | https://docs.unity3d.com/Manual/overlays.html | reported | RQ1, RQ2: tool surfaces over the canvas are a managed set with presets and a backtick menu. |
| Unreal manual: Viewport controls | vendor documentation | https://dev.epicgames.com/documentation/en-us/unreal-engine/viewport-controls-in-unreal-engine | reported | RQ1, RQ2: immersive full-screen on F11, and transform state drawn in the viewport's own corner. |
| Apple HIG: Layout | vendor documentation | https://developer.apple.com/design/human-interface-guidelines/layout | reported | RQ1, RQ3: layout keyed to available space; progressive disclosure; functionality constant across size classes. |
| Photoshop: Collapse panel icons | vendor documentation | https://helpx.adobe.com/photoshop/desktop/get-started/learn-the-basics/collapse-expand-icons.html | reported | RQ1, RQ2: an icon-only dock is a middle state between full chrome and none. |
| Photoshop: Contextual Task Bar | vendor documentation | https://helpx.adobe.com/photoshop/desktop/get-started/learn-the-basics/boost-workflows-with-the-contextual-task-bar.html | reported | RQ1, RQ2: a shipped floating strip offers next actions from the current selection and tool. |
| Photoshop: Hide or show panels | vendor documentation | https://helpx.adobe.com/photoshop/desktop/get-started/learn-the-basics/hide-show-panels.html | reported | RQ1, RQ2: Tab hides everything, Shift+Tab keeps the two tool-bound strips; the same key restores. |
| Photoshop: workspace overview | vendor documentation | https://helpx.adobe.com/photoshop/using/workspace-basics.html | reported | RQ1, RQ2: names the parts a canvas-first story hides — tool options bar, panels, floating task bar. |
| NN/g: Liquid Glass Is Cracked | article | https://www.nngroup.com/articles/liquid-glass/ | reported | RQ3, RQ4, RQ2: an expert critique says translucent controls over busy content are less legible; nothing measured. |
| Blender HIG: General Patterns | vendor documentation | https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/features/interface/human_interface_guidelines/general_patterns/index.md | reported | RQ3, RQ1: states reading-flow order and when an editor draws a solid or a dotted grid. |
| W3C WAI: Contrast (Minimum) 1.4.3 | standard | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html | reported | RQ3: 4.5:1 for text, 3:1 for large text; no rule for text over an image. |
| W3C WAI: Non-text Contrast 1.4.11 | standard | https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html | reported | RQ3: 3:1 for component boundaries, states and meaningful graphics; a boundary is not always required. |
| Apple HIG: Materials | vendor documentation | https://developer.apple.com/design/human-interface-guidelines/materials | reported | RQ3: translucency over rich content needs a variant chosen per backdrop and a 35% dimming layer. |
| Unreal manual: Multi-User Editing | vendor documentation | https://dev.epicgames.com/documentation/en-us/unreal-engine/multi-user-editing-in-unreal-engine | reported | RQ4: session-level shared editing only; the page says nothing about how presence appears in the viewport. |
| Blender HIG: index | vendor documentation | https://projects.blender.org/blender/blender-developer-docs/raw/branch/main/docs/features/interface/human_interface_guidelines/index.md | reported | RQ5, RQ3: publishes a shared design language with a stated rationale per pattern; unfinished, no numbers. |
| Figma blog: UI3 | vendor blog post | https://www.figma.com/blog/behind-our-redesign-ui3/ | reported | RQ5, RQ3: UI3 reached resizable panels plus a bottom toolbar after testing and reverting extreme minimalism. |
| Linear blog: How we redesigned the Linear UI | vendor blog post | https://linear.app/now/how-we-redesigned-the-linear-ui | reported | RQ5, RQ3: how a shell change was landed (flags, beta, staged rollout); 98 colour variables became three. |
| Linear blog: A calmer interface | vendor blog post | https://linear.app/now/behind-the-latest-design-refresh | reported | RQ5, RQ3: orientation chrome dimmed and shrunk; a good refresh is one people barely notice. |

Acquired, not yet read: none.

Could not obtain, with the reason:
- 10.1145/3340764.3340791, Schlünsen et al. 2019, a VR study of freehand against widgets for 3D manipulation: no open copy; SciDB failed four passes with a transient error.
- 10.1145/3279778.3279780, Prouzeau et al. 2018, awareness techniques between personal and shared workspaces: no open copy; SciDB failed four passes with a transient error.
- 10.1145/2470654.2481281, Reinecke et al. 2013, first impressions of website aesthetics: no open copy; SciDB failed four passes with a transient error.
- 10.1109/vr.2009.4811003, Steptoe et al. 2009, avatar eye gaze in multiparty interaction: no open copy; SciDB failed four passes with a transient error.
- 10.1145/3476510, Fennedy et al. 2022, command selection on touch devices: SciDB returned a page that was not a PDF.
- 10.1080/0144929x.2023.2272747, Kuric et al. 2023, first impressions in five-second testing: not in SciDB (a 2023 paper).
- 10.1145/3481549.3481558, Stoiber et al. 2021, visualization onboarding methods: not in SciDB.
- 10.1145/3544548.3581552, Palmén et al. 2023, font grade in light and dark polarities: not in SciDB.
- 10.1145/3563657.3595977, Lawton et al. 2023, system agency in co-creative drawing: not in SciDB.
- 10.1145/3588015.3588409, Fleischhauer et al. 2023, gaze-based mode switching on tablets: not in SciDB.
- 10.1145/3613904.3642121, Kato et al. 2024, a storyboarding tool with anime professionals: not in SciDB.
- 10.1145/3613904.3642564, Salikutluk et al. 2024, situational autonomy in a shared workspace: not in SciDB.
- 10.11575/prism/31441, Doucette 2010, tool container location: not in SciDB (a thesis).

## What the sources say

Labels: **measured** is a number from a study; **reasoned** is an author's argument; **reported** is a vendor's or a writer's own statement with no measurement.
Every quotation below was checked with `cite` against the document named beside it.
Short names map to rows of the table above.

### RQ1 Canvas-first shells in practice

**Every shell that gives the canvas the screen does so at more than one scope, and the lighter scope keeps something (reported).**
Blender has an area that fills the window "keeping only the editor's menu bar and status bar visible", and a second, deeper level: "This mode gives the maximum possible screen space for the active editor." (Blender manual: Areas, `bb2aa3d9631a8afc3b2e5d096851986a`).
Below both, every region hides alone: "To hide a region, resize it down to nothing." and "A hidden region leaves a little arrow sign." (Blender manual: Regions, `abe52834aeb957cad9a3fcf6cb7b5936`).
Photoshop has two states on one key: "Press Tab to hide all panels, including the Tools panel and Options bar." and "Press Shift + Tab to hide all panels except the Tools panel and Options bar." (Photoshop: Hide or show panels, `e2054894fe203ebfe26a568eefb6dd4c`).
Houdini gives three scopes: a maximize on one pane, arrows on either side of a divider ("Click one of the arrows near the center of the divider") and a whole saved desktop ("Open the Desktop list menu and choose the desktop to switch to") (Houdini: Desktops and panes, `60a735d5f87fa497cea3b320d052cca0`).
Godot has one toggle, and the page says only that "distraction-free mode can be toggled" beside five workspace buttons that stay (Godot manual: First look, `a5939adbb8897e335369e30f18a06c10`).
Procreate's Full Screen "invokes Full Screen mode, where the interface slides away giving you a clean view of your canvas", and "To bring the interface back, four-finger tap again, or tap the Full Screen indicator in the top left corner." (Procreate handbook: Gestures, `6f9c2158e7d38042589fcc0c2f6ccf6e`).
Unreal's immersive mode is "toggle immersive mode, which puts the viewport into full-screen", while "You can see which tool is active and switch to a different one using the options in the top-left corner of the viewport" (Unreal manual: Viewport controls, `46570cc200e103fd82b07d02e322b493`).
These are the vendors' descriptions; none reports a measurement of what the person gained or lost.

**A hover-called shell was tried and rejected by the vendor that tried it hardest (reported).**
Figma's UI3 team: "We explored some radical departures, like a super-minimal UI that only revealed itself on hover." and "These iterations made the work environment too unstable, but inched us closer to our ultimate solution" (Figma blog: UI3, `1be82f183e0adfd0ec946b6d44b40220`).
They also report the method: "We started with extreme changes, stripping away features until they were missed."
Photoshop keeps hover as an option and not as the default: "you can temporarily display hidden panels by hovering near the edge of the application window (Windows) or monitor (macOS)" (Photoshop: Hide or show panels, `e2054894fe203ebfe26a568eefb6dd4c`).
In a public-table study a border-shaped menu was invoked deliberately by under half the groups while a protruding button reached 97%, and "This finding suggests that most people were not initially drawn to the border or buttons" (Seto 2012, `10.1145_2396636.2396647`) (measured, tabletop, not a desktop editor).

**Summoning against persistence is measured three times, never in an editor with its chrome removed (measured).**
Stroke-summoned 3D widgets: "manipulation widgets should only be visible when the user wants to use them, to minimize visual clutter", and "we found that context-sensitivity had discoverability problems similar to those found in gesture interfaces" (Schmidt 2008, `10.1111_j.1467-8659.2008.01127.x`); in the six-person pilot experts were about twice as slow as with Maya's always-drawn widgets, and average users were as fast.
A canvas the person can point at, with a toolbar of reused prompts, "participants used 50% fewer and 72% shorter prompts all while being 50% faster", and "direct manipulation is possible only if the objects of interest are continuously represented and accessible at all times" (Masson 2024, `10.1145_3613904.3642462`).
A planned camera control that animates after a committed stroke was slower and left people less lost: "subjects were faster with the Direct Control than with the Planned Control" and "the subjects preferred using the planned version of the trackball because it limits disorientation" (Declé 2009, `10.1145_1613858.1613899`).
The game-map catalogue measures nothing: "We employ thematic analysis on game cartography interfaces" (Toups 2019, `10.1145_3336144`).
The earlier run found that no source measured an authoring tool with its chrome removed; this run found none either.

**Not answered by any source**: how much art share is enough; what hiding the menu bar costs a 3D author in discoverability or mode errors; whether a hover-called shell is as unstable in a world editor as Figma found it in a vector editor.

### RQ2 The always-visible set

**Mode stays visible in the shells that say what stays (reported).**
Houdini's quick start teaches mode as appearance (a black or white select arrow, an object or component icon) and says "the mouse buttons control the view, and hotkeys change to view-specific functions" (Houdini: Interface intro, `d4f9ca56842ffe13f647c1678d17be2d`).
Godot's five workspace buttons stay while only the docks fold (Godot manual: First look); Unreal draws the tool in the viewport's corner (Unreal manual: Viewport controls); Blender's workspaces restore a mode and a scene: "the current workspace will remember the currently selected scene" (Blender manual: Workspaces, `9fa3870d6680d9a1ac2cae20dc840bc2`).

**Command use is skewed, and frequency is not meaning (measured).**
In one day of logs from 1,000 Vectorworks users, "with UNDO commands constituting nearly 95% of the data", and after filtering Tool and Menu commands are about 28% of what a recommender sees (Du 2025, `10.1016_j.aei.2025.103574`).
The Eclipse study asserts that "the users of feature-rich applications, such as development environments, use only a fraction of the commands available" (Zolaktaf 2015, `10.1109_icmla.2015.55`) and never computes the fraction (reasoned).

**Hiding by the system costs time; hiding by the person does not (measured).**
Self-arranged menus matched a static optimum while system-reordered menus stayed slower: "The static menu was found to be significantly faster than the adaptive menu." and "The majority of subjects preferred the adaptable menu." (Findlater 2004, `10.1145_985692.985704`).
A reordering menu cost only first-exposure time: "subjects still paid an initial time penalty learning to use the dynamic menus", yet "Eighty-one percent of the subjects preferred working with static menus to working with dynamic menus." (Mitchell 1989, `10.1145_67243.67247`).
A shortcut is learned from the menu the person already clicks: "many users, even experienced users do not adopt expert interaction techniques" (Bailly 2023, `10.1145_3505557`); the model never hides the menu.

**Not answered by any source**: which verbs a world author needs without a menu; how long a person takes to find a hidden one in a 3D editor; whether a command palette closes the gap; how visible undo and save state must be.

### RQ3 Skin, type and density

**No polarity is best for everyone, and the effect that appears is luminance (measured).**
"each polarity benefiting comparable proportions of participants" and "perhaps no universal recommendations regarding an “optimal” contrast polarity can be reliably made" (While 2024, `10.1109_vis55277.2024.00050`; 52 younger and 52 older adults, and the abstract's 134 participants matches neither the recruitment nor the analysed pool).
"No positive polarity advantage was observed when overall display luminance of positive and negative polarity displays was equivalent" (Buchner 2009, `10.1080_00140130802641635`); the 2013 follow-up found "A positive polarity advantage was found for both age groups" (Piepenbrock 2013, `10.1080_00140139.2013.790485`) while its ambient light differed about thirtyfold between conditions.
Under glance-like reading "the combination of dark ambient conditions and negative polarity displays proves to be significantly less legible than positive polarity under the same lighting conditions", "especially pronounced at the smaller 3 mm size" (Dobres 2017, `10.1016_j.apergo.2016.11.001`).
Clarity flips with the surround: "combinations with a black background can provide better visual clarity than those with a white one under dark surround conditions" and "the use of a higher background luminance is recommended to enhance visual clarity in an extremely bright environment" (Huang 2023, `10.3390_app13106037`).
At night in a dim room, "the dark mode resulted in less visual fatigue" while "the visual fatigue scale in the light mode was significantly lower than that in the dark mode" (Xie 2021, `10.1109_access.2021.3061770`): the eye measures and the person's rating disagree.

**Luminance contrast carries legibility; hue does not (measured).**
"Chromaticity contrast cannot improve legibility if an acceptable level of luminance contrast is present" (Spenkelink 1996, `10.1889_1.1985002`).
"contrast and the size of characters contribute to legibility in a complementary fashion", and "A text of 15 and 12 pt characters on a black background did not satisfy the criteria and thus showed poor performance" (Ayama 2007, `10.1007_s10043-007-0048-7`; four observers, a CRT of at most 82 cd/m2).
The perceived size of a font "is dictated by its x-height" (Beier 2022, `10.1561_1100000089`); eight typefaces at one cap height differed by "within 20.3 ms of each other on average" while "Legibility thresholds averaged 95 ms at age 35, compared to 132 ms at age 75, an increase of 38%" (Sawyer 2020, `10.1080_00140139.2020.1714748`).

**Over a textured background legibility can be predicted from the background, and no source tests a chip over a live 3D render (measured).**
"it is possible to predict legibility, just analyzing the background" (Manghisi 2017, `10.1162_pres_a_00285`), with contrast deliberately floored, and "background variations only affect readability when the text contrast is low" (Leykin 2004, `10.1109_ismar.2004.22`).
"Our results showed no significant differences in response time across backgrounds" while text error rates differed between backgrounds (Merenda 2016, `10.1109_percar.2016.7562419`).
A patterned surround suppresses contrast next to it (Snowden 1998, `10.1016_s0042-6989(97)00379-9`, a 12-degree patterned ring); a flat chrome frame beside an image was not tested.

**Standards and vendor guidance (reported).**
"a contrast ratio of at least 4.5:1" for text and "Ensure meaningful visual cues achieve 3:1 against the background." for controls (WCAG 1.4.3 `542fdaa365c1b45cb9925c757944df3c`, 1.4.11 `e76da01e51a962eeaeb2ef906089c6c8`); text that is part of a picture is exempt.
Apple's answer to a bright backdrop under translucent glass: "If the underlying content is bright, consider adding a dark dimming layer of 35% opacity." and "Don't use Liquid Glass in the content layer." (Apple HIG: Materials, `4c6844f0b1141150ee1eb5d18c694815`), with no contrast ratio given.
NN/g's criticism of the same material "One of the oldest findings in usability is that anything placed on top of something else becomes harder to see." describes no test (NN/g, `1c08e4bf572e2cb3e676ac6dad27a93f`) (reasoned).
Linear's theme: "instead of having to define 98 specific variables for each theme, we defined three: base color, accent color, and contrast" (Linear blog, `c9b8c0271cc1dfb943cb54f3f438b68a`), and "ones that support orientation and navigation should recede" (Linear: A calmer interface, `1d621ffd3a889f43bcadc0a2c185a4bf`); neither post measures.

**Not answered by any source**: HiDPI and minimum text size on a desktop monitor; translucency, blur or elevation as separation over a live 3D viewport; how the colour or lightness of a surround changes judgement of the image; whether a long session in one skin differs from another.

### RQ4 Seeing each other when the chrome recedes

**An awareness cue earns its space when it carries what the person cannot otherwise see (measured).**
Adding the other person's viewport, both cursors and moving objects: "the radar condition was faster by about 25%", while "the benefits of the radar view do not automatically improve performance" (Gutwin 1999, `10.1145_329693.329696`); the three cues were one bundle and the third task, where dropping a piece already showed the same information, changed nothing; the same group's 1996 study ranked the radar and miniature views above the scrollbar by questionnaire and measured no time or error: "the other widgets were small and were placed in the corner of the screen" (Gutwin 1996, `10.1145_240080.240298`).
A glanceable state cue costs little and is read rarely: "A quick visual scan of these elements of the UI provided the information the user needed to obtain", and "The worst-rated subdimension was Authorship" (Molina 2024, `10.1016_j.jss.2024.112276`; 33 pairs eye-tracked, 87 questionnaires).
Cues that end at the object lifted co-presence: "the gaze ray indicated a precise location of where the user was looking" and "the combination of the FoV frustum and the Head-gaze ray being best", with no significant difference in task time (Piumsomboon 2019, `10.3389_frobt.2019.00005`).

**Intent is legible when it is drawn at the object it concerns, and then it clutters (measured).**
"cues are rendered directly in the 3D editor at the locus of manipulation and update continuously as the edit unfolds", and "Most participants raised concerns about overwhelming visual feedback" (Park 2026, `10.1145_3772318.3790793`).
"Idea notes created from different personal devices are displayed in distinct colors to differentiate user identities" and the same richness became the main complaint (Zhang 2025, `10.1145_3706598.3713289`).

**An agent's work needs places to point, a per-action undo and a preview (measured).**
"68% of all prompts were localized" and "reverting matches the granularity of operations as performed by the user" (Masson 2024).
"The preview window displays the latest output of OptiMuse, offering users a dynamic visual representation of the design" (Zhou 2024, `10.1145_3613904.3642812`); the abstract's completion claim has no figure in its results.
An assistant kept in a side panel was still "useful", while three of thirteen designers felt it drove the design (Liu 2023, `10.1145_3563657.3596098`).

**Agents that start their own work are accepted fast and rarely, and no source tested an agent's presence in a scene (measured).**
"agent-initiated comments were accepted far less often than user-initiated ones" and "participants reported feeling cognitively and visually overwhelmed by these document-wide AI interventions"; the authors' own next step is "simulate agent attention and giving them an in-document presence indicator" (Lehmann 2026, `10.1145_3772318.3790648`), which they did not build.
Unreal's multi-user page says only "Get multiple users on different computers into a shared Unreal Editor session, collaborating live to build content together" and nothing about how a collaborator appears in the viewport (Unreal manual: Multi-User Editing, `3f3d3b49a8174e2b8eeab5e6b86d9ed0`).
Three channels by which an outsider sees an agent are named, "Agent identifiers indicate whether and which AI agents are involved in a given interaction", "Real-time monitoring involves real-time analysis of an agent’s activity" and activity logs, and are argued to be separable (Chan 2024, `10.1145_3630106.3658948`) (reasoned).

**Not answered by any source**: an agent's cursor, selection or hold on a mesh; how much presence a person wants before it interrupts a creative task; the reverse direction, what the agent should read of the person's attention; a person returning to find the Night Shift has changed things (every source here measures a co-present, reactive assistant).

### RQ5 Changing a shell without losing people

**One redesign found its shell by subtraction, and one landed in stages (reported).**
"We started with extreme changes, stripping away features until they were missed." (Figma blog: UI3).
Linear's landing: "We used a feature flag to allow for internal testing at this stage." and "We also added a toggle to our internal developer toolbar", then a private beta and a percentage of workspaces a day over about six weeks (Linear blog).
Godot keeps a layout that cannot be removed beside named ones: "Godot provides a way to save and restore editor layouts" (Godot manual: Customizing the interface, `60e6f31a61af90f484398ae51d02ccc7`).
Blender's guideline "show why certain patterns are chosen over others" (Blender HIG: index, `24582af183bf52b2cf16df45862184e7`), which is a record a contributor can contest.

**Appearance moves performance and first impressions harden (measured).**
Two functionally identical phones differed in looks: "participants using the appealing prototype needed less time to complete their tasks than the participants using the unappealing prototype" and "The appealing prototype was rated more usable than the unappealing one" (Sonderegger 2010, `10.1016_j.apergo.2009.09.002`).
"the often-found relationship between aesthetic impression and perceived usability is caused by the perception that the user interface looks clear" (Otten 2020, `10.1145_3404983.3409990`), and the clarity items that survived were grouping and order.
"All three elements: balance, unity, and sequence have significant effects on the perceived interface aesthetics" (Altaboli 2011, `10.1155_2011_659758`; thirteen students, abstract ahead of its interactions).
Icon function is judged far more unanimously than beauty: "People differ in their appraisals of aesthetic appeal, but are more unanimous in evaluating semantic distances" (Silvennoinen 2016, `10.1145_2858036.2858462`).

**People leave in parts, and what they ask first is what the thing can do and where it errs (measured, thin).**
"non-use, unlike death, is often partial and always revocable" (Edwards 2020, `10.1177_0163443720968461`), an interpretive study that measures nothing and says so.
"beyond the need to explain specific model decisions, clinicians had broader desires to form an initial impression of a model's general tendencies" (Cai 2019, `10.1145_3359206`; 21 pathologists).

**Linear's own test of success is the opposite of this run's brief (reported).**
"not every element of the interface should carry equal visual weight", and a refresh that people barely notice is called a good sign (Linear: A calmer interface); a visibly different shell needs a different success test.

**Not answered by any source**: forced against opt-in redesign in one product with retention or relearning time; whether a person keeping their own arrangement is what makes a change survivable; first-impression evidence for an expert tool's shell.

## The Dark Factory today

Read from the code at `origin/main` `a22a0dc1` through `git show`, then corrected against the integration branch of the UX series (`fleet/uxinteg` `5911eae8`) where a lane has changed the shell since; lines are in `crates/bevy_dark_factory/src/` unless a path says otherwise.
Two critics re-read these claims against the code and corrected seven; the corrections are applied below.

**Ten workspaces**, in a fixed order on `Cmd+1` to `Cmd+0`, one job each: Project, Map, World, Kit, Animation, Sound, Files, Game, Agent, Design (`workspace.rs:52`).
Four show the 3D world through one shared viewport (Map, World, Kit, Animation); Files and Design put a page in that slot; four give the centre to a panel (Project, Sound, Game, Agent) (`workspace.rs:310-325`).
`ShellView` is session state, so Look also survives a workspace switch (`screen.rs:1038`).

**Regions, top to bottom**: the menu bar (gooey's, 34 px, `menu_bar.rs:144`); the chrome bar and the status band at the sheet's `bar_h` 26 px each (`style/editor.yaml:110`); a workspace strip only where a workspace has two or more panels; the body of left dock, viewport and right dock; a bottom dock of 148 px, or 29 px without news.
The toolbar is 46 px and is drawn only on Map, World and Kit (`workspace.rs:318-322`).
The left dock prefers 380 px and the right 264; a dock takes its widest visible panel plus margins; the divider is 12 px, the owner's ruling (`style/editor.yaml:97-108`, `docs/ui/target-allow.yaml:33-37`).
The map is owed `max(420, 0.52 of the room)`, and since #733 (on the integration branch) each dock gives way to its own floor of 158.4 design px so the map keeps that reserve at 1024 x 640.

**Two scopes today, and a third that resizes**: `Cmd+B` folds the left panel, `Cmd+Shift+M` or the `Art NN%` chip is Look (`shell.zen`, the same press an agent's `run_command` makes), and `Cmd+J` cycles the terminal's size (`terminal_pane.rs:77-90`).
The synthesis's phrase "nothing between Look and Work" overstates this: what is missing is a level that folds the bands and keeps the docks and the toolbar.
**Look** folds the menu bar, chrome bar, workspace strip, toolbar, both docks and the divider, the bottom dock, the status band, the terminal and the empty-map prompt, and despawns the activity bar (`shell_view.rs:454-508`).
What survives Look: the floated `Art NN%` chip at the window's bottom-right, the Night Shift cue at the viewport's top-left 12 px in, the notes' pills and open card, the toast layer, the compass (84 x 84 px) and, since #740, a dwell card (`follow.rs:1879`, `note_card.rs:17-23`, `chrome.rs:2162-2176`, `compass.rs:95-105`).
Look returns Work's exact rects, which a test pins (`tests/the_art_share_control_gives_the_art_the_window.rs:150-186`).

**The art's measured share**: Map 32.30% at 1600 x 1000 (`docs/loop/iterations/2026-11-25-review.md:23`); in Look at least 99%.
The fixed chrome above a Map panel was measured on 2026-11-27 as menu 33, chrome bar 31, toolbar 46 and tab row 42 (152 px) with the status band below; the bars are 26 px in the sheet now and the toolbar appears only on three workspaces, so that figure is stale and the number to hold today is whatever `blueprint_state.rects` reports.

**Type and skin**: roles title 15, tab 13, body and heading 11, label and control 10, hint 9, line height 1.2 (`style/editor.yaml:96`); FiraMono for keys, ids, tables and the terminal and Fira Sans only for prose (`docs/ui/vision.md` P13).
Three skins (Tool dark, Parchment, High contrast; `settings.rs:66-71`); text size 0.5 to 3.0 in a file, 0.75 to 2.0 on its slider; interface size in six steps from 1.0 to 2.0.
The target floor is 24 px or spaced (`style/editor.yaml:38`, `docs/ui/vision.md` P11); the audit walks every built workspace in Work and Look at interface 1.0, Map at 1024 x 640, and Map at 2.0 in Work only (`tests/every_target_is_big_enough_or_spaced.rs:26-31`).
`PaletteSeed` and `GooeySkin::from_seed` exist in `bevy_gooey/src/seed.rs` and no editor code calls them.

**Seeing the Night Shift**: the status band's agent band; the one cue, now four states in priority order (Asks, Refused, ViewChanged from #742, Changed) with `<n> changes since you looked` (`follow.rs:601-613`, `:690-706`); the AGENT block; the history strip of the selected piece's last seven changes in the Inspector, which Look folds; and the hand-back card, which lives in the AGENT block or in a modal and never at the piece (`night_shift.rs:643-700`, `present.rs:180-205`).
The authorship of a piece is shown only in that strip and the oplog; no mark on the art says who changed a piece.

**Hard to change, because tests pin it**: the window sweep (`tests/the_shell_keeps_its_floors_at_every_window.rs`), Look's exact return to Work's rects, the target audit, the divider as a seam, chip heights, per-workspace layouts, and `the_left_dock_slides_and_peeks_under_the_pointer` which asserts the slide.
The repository's own measure of itself is in `docs/PROJECT.md` at a stated commit; this document gives no line count.

## Ideas

Twenty-three raw ideas from seven lenses (the Night Shift's interface; human authoring; provenance, undo and collaboration; verification and seeing; performance and scale; and a custom lens, skin, type scale, density and motion) were merged into eighteen, M1 to M18.
Two critics re-read the code each idea cites on the integration branch and corrected the premises; two prior-art searchers read primary pages (agent tools and MCP servers; engines and editors) and captured every page they relied on.
Three were dropped and fifteen survive; each is shown here in the form the critic narrowed it to, ranked by the sum of five scores from 1 to 5: Evidence, Novelty (the lower of the two searchers' scores), Vision fit, Leverage, Cost (5 is cheapest).
Evidence breaks a tie; where both tie, the idea the critics would build first ranks first.
The owner's answer at Checkpoint D selected all fifteen as recommended, with no annotations; the form had checked the top ten.

| Rank | Idea | Evidence | Novelty | Vision fit | Leverage | Cost | Sum |
|---|---|---|---|---|---|---|---|
| I1 | A mark on every piece the Night Shift changed that you have not looked at | 4 | 4 | 5 | 4 | 3 | 20 |
| I2 | A ring on what a held note declares it will write, and who holds it | 3 | 3 | 5 | 4 | 4 | 19 |
| I3 | The way back from Look is one frame | 4 | 3 | 4 | 4 | 3 | 18 |
| I4 | Look names the workspace you are in | 4 | 3 | 4 | 3 | 4 | 18 |
| I5 | The agent reads the person's attention before it moves the view | 3 | 4 | 5 | 3 | 3 | 18 |
| I6 | A lighter scope between Work and Look: fold the bands | 4 | 1 | 4 | 5 | 3 | 17 |
| I7 | Map and World keep the camera the person left them at | 3 | 2 | 4 | 4 | 4 | 17 |
| I8 | A kept hand-back can be looked at again, turn by turn | 3 | 3 | 4 | 3 | 4 | 17 |
| I9 | The shell's state is readable by the agent and written on every still | 2 | 4 | 5 | 3 | 3 | 17 |
| I10 | Inspect reports the art under a chip's words | 4 | 3 | 4 | 3 | 2 | 16 |
| I11 | A skin derived from three seeds and refused by name | 3 | 2 | 5 | 3 | 3 | 16 |
| I12 | A refused undo names and rings its blocker | 3 | 3 | 4 | 3 | 3 | 16 |
| I13 | The hand-back card shows the turn's before and after | 3 | 2 | 4 | 3 | 3 | 15 |
| I14 | The smallest type is stated in arc minutes | 3 | 3 | 3 | 2 | 4 | 15 |
| I15 | The bars and the divider follow the sheet live | 2 | 3 | 3 | 2 | 3 | 13 |

Three corrections the critics made to the first draft of the findings apply to every idea below.
Look is not the editor's only scope: `Cmd+B` folds the left panel and `Cmd+J` cycles the terminal.
The status band and the 26 px bars are not the 153 px the earlier review measured; the toolbar appears on three workspaces only.
What survives Look includes the toast layer, the compass and the dwell card, so a refusal is on screen in Look.

### I1. A mark on every piece the Night Shift changed that you have not looked at

**Recommended (owner, 2026-12-01)**

- **Problem.** With the chrome receded, a piece the Night Shift changed looks like one the person changed.
  The only authorship surfaces are the Inspector's strip of a selected piece's last seven changes, the AGENT block and the oplog, and Look folds the strip's dock; what survives Look is a count in the corner and a ring that lasts 1.5 s (`follow.rs:78`).
  Authorship, "who edited which part", was the worst-rated awareness dimension, 2.95 of 5, in the one study that measures it (Molina 2024, measured), and cues drawn at the locus of manipulation improved the shared model (Park 2026, measured) at the price of clutter.
- **Mechanism.** GroundLink's rule that a decision is drawn at the locus of manipulation, in the same modality and traceable to its source (`10.1145_3772318.3790793`), applied to the past: one underline in the actor's ink on each piece whose newest line is an agent's and is newer than the person's own last line on it; a glanceable mark and not a label (Molina 2024, `10.1016_j.jss.2024.112276`: a state cue is read in a fixation of 0.14 s).
- **Sketch.** A `Marked` resource, one pass over the oplog index (`oplog_index.rs:102`) that compares the last human line against the last agent line per placement, and a gizmo underline 0.02 m above the ground along the piece's near footprint edge.
  Nothing is a UI node, so `rects.art_share_net` is unchanged; the critic's correction is that a 9 px glyph cannot be a gizmo, so the glyph is dropped.
  A person's own later edit clears the mark; so does a Look that lands on the piece.
  `blueprint_state` lists the marked ids so an agent can read what the person has not seen.
- **Why new.** Checked in `follow.rs`, `build.rs`, `compose.rs`, `design_areas.rs`, `light_overlay.rs`, `tiles.rs` and `note_card.rs`: nothing draws per-piece authorship that outlives the 1.5 s ring.
  The single `Looked` cursor cannot express until-you-look-at-that-piece (one Look advances it past every older mark), which is why the rule is per piece and read from the log.
- **Test.** `tests/a_change_you_have_not_looked_at_is_marked_where_it_stands.rs`: an agent adds a placement and a person moves another; `Marked` names exactly the agent's; a person's later edit of the agent's piece clears it; `rects.art_share_net` is identical with and without marks; `the_art_share_control_gives_the_art_the_window` passes untouched.
- **Prior art.** Per-change marks and seen-watermarks exist as neighbours: Cursor's inline diff with keep and undo per hunk (https://cursor.com/docs/agent/overview, `120a3c4465d068a43113a4c5ee4ee233`), a GitHub file marked Viewed that un-marks when it changes (https://docs.github.com/en/enterprise-server@2.19/articles/reviewing-proposed-changes-in-a-pull-request, `e340fa7034588b30081e36b7f58003f9`), Google Docs' dot on version history (https://knowledge.workspace.google.com/kb/how-to-recover-versions-of-a-google-drive-document-000007648), Unity Version Control's per-asset status icons (https://docs.unity3d.com/Manual/Versioncontrolintegration.html, `780d0fce10a245e0804c6a49c3af7ee4`), Figma's Compare changes (https://help.figma.com/hc/en-us/articles/15023193382935-Compare-changes-in-Dev-Mode, `0109c0e70c96363cd966efc6fc828c96`).
  Searched, not found: a standing mark on the geometry in a 3D viewport, gated by a seen-watermark.
- **Critic's verdict.** Keep, narrowed to a gizmo underline driven by one pass and a per-piece seen rule; drop the glyph and any dependence on `unseen_agent_changes` as a piece set (it holds no placement ids and reads only the last 64 KiB of the log).
- **Scores.** Evidence 4, Novelty 4, Vision fit 5, Leverage 4, Cost 3; sum 20.
- **Owner's annotation.** None.

### I2. A ring on what a held note declares it will write, and who holds it

**Recommended (owner, 2026-12-01)**

- **Problem.** Nothing on the art says where the agent is working or what it is about to touch; the only live mark is a ring drawn after a write lands.
  Agent work that starts away from where anyone looks was accepted far less often and was reported as overwhelming, and the authors name an in-document presence indicator as their next step (Lehmann 2026, measured).
- **Mechanism.** Piumsomboon's measured result that a cue ending on the object beats one describing the person (`10.3389_frobt.2019.00005`), adapted to a lease the editor already has: a claim declares up to 24 writes (`blueprint_model/src/notes.rs:330-375`) and the note card draws them, but nothing draws them on the art.
- **Sketch.** While an agent holds a note, the existing follow ring is drawn on each placement the claim declares, in the ink reserved for what a model proposes, and one 24 px chip naming the holder carries `Floats`; both go when the lease does and survive a renewal (`note_renew`).
  The frustum of an agent camera is dropped: there is no second camera for an agent to draw (the critic's finding).
- **Why new.** No agent camera, cursor or target exists in `blueprint_state`; the dwell card and the cue describe the person's pointer and a landed change.
- **Test.** `tests/a_note_in_hand_draws_what_it_declares.rs`: with no note held nothing is drawn; an agent claims a note declaring `wall@3` and the ring set names it; `note_release` empties it within a frame; the 1.5 s follow ring test passes unchanged; the chip's net-share change is computed as a union, not a sum, because the compass is 84 x 84 px.
- **Prior art.** Presence between humans ships: Unreal Multi-User (an avatar "that represents their position and viewpoint" and "lasers that indicate the objects highlighted by their mouse cursors", `1647dff4639c912749cba8f50a8ab178`), Roblox Studio's per-collaborator selection colour (https://create.roblox.com/docs/projects/collaboration, `a2b59e332c7a01b603f0872d244e80e0`), tldraw presence (https://tldraw.dev/sdk-features/collaboration, `80dbbcf0d766cb02f33b81cc1008c1f1`), 3dverse's collaborator avatars (https://docs.3dverse.com/editor/extensions/canvas, `1b8d37db8b7a0daded11eac901dfbacb`), and tldraw's agents drawn as sprites on a 2D canvas (https://ai.engineer/talks/sPUjIBH5Cwg-agents-on-canvas-in-tldraw, `1b7c99eb5073770e8eb04b43144fc7fb`).
  Searched, not found: presence for a non-human agent keyed to a work lease with what it will touch, in a 3D editor.
- **Critic's verdict.** Keep, narrowed to a ring on the claim's declared writes and a chip naming the holder; drop the frustum and the "next operation" premise.
- **Scores.** Evidence 3, Novelty 3, Vision fit 5, Leverage 4, Cost 4; sum 19.
- **Owner's annotation.** None.

### I3. The way back from Look is one frame

**Recommended (owner, 2026-12-01)**

- **Problem.** Look folds the shell in the press frame but the left pane returns on a 0.3 s `SplitGlide` (`style/editor.yaml:76`, `bevy_gooey/src/split.rs`), so the bands come back in one frame and the dock 18 to 29 frames later, and the `Art NN%` number counts up through intermediate shares.
  The pinned art-share test cannot see it because the headless harness starts with motion off (`harness.rs:702`).
  The adopted reveal budget for overlays is 41 ms (`10.1145/3290605.3300438`), which the shell's own return exceeds several times over, and UX-12 covers four overlays and not the shell.
- **Mechanism.** Declé 2009 (`10.1145_1613858.1613899`, measured): an animation after a committed stroke cost 19 s and 18% of completion time; adapted so that a committed shell press lands in its own frame as reduced motion already does, while a drag still glides.
- **Sketch.** A press on `shell.zen` or the Art chip sets the split's fraction and floor without `SplitGlide`; Cmd+B keeps its slide, which `the_left_dock_slides_and_peeks_under_the_pointer` pins; a drag on the divider, the peek and the person's own Enter keep the glide.
  The critic's precision: say it as a committed shell press landing as reduced motion does for that press and use gooey's own path (`CollapseSplit` is gooey's, so this is either a gooey flag or a direct write, which is a second collapse path to avoid).
- **Why new.** Read `look_or_work`, `collapse_the_left_pane`, `slide_split`, `update_split_glides` and the sheet's motion block: the shell's view changes ride the travel spring.
- **Test.** Headless editor with `MotionSettings::default()` and a manual 1/60 s clock; press the Art chip to Look and back; on the first frame after each press the viewport equals the Work or Look rect and no `SplitGlide` exists; a drag on the divider still creates one.
- **Prior art.** The timing rule is canonical (https://www.nngroup.com/articles/response-times-3-important-limits/) and reduced motion is a platform setting (Apple HIG accessibility, `b5ffb926a63838f785c30e2bb54d8c9b`; Material motion speed, https://m2.material.io/design/motion/speed.html, `64cdbdb8b21db33c9ec9c779912f3ef6`); applying it per input kind inside an editor shell is not shipped.
- **Critic's verdict.** Keep: the best-shaped of its group. The one pinned test, `the_left_dock_slides_and_peeks_under_the_pointer::cmd_b_slides_the_left_pane_shut_and_open_and_the_viewport_follows_it`, asserts that Cmd+B slides, so the first release lands the Look chord and the Art chip in one frame and leaves Cmd+B's slide as it is; whether Cmd+B should land in one frame too is a separate decision that needs that test changed, which the owner would approve.
- **Scores.** Evidence 4, Novelty 3, Vision fit 4, Leverage 4, Cost 3; sum 18.
- **Owner's annotation.** None.

### I4. Look names the workspace you are in

**Recommended (owner, 2026-12-01)**

- **Problem.** In Look nothing on screen names the workspace, while `Cmd+1` to `Cmd+0` still switch it; four of the ten change the centre with no word about where the person arrived (the chrome bar's words and the workspace strip are folded, and the activity bar is despawned).
- **Mechanism.** Every vendor that documents a chrome-free mode keeps mode legible: Godot's workspace buttons stay while the docks fold (`a5939adbb8897e335369e30f18a06c10`), Unreal draws the tool in the viewport's corner (`46570cc200e103fd82b07d02e322b493`), Houdini marks every mode (`d4f9ca56842ffe13f647c1678d17be2d`).
  Summoned by a press and never a hover, because Figma rejected a hover shell as unstable (`1be82f183e0adfd0ec946b6d44b40220`).
- **Sketch.** In Look only, a 24 px `Floats` mark at the viewport's bottom-left, 12 px in, carrying the workspace's icon, its title and its chord spelled as the keymap spells it; it is not a control.
  The critic's narrowing: no rail of ten rows (a floating second activity bar in the mode that removes chrome, reached by the same keys already), and the mark must dodge the compass at 1024 x 640.
- **Why new.** Nothing that survives Look names a workspace; the strip appears only where a workspace has two or more panels.
- **Test.** `tests/look_says_which_workspace_you_are_in.rs`: in Look on Map at 1600 x 1000 a node with Map's title and chord is laid out and carries `Floats`; switching to Kit changes its words and keeps Look; in Work no such node exists; the window sweep's Look cells and `every_target_is_big_enough_or_spaced` pass.
- **Prior art.** Godot, Unreal and Photoshop's screen modes keep the mode named (`f86f53c3c236a3b81fb60c05762664fe`, `d8ae639c36e2383a89e983a0d7e72715`); JetBrains' viewing modes (https://www.jetbrains.com/help/idea/ide-viewing-modes.html).
  Searched, not found: a workspace rail summoned from inside a chrome-free mode (and the critic argues it should not exist).
- **Critic's verdict.** Keep, narrowed to a 24 px mark carrying icon, title and chord, not a control; drop the rail.
- **Scores.** Evidence 4, Novelty 3, Vision fit 4, Leverage 3, Cost 4; sum 18.
- **Owner's annotation.** None.

### I5. The agent reads the person's attention before it moves the view

**Recommended (owner, 2026-12-01)**

- **Problem.** `blueprint/frame_view` moves the camera in the answering call with no wait, so an agent can yank the view mid-drag, and `blueprint_state` publishes no camera, lock, selection or hands, so it cannot tell.
  Gutwin's awareness cues ran person to person; nothing measures the reverse (`10.1145_329693.329696`), and agent-started work was the least accepted and the most overwhelming (Lehmann 2026).
- **Mechanism.** The editor's own `busy` window for follows (`FOLLOW_IDLE_S` 2.0 s, `follow.rs:56-66`) made readable, in the editor's existing vocabulary; the closest published form of "wait for hands" is a study where participants wanted an agent to "only follow when the primary cursor pauses" (Fairy Cursor, https://hci.ucsd.edu/papers/fairy.pdf, `477321610f87f9e900fb8220a0406c70`).
- **Sketch.** `blueprint_state.attention {camera, lock, selection, hands: still | on_the_view | in_a_field, receded}`; `frame_view` alone waits while `hands` is not `still` and says what it deferred; the other camera verbs are not gated, because gating a shared verb changes its meaning for its owner (goal 2, the critic's conflict).
- **Why new.** Read `ui_json`, `pointer_payload`, the `rects` block and the `editor` block: none carries a camera, a lock, a selection or a hands value.
- **Test.** `tests/an_agents_framing_waits_for_the_person_to_stop.rs`: with a pan held `frame_view {"target":"map"}` moves the rig by 0 and `attention.hands` reads `on_the_view`; 2.0 s later the rig is at the framed focus; with no gesture the same call lands in the answering call (today's behaviour, asserted so the wait is never general); `tests/frame_the_view.rs` passes unchanged.
- **Prior art.** Following ships between humans and unconditionally: tldraw (https://tldraw.dev/sdk-features/user-following, `555a98f969e9a51e400b60241bcc5251`) and Figma observation mode (https://help.figma.com/hc/en-us/articles/360040322673-Follow-along-with-observation-mode, `cc11cf9206c30054ce09e7cec77f0ba4`); a computer-use MCP server exposes idle milliseconds and the foreground window (https://glama.ai/mcp/servers/jeanluyac-sketch/antigravity-computer-use/tools/user_idle_status, `316593231582376247d1fb6fffa25ba9`).
  Searched, not found: scene-domain attention (lock, selection, hands on the view) exposed by an editor server.
- **Critic's verdict.** Keep, narrowed to publishing `attention` and letting `frame_view` alone defer; drop gating `camera_pan` and `camera_turn`, and drop the chip and its "now" button (the read alone lets the agent choose to wait).
- **Scores.** Evidence 3, Novelty 4, Vision fit 5, Leverage 3, Cost 3; sum 18.
- **Owner's annotation.** None.

### I6. A lighter scope between Work and Look: fold the bands

**Recommended (owner, 2026-12-01)**

- **Problem.** The only whole-window choices are `Cmd+B` (the left panel) and Look (everything), so a person cannot keep the docks and the toolbar and drop the menu bar, chrome bar and status band.
  Every shell read here has a lighter level that names its minimum: Blender's Maximize Area keeps the menu bar and status bar, Photoshop's `Shift+Tab` keeps Tools and Options.
- **Mechanism.** Photoshop's two states on one key (`e2054894fe203ebfe26a568eefb6dd4c`) and Blender's two levels (`bb2aa3d9631a8afc3b2e5d096851986a`): one new fixed chord, `shell.bands`, folds the menu bar, chrome bar, status band and toolbar, keeps both docks, and is the same verb for an agent through `run_command`.
- **Sketch.** `ShellView` gains `bands_hidden`; `fold_the_shell` already folds by that shape; the `Art NN%` chip stays as the way back and the #742 cue already speaks.
  The critic's narrowing: one scope with one key and no edge marks, because four marks on the art at 1024 x 640 are the clutter LADICA measured, and every new fixed chord must be added to `SKIPPED_BY_THE_SHELL` or a focused terminal receives it as bytes (the bug #667 fixed for `Ctrl+B`).
- **Why new.** It is not new: Blender and Photoshop ship it.
  It is kept because the subject asks for the shell's scopes themselves, and the novelty score says so.
- **Test.** `tests/the_bands_fold_on_one_key.rs`: on Map at 1600 x 1000 the key grows the viewport by exactly the heights of the folded regions and leaves both docks byte-identical; a second press returns Work's rects; `the_art_share_control_gives_the_art_the_window` and the window sweep pass; `the_documents_state_the_codes_own_counts` finds the chord in `docs/guide/keys.md`.
- **Prior art.** Blender (https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/interface/window_system/areas.rst, `bb2aa3d9631a8afc3b2e5d096851986a`), Photoshop (`e2054894fe203ebfe26a568eefb6dd4c`), Houdini's three scopes (`60a735d5f87fa497cea3b320d052cca0`).
- **Critic's verdict.** Keep, narrowed to the bands level on one key with no edge mark; drop the right-dock, bottom-dock and toolbar chords.
- **Scores.** Evidence 4, Novelty 1, Vision fit 4, Leverage 5, Cost 3; sum 17.
- **Owner's annotation.** None.

### I7. Map and World keep the camera the person left them at

**Recommended (owner, 2026-12-01)**

- **Problem.** `view::Rig` is reset on every workspace switch (`screen.rs`, the door-state table), so a person zoomed into a bedroom on Map who presses `Cmd+4` and `Cmd+2` returns to the whole-map frame; `nav::History` can restore it, but only by walking `Cmd+[` backwards.
- **Mechanism.** Blender's workspaces are places, each restoring a mode and a scene (`9fa3870d6680d9a1ac2cae20dc840bc2`); the editor already stores a camera in `nav::Place` and does not use it on arrival.
- **Sketch.** A session `PlacesHeld` map of camera by workspace, saved in `screen::cross` before the door rebuilds and restored after it through `nav::Camera::restore`, keyed to the open map (the same metres are another room in another map).
  The critic's narrowing: Map and World only, because Kit and Animation own a stage camera that rewrites the rig on a tab change (`tiles.rs:415-500`).
- **Why new.** No per-workspace camera exists; Maya and Houdini store per-panel or per-desktop views as bookmarks, not as a workspace's own state.
- **Test.** `tests/a_workspace_switch_keeps_the_camera_where_the_person_left_it.rs`: set the rig to a close-up on Map, press `Cmd+4` and `Cmd+2`, assert the rig is within 1e-3 of the close-up; a first arrival still frames the map once; `back_and_forward_across_workspaces` passes unchanged.
- **Prior art.** Standard in desktop 3D: Blender's per-workspace layouts, Maya's view bookmarks (`4ea70890ea0eaa5c12e0225b78faa4d2`); users report the 3D view does not follow Blender workspaces, which is why sync add-ons exist.
- **Critic's verdict.** Keep, narrowed to Map and World and keyed to the open map.
- **Scores.** Evidence 3, Novelty 2, Vision fit 4, Leverage 4, Cost 4; sum 17.
- **Owner's annotation.** None.

### I8. A kept hand-back can be looked at again, turn by turn

**Recommended (owner, 2026-12-01)**

- **Problem.** `Presenting` holds one slot; once answered the next replaces it, so a person returning at nine cannot see or revisit the five turns before the last (`present.rs`, `night_shift.rs`).
  Agents' run history, kept as a surface a person can walk, was the mechanism in Lehmann 2026.
- **Mechanism.** The run history of an agent as a walkable list (Lehmann 2026, `10.1145_3772318.3790648`) and Chan's separate log channel (`10.1145_3630106.3658948`), made spatial by framing a turn's first check through the existing follow.
- **Sketch.** On the existing kept-hand-back rows in the AGENT block, a Look on a turn frames its pieces from the turn ledger; turns whose lines a later undo took back are dimmed.
  The critic's narrowing: drop "Undo this turn", because the scope guard (`same_scope`) refuses an undo while a newer overlapping change stands, so the button would mostly fail; it can return once UX-06's footprint guard lands and is shown to allow it.
  `HandBack` does not carry `check`; the ledger's `Request` does, so the source is the ledger.
- **Why new.** The history's turn rows (#739) are undo grouping; nothing walks answered hand-backs at the art.
- **Test.** `an_answered_hand_back_stays_walkable`: three presented turns each answered; the rows list three titles; a Look on the middle row frames its first check; a turn whose ids were undone elsewhere reads as taken back.
- **Prior art.** Per-turn rollback exists as a menu: Claude Code checkpoints (https://docs.claude.com/en/docs/claude-code/checkpointing, `50e4d7c77e487137027ddc57020bbe68`), Cursor's restore checkpoint (https://cursor.com/help/ai-features/agent), Cline checkpoints (https://docs.cline.bot/features/checkpoints).
- **Critic's verdict.** Keep, narrowed to a per-turn Look from the ledger; drop "Undo this turn".
- **Scores.** Evidence 3, Novelty 3, Vision fit 4, Leverage 3, Cost 4; sum 17.
- **Owner's annotation.** None.

### I9. The shell's state is readable by the agent and written on every still

**Recommended (owner, 2026-12-01)**

- **Problem.** A picture cannot say which shell it is of: `blueprint_state` has no field for Look, and `blueprint_capture_still` returns a fingerprint of the bytes (proving two stills are the same picture) and no scope.
  Because `ShellView` is session state, a Look can outlive a workspace switch and an agent cannot read that the chrome is gone.
- **Mechanism.** Chan's agent card, "We refer to the set of such additional information as an agent card" (`10.1145_3630106.3658948`), adapted from an agent to a shell: the state names its scope; and a stamp read in one glance (Molina 2024: a state cue costs 0.14 s).
- **Sketch.** `blueprint_state.shell {scope, folded, drawn, fixed_chrome_px}` from the `Folded` nodes and the `Floats` chips the net share already enumerates; the PNG that `blueprint_capture_still` writes is padded at the bottom by 22 px with a caption naming the map, workspace, scope, window size and drawn overlays, applied when writing the file and never to the surface, so `blueprint_snip`'s rects and the pinned Look rects are untouched.
  The critic's corrections: assert `art_share_net` against the measured Look value and not 0.99 (the compass alone is 84 x 84 px), filter `Floats` by display (the toast layer and the journal carry the marker while hidden), and drop the shell lease and its refusal of a second recede, which would add a stance to a chord and duplicate the #742 toast.
- **Why new.** Blender's "Burn into Image" stamps render facts and not UI state (https://projects.blender.org/blender/blender-manual/raw/branch/main/manual/render/output/properties/metadata.rst, `896528d6d121a2fa1c7a115e54591fbf`); Unreal screenshots carry no caption.
- **Test.** `a_still_says_the_scope_it_was_taken_in.rs`: the same map in Work with the left panel folded and then in Look; each written file is exactly 22 px taller than the surface; the caption names the scope, the workspace and the drawn overlays and equals `blueprint_state.shell.drawn` read at the same moment; the snip of the same rect is byte-identical to one without the stamp.
- **Prior art.** Playwright and Chrome DevTools MCP return layout geometry (https://github.com/microsoft/playwright-mcp, https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/tool-reference.md); Meta's IWSDK MCP tools (https://developers.meta.com/vr/documentation/iwsdk/ai/mcp-tools/).
  Searched, not found: which chrome a picture was taken under, as a field or a caption.
- **Critic's verdict.** Keep, narrowed to `blueprint_state.shell` plus the still and report caption; drop the lease's refusal and the extra cue state.
- **Scores.** Evidence 2, Novelty 4, Vision fit 5, Leverage 3, Cost 3; sum 17.
- **Owner's annotation.** None.

### I10. Inspect reports the art under a chip's words

**Recommended (owner, 2026-12-01)**

- **Problem.** Every floating chip is opaque and held to 4.5:1, and that check composites each chip's fill over pure black and pure white (`tests/floating_chips_stay_legible_over_any_art.rs`), not over a map's stone, snow or grass.
  Legibility over a textured background is predictable from the patch alone (Manghisi 2017) and background moves errors and not speed (Merenda 2016); no source tests a chip over a live 3D render, and WCAG exempts text in a picture.
- **Mechanism.** Leykin's readable-region mask and Manghisi's rule (the region is the text block's projected area grown by one character height), as one on-demand readback in the editor's existing View ▸ Inspect: an UNDER THE WORDS block with the patch, the luminance at the 1st and 99th percentile and the mean, a texture figure and a verdict word.
- **Sketch.** `blueprint_ui_style_inspect` and its MCP twin gain the block, taken from one `Screenshot::image` read with the inspected node hidden for one frame and restored.
  The critic's narrowing: Inspect only; drop swapping a chip's plate by variant (a second visual language for one chip that makes `art_share_net` depend on what is under it) and the `bevy_oracle` check row in the first release; and note the readback is one to three frames late, so the node is invisible for that time and must not be a press target.
- **Why new.** Pixel readback exists only in `snip.rs`, `harness::capture` and the section-cut test; the legibility check proves a pair of colours, not the pair over a map.
- **Test.** `an_inspect_of_a_chip_reports_the_art_under_it.rs` on `Device::Real` (skipped loudly without an adapter): on a snow map with the cue over a bright slope `art.p99` equals the frame's own 99th percentile within one 8-bit step and the verdict equals `bevy_gooey::contrast_ratio` of the chip's ink against the worse of p1 and p99 within 0.05; a lever sheet with the chip at 0.1 alpha flips the verdict.
- **Prior art.** Apple's clear glass with a 35% dimming layer (`4c6844f0b1141150ee1eb5d18c694815`); Windows Mica samples the wallpaper once (`8838d9ffbb6f3d840f931362b6c5993c`); kontrasto computes contrast over an image (https://github.com/thibaudcolas/kontrasto).
  Searched, not found: sampling the rendered art per chip inside an editor.
- **Critic's verdict.** Keep, narrowed to the Inspect block only.
- **Scores.** Evidence 4, Novelty 3, Vision fit 4, Leverage 3, Cost 2; sum 16.
- **Owner's annotation.** None.

### I11. A skin derived from three seeds and refused by name

**Recommended (owner, 2026-12-01)**

- **Problem.** The editor ships three skins as literal YAML, and nothing checks the skin the window actually draws: `GooeySkin::problems()` has one runtime caller, for a game's skin, and a person's `style.yaml` can leave body text at 2.1:1 unremarked.
  Preference does not predict performance and no polarity is best (While 2024), so taste must not be the gate and a check must run on whatever is picked.
- **Mechanism.** Linear's three-variable theme, "instead of having to define 98 specific variables for each theme, we defined three: base color, accent color, and contrast" (`c9b8c0271cc1dfb943cb54f3f438b68a`, reported), through a generator the crate already has and the editor never calls: `PaletteSeed { background, text, accent }` and `GooeySkin::from_seed` (`bevy_gooey/src/seed.rs:44,134`).
- **Sketch.** `skin.seed` in a style layer; `style::merge` runs `from_seed` and then `problems()`; a seed that fails is refused by name, keeping the last good skin as a layer that fails to read already does; `blueprint_state.skin {seed, refused}` lists the failing pairs.
  The critic's narrowing: drop the Settings colour-field block and the agent-proposes-a-seed story (`blueprint_style_propose` cannot touch `editor_style.yaml`; it requires a `design/**/*.md` page), and keep the three shipped themes as literal files (a seed cannot express Parchment's warm hue or High contrast's 7:1).
- **Why new.** It is not: Material Color Utilities and Radix generate scales from seeds.
  The increment is the refusal-and-keep-last-good loop on the running skin.
- **Test.** `a_seed_is_refused_and_the_last_good_skin_stays.rs`: a seed with text at 3.9:1 leaves the running skin as it was, and `blueprint_state.skin.refused` names `text on surface 3.9:1`; a readable seed leaves `ui::unreadable_pairs` empty and every adjacent rung at least 2.0 CIE L* apart.
- **Prior art.** Material Color Utilities (https://github.com/material-foundation/material-color-utilities, `25ac85bee52791b2bd25c3862b7d2143`) and Google's codelab on accessible colour (https://codelabs.developers.google.com/color-contrast-accessibility, `ec6560bd7d1610dd74271e6f404cd1e9`); Android dynamic colour (https://developer.android.com/design/ui/mobile/guides/styles/color); Radix's scales (https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale).
- **Critic's verdict.** Keep, narrowed to `skin.seed` plus `from_seed` in `merge` plus a `problems()` refusal naming the pair plus `blueprint_state.skin`.
- **Scores.** Evidence 3, Novelty 2, Vision fit 5, Leverage 3, Cost 3; sum 16.
- **Owner's annotation.** None.

### I12. A refused undo names and rings its blocker

**Recommended (owner, 2026-12-01)**

- **Problem.** A refused undo prints a sentence naming its blocker (`FootprintIndex::blocking_later`, `oplog_index.rs:160-200`) and never locates it; "recovering from a mistake was easy" was the third-largest gain of direct manipulation over chat (Masson 2024), and the mechanism was an undo whose target was highlighted before it committed.
- **Mechanism.** GroundLink's blinking Inspector control with a rationale and a jump to its source (`10.1145_3772318.3790793`): the conflict arrives at the thing.
- **Sketch.** `ops::Refusal` gains an optional subject; the existing toast (which stands in Look, so the idea's premise that the band was the narrator is false) gets one action that selects the blocker and one that undoes that line, and the blocker is ringed through `Following`'s existing outline.
  The critic's correction: the new card kind is dropped; and the button's undo of a specific line must be an existing id verb or the vocabulary grows (goal 2), because `edit.undo` takes no id.
- **Why new.** The blocker's id is computed and never located; the toast carries the sentence and no subject.
- **Test.** `a_refused_undo_shows_its_blocker_at_the_piece.rs`: an agent removes a piece and the person moves another recorded by row in the same scope; in Look, Cmd+Z changes nothing and the toast's Show selects exactly the blocker; its action undoes the blocker's line and the same Cmd+Z then succeeds.
- **Prior art.** Houdini's error badge on the node (https://sidefx.com/docs/houdini/network/badges.html, `d05b7150f0e7c4001e27b37f6798d351`); Unreal Blueprint compiler results that jump to the source; NN/g on errors at the field (https://www.nngroup.com/articles/errors-forms-design-guidelines/).
- **Critic's verdict.** Keep, narrowed to extending the existing toast and ringing the blocker through the existing outline; it depends on UX-06 for the blocker to be a nearby piece rather than the whole map.
- **Scores.** Evidence 3, Novelty 3, Vision fit 4, Leverage 3, Cost 3; sum 16.
- **Owner's annotation.** None.

### I13. The hand-back card shows the turn's before and after

**Recommended (owner, 2026-12-01)**

- **Problem.** The card asks Keep or Undo all over three prose rows while the editor already took two pictures of the turn (`turn_ledger.rs` holds a before and an after `Shot`) and shows them only to the agent through `blueprint_state.presentation`.
- **Mechanism.** OptiMuse's preview of the latest output in the person's own pane (`10.1145_3613904.3642812`: "The preview window displays the latest output of OptiMuse, offering users a dynamic visual representation of the design"), adapted to one pair because three candidate worlds cannot be co-registered.
- **Sketch.** The card draws the two frames side by side, small, with a caption that says when the camera moved; the `Shot` gains the camera it was taken from.
  The critic's narrowing: no wipe and no draggable seam (two frames of a 3D scene at different camera matrices cannot be wiped, as the idea itself concedes), and no full-window mode in the first release.
  The pictures are not always there: `issue_shots` refuses Map and World excepted, with Settings open, with no camera viewport, and the after shot gives up after 1,800 frames, so the empty box is the common case and must read as a caption.
- **Why new.** `present.rs` and `night_shift.rs` draw no image; the wipe pattern ships elsewhere (Lightroom, Houdini's memory toolbar).
- **Test.** `the_card_shows_the_turn_before_and_after.rs`: two turns on one map; each card draws two images whose bytes equal the ledger's by sha256; with a camera move recorded between the shots the caption says so; on a headless app the box folds to its caption and Keep and Undo all still answer.
- **Prior art.** Lightroom Classic's before and after views (`221f4cca391b5e2bab8d111ef45924db`), Photoshop Generative Fill's three variations (https://helpx.adobe.com/photoshop/using/generative-fill.html, `5e97018bc81eac1d677cedc4156b723b`), Houdini's memory toolbar (https://www.sidefx.com/docs/houdini/basics/memorytoolbar.html), beutl's wipe (https://github.com/b-editor/beutl/pull/4835).
- **Critic's verdict.** Keep, narrowed to one before and after pair side by side, small, with the camera-moved caption always on.
- **Scores.** Evidence 3, Novelty 2, Vision fit 4, Leverage 3, Cost 3; sum 15.
- **Owner's annotation.** None.

### I14. The smallest type is stated in arc minutes

**Recommended (owner, 2026-12-01)**

- **Problem.** The seven type roles are pixels (15, 13, 11, 11, 10, 10, 9) and nothing in the crate computes an angle, so the shell cannot say whether its own smallest words are legible.
  The one display-specific target in the sources gives at least 25 arc minutes of character height at a contrast of at least 3 and 35 cd/m2, and calls 23 arc minutes "slightly deficient" (Ayama 2007, four observers, a CRT of at most 82 cd/m2); the evidence is thin, and it is the only checkable one.
- **Mechanism.** Ayama 2007's checkable triple, adapted as a sheet value: `metrics.type.viewing_distance_mm` (nobody has stated one, so stating it is the first act) and one Settings line giving the smallest role's angle in amber.
  The critic's narrowing: no Fit press, no `docs/ui/type-allow.yaml` and no change to the type scale in this series, because raising `body` from 11 to 13 grows every panel, the fixed chrome (the earlier 153 px figure is stale) and the map's share at every window in the sweep, and that is a design decision the test would be handed.
  Also: `surface.rs` multiplies `ui_scale` by `scale_factor`, so the same window on a 2x display draws larger words, which the first draft omitted.
- **Why new.** ISO 9241-303 states 16 to 22 arc minutes and a UX audit tool prints each element's angle (https://uxma.com/en/insights/tool-based-accessibility, `72d15cc0ba0c79836322b1e87daefe6e`); no shipped editor makes it a runtime figure.
- **Test.** `the_smallest_type_reports_its_angle.rs`: at the shipped sheet, 100% text and a 1600 px window the Settings row reads under 25 arc minutes in amber and names the shortfall at the stated distance; at interface 2.0 the figure grows; no existing test changes.
- **Critic's verdict.** Keep, narrowed to the stated `viewing_distance_mm` and one line in Settings.
- **Scores.** Evidence 3, Novelty 3, Vision fit 3, Leverage 2, Cost 4; sum 15.
- **Owner's annotation.** None.

### I15. The bars and the divider follow the sheet live

**Recommended (owner, 2026-12-01)**

- **Problem.** `bar_h` and `divider_w` are read once at spawn, so a person editing them in `style.yaml` sees every colour and size change at once and the bands stay 26 px until a respawn, which only a workspace switch does at 205 to 275 ms (`docs/loop/iterations/2026-11-27-review.md:106`).
- **Mechanism.** Linear's small token set regenerates the theme (reported); the editor's own P3 says a file change shows in the UI live.
- **Sketch.** `StyleRevision.metrics_revision` already drives label resize; the bars rewrite their `Sizing.height` and the split rewrites `SplitThickness` on it, with no respawn.
  The critic's narrowing: `bar_h` and `divider_w` only; the existing test `the_style_sheet_reloads_live::a_layout_measure_asks_for_a_rebuild_and_a_type_size_does_not` uses `bottom_dock_h` as its layout measure (`tests/the_style_sheet_reloads_live.rs:186-189`), so it stays true while only `bar_h` and `divider_w` go live, and the new test keeps `bottom_dock_h` as the case that still asks for a rebuild; drop the Settings group, the agent proposal path (not possible for `editor_style.yaml`), `controls_w`, `list_w` (the wish and answer pair the split exists for) and `viewport_min_w` (#733 just made it per-dock arithmetic).
- **Why new.** Blender's themes change live for colours; live structural measures without a rebuild in a native renderer are not shipped.
- **Test.** Headless editor settled on Map at 1600 x 1000; write `metrics: {layout: {bar_h: 40.0}}` to the user style file; within the index wait the chrome bar and the status band measure 40 px, the `Frame` entity and the outliner's node count are unchanged, and `rects.art_share` equals the newly measured share.
- **Prior art.** Figma variables update everywhere on change (https://figma.com/resource-library/design-tokens); Penpot and Token Ignite do the same on the web.
- **Critic's verdict.** Keep, narrowed to `bar_h` and `divider_w`.
- **Scores.** Evidence 2, Novelty 3, Vision fit 3, Leverage 2, Cost 3; sum 13.
- **Owner's annotation.** None.

## Dropped ideas

- **M8. Pin the inspector to a piece.** Standard in all three desktop 3D editors (Unity's lock icon, Blender's Pin ID, Houdini's pane pin; `2bb3664db4a21eb48479b4e529ce7359`, `63bf183e5aadda39ad459e0ebb1dbda7`, `60a735d5f87fa497cea3b320d052cca0`); the critic narrowed it to a read-only hold and the searchers scored it novelty 1; it is also not about the shell.
- **M10. New, and why, on the control for one release.** A gimmick tuned to one 219-commit backlog, and the durable half (a control that explains itself) is what the K badge legend already does; the critic's real finding is that `changelog_seen` is written only when a project is opened from the launcher (`launcher.rs:1331`), so a person who opens from the File menu never sees "what's new" shrink: file that as a bug, one line.
- **M15. Look is a scope that stops working.** On a settled Look frame the editor already skips the rebuilds (`outliner.rs:912-926`), so the test the idea proposes would pass before the change, and a hidden scope that defers work is a second scheduler with a catch-up path in every system; the question to ask instead is what a settled Look frame costs against a settled Work frame, from `blueprint_state.frame`.
- **Parts cut from survivors.** The frustum of an agent camera (I2: there is no second camera); the 9 px glyph (I1: a gizmo cannot draw text); the shell lease's refusal of a second recede and its extra cue state (I9: a stance on a chord and a duplicate of the #742 toast); the workspace rail (I4); per-region keys and edge marks and the right-dock, bottom-dock and toolbar chords (I6); gating `camera_pan` and `camera_turn` on hands (I5); Undo this turn (I8); the wipe, the seam and the full-window mode (I13); plate-variant swapping and the `bevy_oracle` row (I10); the Settings colour block and the agent-proposes-a-seed story (I11); the Fit press, the type allow list and any change to the type scale (I14); the Settings group and the agent proposal path (I15); the new card kind for a refusal (I12).

## Guidance this contradicts

The nine findings are those the owner saw at Checkpoint C: 1 shells give the canvas the screen at several scopes and name a minimum; 2 a hover-called shell was rejected as unstable; 3 no source measured an authoring tool with its chrome removed; 4 no polarity is best and luminance is the axis; 5 no source rule exists for a chip over live art; 6 awareness cues earn space by carrying what is not otherwise visible; 7 no one has tested an agent's presence in a 3D scene; 8 the only staged landing described is flag, dogfood, beta and percentage; 9 type is stated in pixels where one study uses angle.
Searched with `rg` over `~/dark-incorporated/*/` and `~/dark-incorporated/.github/` at each repository's working tree (gooey and the book read at `origin/main`); nothing was edited.

**Finding 1 — Canvas-first shells use two or three scopes and name a minimum that stays; the editor has `Cmd+B` for the left panel and Look**

- `bevy_dark_factory/docs/guide/keys.md:114` — "Zen mode: hide everything but the viewport, and bring it back … **Note pills and an open note card stay**" — Finding 1 says a canvas-first shell must name what stays; this page names pills and cards, and calls the mode "everything but the viewport".
- `bevy_dark_factory/crates/bevy_dark_factory/src/shell_view.rs:554-566` — "hidden except this control … the art gets the whole window … **the control is not**" — same mode, a different survivor set: the `Art` chip is described as the one thing left, which the keys page contradicts by keeping pills and cards too.
- `bevy_dark_factory/crates/bevy_dark_factory/src/shell_view.rs:8-11` — "the menu bar, the chrome bar, the toolbar, the door's strip, both docks, the terminal, the status band and the empty-map prompt go" — the fold list is stated as complete and omits the note pills, the note card and the floating `Art` chip that the same mode in fact keeps.
- `bevy_dark_factory/crates/bevy_dark_factory/src/shell_view.rs:162-171` — "Look is Zen … both side docks, the chrome bar, the toolbar, the panel tab row and the status band go, and the art gets the window" — one press is the whole model; Finding 1's shells give the canvas two or three named scopes, so one toggle is a narrower answer than the evidence supports.
- `bevy_dark_factory/crates/bevy_dark_factory/src/chords.rs:164` — "`shell.zen` … Begin or end Zen mode" — the single named chord for the whole shell; the left panel (`:161` in the same table) is a second, unrelated scope.
- `bevy_dark_factory/.omp/commands/review.md:56` and `:283-285` — "what could collapse, hide or fade … again after each control that claims to give room back" — the review lens treats room-giving as many controls (Zen, `Ctrl+B`, docks, terminal), which is Finding 1's multi-scope shape, while `shell_view.rs` documents one press as the answer.
- `bevy_dark_factory/docs/ui/vision.md:162-163` — "**View ▸ Show activity bar** and Zen mode take it away entirely (it is spawned on demand, never hidden)" — a third hide scope, and one whose state is "saved in the user's settings", unlike Look, which `shell_view.rs:40-41` says is session state, not a setting.

**Finding 2 — Figma rejected hover-revealed shells as unstable; vendors keep a small stable affordance where the chrome was**

- `bevy_gooey/docs/research/split-peek.md:13` — "SC 1.4.13 is the contract of anything a hover opens: the peek is content a hover triggers" — the crate's whole rationale for a hover-revealed sidebar rests on an accessibility criterion and Rune, not on evidence that hover-reveal is stable; Finding 2 reports Figma prototyped cursor-adjacent reveal and rejected it as unpredictable.
- `bevy_gooey/docs/research/split-peek.md:58` — "The corpus has no paper on peeking sidebars; WCAG 1.4.13 is cited from the web, Rune from its source" — the doc states its own evidence gap, which Finding 2 now fills against it.
- `bevy_gooey/docs/research/split-peek.md:20-24` — "the pointer rests on its divider … for `delay_seconds` (0.05 s) … leaving all of them for `grace_seconds` (0.15 s) closes it" — three timings tuned from one toolkit's source, with no measured cost of the mis-reveal Finding 2 describes.
- `bevy_dark_factory/crates/bevy_dark_factory/src/shell_view.rs:17-19` — "the pointer resting on the divider floats the pane over the viewport … with the viewport still" — the editor adopts the hover reveal as a shipped behaviour and cites gooey's `SplitPeek`, so the finding applies to the editor, not only the crate.
- `bevy_dark_factory/docs/guide/getting-started.md:69` — "a closed one peeks out over the map while the pointer rests on its edge" — the user-facing promise, with no persistent affordance named when the pointer never goes there.
- `bevy_dark_factory/docs/loop/iterations/2026-11-09-debug-feedback-1794230412409-c59ffe49.md:29-31` — "`split_pane` put a `Hovered` on every pane … 26 of the editor's tests fail" — a measured instability the hover mechanism already caused once (fixed in gooey `d1ec9ee`), which is Finding 2's class of risk with the repo's own number.
- `bevy_gooey/CHANGELOG.md:576` — "a host that tells the interface from the world behind it by 'is any node with `Hovered` under the pointer' found a pane over its whole viewport" — same defect recorded in the crate's own changelog.

**Finding 3 — No source measured an authoring tool with its chrome removed; summoning against persistence gives mixed results**

- `.github/docs/research/2026-11-29-diminutive-ui-design-in-game-editor.md:19` — "whose receding-chrome question found no source that measured an authoring tool with its chrome removed" — the family's own newest research agrees with Finding 3, which makes any repo guidance that treats chrome removal as settled the thing to fix.
- `bevy_dark_factory/docs/ui/vision.md:290` — "it now holds ORC layout …, a personal interface one toggle away from the full one (10.1145/503376.503406) and constant information density" — the corpus note offers a word-processor field study as support for a receding shell; Finding 3 says no authoring tool has been measured that way.
- `bevy_dark_factory/.omp/commands/review.md:56` — "Measured by what fraction of the window the game's own art occupies in each workspace" — the lens's proof is an area percentage, not an effect on the person; Finding 3 says the summoning-versus-persistence trade has mixed measured results and area alone answers neither.
- `bevy_dark_factory/docs/ui/vision.md:22` — "**P2 Non-overlapping, non-blocking, non-modal.** Regions do not overlap … An anchored card is the exception the rule names itself" — the principle states non-overlap, and the shell now floats the `Art` chip, the cue, pills, a card and toasts over the art (`chrome.rs:1047-1055`), so the principle is stale as written against Finding 3's "on demand" family.

**Finding 4 — No polarity is best for everyone; luminance is what matters; a skin should be a setting checked against luminance contrast and angular size**

- `bevy_dark_factory/crates/bevy_dark_factory/src/style/theme_parchment.yaml:5-6` — "the tones are set so every ink the editor draws reads on every ground it is drawn on" — a whole-theme readability claim; the repo itself records a counter-example at `editor.rs:4705` (`Ink::row_selected` at 4.34:1 in Parchment, "under AA"), so the theme comment is already false and Finding 4 says luminance, not polarity, is the axis to check.
- `bevy_dark_factory/crates/bevy_dark_factory/src/editor.rs:4705-4706` — "`Ink::accent` on `Ink::row_selected` is 4.34:1 in Parchment — measured, and under AA" — the one measured polarity-specific failure, admitted in a comment and not in the theme's own doc.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style/theme_parchment.yaml:3` — "a theme never moves a layout: it sets colours and nothing else" — fixes the type and target sizes across polarities, which is Finding 4's point that angular size and luminance must be checked per skin rather than inherited.
- `bevy_dark_factory/crates/bevy_dark_factory/src/chrome.rs:42-44` — "Contrast ratio is still the right instrument for *text*, and every ink keeps ≥ 4.5:1 against the grounds it actually renders on" — states the text rule as met everywhere, which Parchment's 4.34:1 and Finding 4's luminance framing both qualify.
- `bevy_dark_factory/crates/bevy_dark_factory/src/chrome.rs:35-40` — "**WCAG's contrast ratio is the wrong instrument down here** … The right instrument for a large flat field is CIE **L\***" — the repo already separates surface luminance from text ratio, which is Finding 4's mechanism; the stale part is `theme_parchment.yaml`'s blanket claim above.
- `bevy_dark_factory/CHANGELOG.md:570` — "Parchment is listed but cannot be shown yet, because its pale panels leave the editor's own labels unreadable" — a polarity was once refused for readability, then re-admitted at `:355` ("Parchment is no longer refused (#428)"); Finding 4 says neither admission nor refusal is the right frame.
- `bevy_dark_factory/crates/bevy_dark_factory/src/setting_catalogue.rs:100` — "`pub const THEMES: &[&str] = &["Tool dark", "Parchment", "High contrast"]`" — polarity is a three-way setting with no luminance-contrast check per skin named beside it.
- `bevy_dark_factory/docs/ui/vision.md:30` — "P10 … The elevation ladder is measured (adjacent surfaces differ by at least ΔL* 2) and text meets WCAG 2.2" — the principle covers surfaces and text and says nothing about angular size, which Finding 4 makes the second half of the check.

**Finding 5 — A translucent chip over live art has no source rule; WCAG exempts text in pictures; Apple dims 35%**

- `bevy_dark_factory/crates/bevy_dark_factory/src/style/editor.yaml:156-163` — "**A chip drawn over the art is opaque** … the WCAG 4.5:1 a reader needs is a fact of this file" — presents 4.5:1 over art as the reader's requirement; WCAG 1.4.3 exempts incidental text and text in pictures, so the stated ground is stronger than the standard and the opaque-backing decision is the repo's, not WCAG's.
- `bevy_dark_factory/crates/bevy_dark_factory/tests/floating_chips_stay_legible_over_any_art.rs:41-42` — "WCAG 2.1 SC 1.4.3's floor for normal-size text: 4.5:1" — the test enforces the ratio for every floating chip, which Finding 5 says no source requires for text over live art.
- `bevy_dark_factory/crates/bevy_dark_factory/tests/floating_chips_stay_legible_over_any_art.rs:6-8` — "the chip's own `BackgroundColor` (alpha included) is laid over pure black and over pure white" — a two-extreme composite; Finding 5 says the missing rule is about translucency over *changing* art, which two extremes bound but do not model.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style/editor.yaml:163` — "`.chrome-float`: {background: !Surface 3}" — the shipped backing at full alpha; the only dimming in the file is the modal `scrim` at 0.55 and the badge `veil` at 0.35 (`editor.yaml:24,64`), close to the 35% Finding 5 reports from Apple.
- `bevy_dark_factory/crates/bevy_dark_factory/src/chrome.rs:110-112` — "The scrim behind a modal — black at 55%, so the question is the only lit thing" — the repo's own dim ratio for overlays, stated with no source; the 0.35 `veil` beside it is unexplained.
- `bevy_dark_factory/crates/bevy_dark_factory/src/note_card.rs:19-20,42-43` — "WCAG 2.2 SC 2.5.8's 24 px target" and "the smallest a pill may be" — a pill standing on the map at its anchor is sized for a target, and its legibility over art is left to the composite test above.

**Finding 6 — Awareness cues earn space when they carry what the person cannot see; state cues are read in a glance; cues at the object lift co-presence; authorship is the worst-rated dimension**

- `bevy_dark_factory/docs/ui/vision.md:29` — "**P9** … The UI says whether an agent is connected and what it is doing, attributes every change to a person or to the Night Shift" — claims presence and attribution are solved; Finding 6 rates authorship the worst dimension and says a cue earns space only for what the person cannot otherwise see.
- `bevy_dark_factory/docs/guide/agents.md:376` — "an agent that has asked nothing has not been heard, so this is not a promise that one is connected" — the guide contradicts P9's "says whether an agent is connected", and Finding 6's "cues carry what the person cannot see" is the honest version of what HEARD can offer.
- `bevy_dark_factory/crates/bevy_dark_factory/src/night_shift.rs:26-28` — "This is what the editor can know, not a claim of a connection … **Whose the newest change is**, in words" — the block's own framing, which is what P9 should say.
- `bevy_dark_factory/docs/guide/agents.md:373` — "Goal: know whether the agent is there, whose the newest change is, and undo the agent's without touching yours" — the goal as the guide states it is presence plus authorship; Finding 6 says the second is the weak one and the first is unknowable from call history.
- `bevy_dark_factory/crates/bevy_dark_factory/src/night_shift.rs:311,316` — "Undo the agent's change" / "Look at the agent's change" — attribution is carried in button words, i.e. at the surface, not at the object; Finding 6 prefers cues at the object.
- `bevy_dark_factory/crates/bevy_dark_factory/src/inspector_view.rs:41,131` — "who made each one, the operation's own one-line result" and `HISTORY_STRIP_ROWS: usize = 7` — the history strip is a dock-side list, capped at seven rows, which is the "band" shape Finding 6 says is read in a glance but does not lift co-presence.
- `bevy_dark_factory/crates/bevy_dark_factory/src/tiles.rs:3697-3698` — "a persistent peripheral element wants medium intensity, not maximum (Lewandowska, Dziśko & Jankowski 2022 … high contrast is burst-only)" — the one ambient-display citation in the editor, and it is about a badge's intensity, not about what a status cue should carry.
- `bevy_dark_factory/docs/loop/runs/2026-10-20-05/research.md:120-133` — "awareness carried **passively by the workspace itself** … What it lacks is a way to *act on* that awareness" — the repo's founding awareness citation (Dourish & Bellotti 1992) argues against active generation mechanisms, which is the frame Finding 6's cue-space rule refines.
- `bevy_dark_factory/docs/loop/runs/2026-10-20-07/research.md:193-196` — "the up-to-the-moment understanding of another person's interaction with a shared workspace" — Gutwin & Greenberg's definition is cited for a detail pane, not for a cue; Finding 6's at-the-object result is what the citation supports.
- `bevy_dark_factory/docs/guide/agents.md:357-359` — "**The one cue in Look says all of this without the panels** … It shows one state at a time, most urgent first" — one cue serialises three states, so a state a person cannot see waits behind a more urgent one; Finding 6's glanceability is per-state.

**Finding 7 — No one has tested an AI agent's presence (cursor, selection, hold) in a 3D scene; agent-initiated work is accepted faster and people feel less in control**

- `bevy_dark_factory/crates/bevy_dark_factory/src/editor.rs:13814` — "is the mixed-initiative rule: suggestions only when requested" — the editor's standing rule forbids agent-initiated offers, which is the opposite of what Finding 7 says people accept faster; the guidance is a policy the finding dates.
- `bevy_dark_factory/docs/loop/borrowing-from-mixar.md:68` — "**Auto mode** | The person lets the agent decide open choices instead of asking … `backlog (E-070)`" — the one place the family contemplated agent initiative, still backlogged, and cited to Mixar rather than to any presence study.
- `bevy_dark_factory/crates/bevy_dark_factory/src/follow.rs:1-5` — "An agent works at a speed no person can watch … the view goes to it — and a person's own key never moves the camera" — the editor's answer to agent presence is a moving camera, not a cursor, a selection or a hold; grep for `agent cursor`, `AgentCursor`, `ghost cursor`, `remote cursor` across `crates/bevy_dark_factory/src` returns **no hit**, so there is no test or code for agent presence in the scene.
- `bevy_dark_factory/crates/bevy_dark_factory/src/ops_notes.rs:577-600,726-743` — "What a lease operation is asked … `{by} claimed note {id} until {until}`" — the only hold mechanism is a note lease in the log, not a visible in-scene claim; Finding 7's "hold" as a presence cue has no counterpart.
- `bevy_dark_factory/docs/ui/vision.md:29` — "offers Undo on it, and has a global switch that pauses agent writes" — control is a pause switch and an undo, which Finding 7 says is exactly the arrangement under which people report feeling less in control.
- `bevy_dark_factory/crates/bevy_dark_factory/src/compose.rs:19-22` — "a designer *'may become frustrated or confused if the computer consistently acts as though it is not following the model that the human designer has in her head'*" — the PCG book's mixed-initiative warning is the repo's stated basis for keeping the agent reactive; Finding 7 measures a cost on the other side of that trade.
- `bevy_dark_factory/docs/ui/vision.md:7` — "Horvitz (1999 …) asks that an agent … time its interruptions to the user's attention" — the design's presence authority is a 1999 principle paper, which is what Finding 7 says has never been tested for an agent inside a 3D scene.
- `bevy_presence/AGENTS.md:3` and `README.md:3` — "the crates a VR game needs to put a player in a room with a character who listens, answers, looks at them and moves its mouth" — `bevy_presence` is about a *character's* presence for a player, not an agent's presence in an editor; grep for `agent presence` and `ghost cursor` finds nothing there, so no family crate covers Finding 7's subject.

**Finding 8 — The only staged landing described is a feature flag, dogfood, beta, percentage rollout; a swap-back keeps a person safe**

- `bevy_dark_factory/.omp/commands/build-loop.md:81` — "A pass that changed what the package ships releases it in the same pass … There is no time limit between releases" — the repo's release rule is the inverse of a staged landing: every changed package publishes immediately, with no dogfood or beta step for the shell.
- `bevy_dark_factory/CHANGELOG.md:36` — "The shell's layout can be kept under a name … swapped with the one you had" — the swap-back slot is the safety mechanism Finding 8 names, and it exists for arrangements only.
- `bevy_dark_factory/crates/bevy_dark_factory/src/layout_arrangements.rs:1-20` — "**Arrangements: the shell's layout, kept by name, with one swap-back slot** … **Swap back** trades the tree on screen with the slot" — the swap-back is documented as a per-workspace arrangement feature; no equivalent exists for a shell redesign.
- `bevy_dark_factory/docs/ui/vision.md:149-152` — "the layout it replaces waits in a swap-back slot … Sources: McGrenere, Baecker and Booth 2002 … Park et al. 2007" — the cited evidence is McGrenere's personal-interface toggle and Park's adaptable menus, both of which are also what Finding 8 leans on; neither is a rollout study.
- `bevy_dark_factory/docs/ui/vision.md:147` — "**Reset layout** … restores the *current* workspace's default and takes that one key out of the file" — the default is the only stated landing, with no staged audience and no percentage.
- `bevy_dark_factory/docs/guide/getting-started.md:71` — "the editor opens on that arrangement next time … Reset layout is what lets the project's apply" — the person's file always wins, so a new default reaches only someone who has never shaped that workspace; Finding 8's "swap-back keeps a person safe" is met, its "staged landing" is not.
- `bevy_dark_factory/docs/ui/vision.md:105-109` — "The **default layout of each workspace**, and every one is a different arrangement on purpose" — ten defaults shipped in one release with no flag, which is what a rollout finding argues against.
- `bevy_dark_factory/crates/bevy_dark_factory/src/layout_arrangements.rs:11` — "**Only the person's file.** A project's `editor.yaml` that states one is a settings problem" — the one place a layout change could arrive from outside is refused by design.

**Finding 9 — The editor's body text is 11 px and hint 9 px; one study puts 25 arc minutes of character height as a target and calls 23 arc minutes slightly deficient**

- `bevy_dark_factory/crates/bevy_dark_factory/src/style/editor.yaml:96` — "type: {title: 15.0, tab: 13.0, body: 11.0, heading: 11.0, label: 10.0, control: 10.0, hint: 9.0 …}" — the shipped scale Finding 9 measures, stated as data with no angular justification beside it.
- `bevy_dark_factory/docs/design/text-roles.md:75` — "`HINT` | **9** | a footnote, a badge's description, the always-on hint — the smallest thing, never the thing being read" — 9 px is defended by role, not by size; Finding 9's 25-arcminute target applies to any text meant to be read.
- `bevy_dark_factory/crates/bevy_dark_factory/src/chrome.rs:606-607` — "Badge descriptions, footnotes, and the always-on hint — the smallest thing on screen, and never the thing being read" — the same defence in code, and the always-on hint is read continuously, which is the case Finding 9's study covers.
- `bevy_dark_factory/crates/bevy_dark_factory/docs/ui_audit.md:331` — "Base scale goes up so 11 px body text is readable on a 3396 px display" — asserts 11 px is readable once density rises; Finding 9 says the readable size is an angle at the eye, so a display's pixel count does not settle it.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style/editor.yaml:98` — "ui_scale: 1.2  # the density the design is drawn at; a bigger window grows from it" — density is a window-driven number, which is Finding 9's "HiDPI/`UiScale`" axis stated without a viewing-distance or angular term.
- `bevy_dark_factory/crates/bevy_dark_factory/src/style/editor.yaml:38` — "min_target: 24.0" — the one size floor the sheet carries is a pointer target, not a text size; no `min_target`-style floor exists for type.
- `bevy_dark_factory/docs/ui/target-allow.yaml:38-41` — "The skin's control height at interface size 1.0 is 23 px, one under WCAG's floor … Making them 24 px is a sheet change" — the control height was audited against 24 px and the text inside it was not audited against an angle, which is Finding 9's gap named in the repo's own file.
- `bevy_dark_factory/docs/design/icon-vocabulary.md:49` — "A mark in a line of 11 px text is 11 px of art; at the person's 175 % text size it is 19 px" — icon art is sized from the 11 px line, so the scale Finding 9 questions propagates into the atlas.
- `bevy_gooey/docs/guide/skins.md:41-44` — "A desktop tool has dozens of rows on screen and a mouse at arm's length, so it asks for less room … `assert_eq!(tool.target(), 24.0)`" — the crate's density argument is a target-size argument at arm's length; it says nothing about character height in arc minutes, which is Finding 9's measure.
- `bevy_gooey/docs/loop-log.md:170` — "at 2560x1440 the tooltip line's body height … is 21 px, under XAG's 24 px PC and 34.7 px console minimums for 1440p" — the crate once chose scale by an accessibility guideline's pixel minimum at a resolution; Finding 9 replaces the pixel minimum with an angle.
- `bevy_dark_factory/docs/guide/keys.md:60` — "Step the whole interface's size — buttons, spacing and type together — up or down the ladder 100%, 110%, 125%, 150%, 175%, 200%" — the remedy offered is a person's manual step, with no check that the default lands inside a readable angle.

**Pinned tests and guidance the ideas themselves change** (read by the critics, on the integration branch)

- `crates/bevy_dark_factory/tests/the_left_dock_slides_and_peeks_under_the_pointer.rs` (`cmd_b_slides_the_left_pane_shut_and_open_and_the_viewport_follows_it`) — asserts the slide ("two frames after Cmd+B the pane is on its way") — I3 leaves Cmd+B's slide alone and lands only the Look chord and the Art chip in one frame; landing Cmd+B in one frame too would change this test, which only the owner may approve.
- `crates/bevy_dark_factory/tests/the_style_sheet_reloads_live.rs` (`a_layout_measure_asks_for_a_rebuild_and_a_type_size_does_not`) — asserts that a dock's height (`bottom_dock_h`) asks for a rebuild and a type size does not — I15 makes `bar_h` and `divider_w` live and leaves this test true; the critics' pinned-test list read it as asserting the opposite for every layout measure, and the file's own line 186 shows it does not.
- `crates/bevy_dark_factory/tests/floating_chips_stay_legible_over_any_art.rs:6-8` — "the chip's own `BackgroundColor` (alpha included) is laid over pure black and over pure white" — I10 measures the pair over a real map, which makes this a special case and its header comment wrong.
- `crates/bevy_dark_factory/src/chords.rs:299-317` (`reaches_the_shell`, `SKIPPED_BY_THE_SHELL`) — a chord not listed is sent to a focused terminal as bytes (the bug #667 fixed for `Ctrl+B` and `Ctrl+Shift+M`) — I6's new chord must be added.
- `docs/guide/keys.md`, pinned by `tests/the_documents_state_the_codes_own_counts.rs:775` — every fixed chord is named — I6.
- `crates/bevy_dark_factory/src/shell_view.rs:8-11`, `:162-171`, `:554-566` and `docs/guide/keys.md:114` — four statements of what Look hides and keeps that disagree, and none lists the toast layer, the compass or the dwell card — I4, I6 and I9 rest on one list.
- `docs/ui/vision.md` P2 ("Regions do not overlap"), P9 ("The UI says whether an agent is connected and what it is doing") and P10 ("text meets WCAG 2.2" and says nothing of angular size) — I1, I2, I5, I14.

**Retired names**: no hit for Cauldron, grimoire, Coven or Familiar on any finding, except `bevy_dark_factory/docs/loop/log.md:2300`, a pre-rebrand line recording the same single-default landing (Finding 8), and runner paths in `RUNNING-A-LOOP.md` that are unrelated.


## Alternatives and what would decide them

- **I1: a mark on the piece or a count and a walk.** The adopted count and Shift+Cmd+L walk tell a person how many and take them one at a time; the mark tells them where.
  A recorded night of twelve changes read by three people, timed to find the changed pieces with and without marks, decides it; if the marks are not faster, the count and walk are enough.
- **I2: a ring on the declared writes or a chip alone.** A chip costs no gizmo; whether a person looks at the ring depends on whether the declared writes are where they are working; a count of how often a held note's declared writes include a piece in view decides it.
- **I3: skip the glide on a committed press or shorten it.** Shortening the 0.3 s spring is one number; the measurement that decides is the first frame after a press at each setting against the 41 ms budget.
- **I4: a name in Look or a one-key peek of the whole strip.** A peek is a hover shell in disguise, which Figma rejected; a timed task of switching workspaces by chord in Look with and without the mark decides whether the name earns its 24 px.
- **I5: defer `frame_view` or only publish `attention`.** Publishing lets the agent choose; counting how often an agent's framing lands within two seconds of a person's gesture in recorded sessions decides whether the wait earns its code.
- **I6: a lighter scope or a Look with an optional residue.** A setting that lets Look keep the toolbar is one scope with a knob; whether people press the bands key more than Look decides it.
- **I7: keep the camera per workspace or per map.** Per workspace and map is the narrowest; a recorded week showing how often a person returns to a workspace within a minute decides how much it is worth.
- **I8: a Look on a kept turn or per-turn Undo.** Per-turn Undo waits for the footprint guard of UX-06; if the guard allows an undo of turn two under turn three, the button earns its place.
- **I9: caption the picture or sidecar it.** A padded caption is seen by a person; a sidecar JSON is read only by a tool; a README GIF needs the unpadded picture, so both may be needed.
- **I10: Inspect only or live plates.** Whether any chip fails the verdict over a real map decides whether plate swapping is ever needed; if none fails, Inspect is the whole idea.
- **I11: seed or editing the sheet by hand.** Whether anyone writes a fourth skin decides it; if only the three ship, the check alone (`problems()` on the running skin) is the value.
- **I12: toast action or a card.** The toast stands in Look already; a person told "Show" and "Undo that line" in the same words decides whether a card adds anything.
- **I13: a pair or three alternatives.** OptiMuse's three outcomes are for choosing; a hand-back is for keeping or taking back, so one pair is enough unless a turn offers alternatives.
- **I14: state the angle or raise the type.** A reading test at the stated distance, at 11 px and at 13 px body text, decides whether the scale should move; a fresh measure of the fixed chrome, which the earlier figure of 153 px no longer describes, comes first.
- **I15: live bars or a respawn that is fast.** If the respawn can be made one frame the idea is moot; the 205 to 275 ms figure is the baseline.

## Method and limits

- **Tier and checkpoints.** `--exhaustive`: a cap of 60 acquired DOIs, six lenses, five to ten recommended ideas.
  Checkpoint A (the five questions, the search plan, six lenses of which one was written for this subject, the tier), Checkpoint B (59 papers; paywalled ones through SciDB) and Checkpoint C (the nine top-line findings) returned their preselected answers with no edits.
  Checkpoint D returned all fifteen survivors as recommended with no annotation, although the form had checked ten; this document records that answer as given.
- **Corpus first.** `recall` over the academic, abstracts, web and syntheses stores for each question returned only the 2026-11-29 diminutive-chrome synthesis and a few papers it had read, so every paper below is new to this run unless the table says it was already present.
- **Discovery.** 57 queries (35 across the five questions, 16 to fill the gaps the screeners named, 6 for thin areas), each asked of the online providers and of the local OpenAlex corpus: 114 calls and 1,102 distinct candidates, 963 with a DOI.
  Provider failures: CORE refused every call (an API key is required, 57 times), Semantic Scholar was rate-limited (56), Europe PMC failed 14 times and Crossref twice.
  Five read-only screeners, one per question, each read its 110 best candidates by title and abstract and picked 14; every DOI they returned was checked against the search results, and the picks, fewer those with no DOI and those cut by relevance, plus seven added from the gap queries and minus three dropped as off the subject, came to 59.
  A query written as a long technical phrase returned unrelated work (one on HiDPI minimum text size returned colloidal physics), so the gaps below are gaps of the corpus and of the providers, not proof that nothing exists.
- **Acquisition.** 59 attempted; 22 had an open copy; the 37 without one went through SciDB's browser fetcher in four passes on big, which stopped twice on DDoS-Guard challenges and once because a wired-LAN outage of about six minutes cut its connection: 24 were fetched, 8 are not in SciDB, 1 returned a page that was not a PDF and 4 kept failing with a transient error.
  `acquire` stored the right paper under every DOI that was checked by title.
- **Web.** 27 pages captured and read for the sources: Blender's manual and guidelines through `projects.blender.org` (the `docs.blender.org` pages were refused by the page reader), Unreal, Unity, Godot, Houdini, Figma, Procreate, Apple, W3C, Nielsen Norman Group and Linear; Photoshop's help pages through a headless browser because the reader returned only the navigation tree (the first capture was replaced and its note rewritten).
  The prior-art searchers captured 77 more, which are cited in the Ideas and not counted as sources.
  Talks (Blender Conference, GDC) were not read: no transcripts were found, and audio transcription was not run.
- **Reading.** Eighteen subagent readers wrote 73 notes (fields: claim, mechanism, evidence with where each number came from, limits, relevance), and every quotation in a note and in this document was checked with `cite`; a quote that wrapped across a line, carried a curly apostrophe or a non-breaking space, or was shorter than four words was shortened or dropped.
  Readers found the abstract and the results disagreeing in about half the papers (participant counts, effect sizes, scope); each disagreement is in the note's Limits, and four are named above (While 2024, Piumsomboon 2019, Zhou 2024, Altaboli 2011).
- **Ideas.** Six lens agents wrote 23 raw ideas against `local://editor-today.md` and the synthesis; two critics re-read the code on the integration branch of the UX series and corrected seven premises about the editor (the 153 px of fixed chrome is stale, the editor has two scopes and not one, the toast layer and the compass survive Look, the target audit does not walk Look at interface 2.0, and others, all applied above); two prior-art searchers read primary pages.
  One idea kept with novelty 1 (I6) is kept on purpose: the subject is the shell's scopes, and the novelty score says it is a practice to adopt.
- **Failures.** At about 16:10 UTC on 2026-12-01 the wired segment (the build host, the tunnel host and the database hosts) went unreachable for about six minutes and flapped for several more: home-still answered HTTP 530 or 502 to some `cite` and `read` calls, readers retried, and no quote was written unchecked.
  The Photoshop help pages, the first Blender manual host and a few vendor pages needed a different route; two pages (Bezi's blog, Blender's Stored Views) returned empty bodies to capture and no claim rests on them.
- **Stop reason.** The 60-acquisition ceiling: 59 papers were attempted, and the gap round still listed new relevant works (the polarity papers by Buchner and Piepenbrock came from it), so the search was not saturated.
- **Not read.** Thirteen selected papers could not be obtained (listed above); no talk was read; no source measures a desktop editor around a 3D viewport for a long session, so every claim about the shell is transferred from lab tasks, head-worn displays, groupware, documents and vendor documentation.
  The Blender, Houdini and Godot pages are the vendors' own descriptions; none states a measurement.
- **What would change the findings.** A timed study of a world author using an editor with the bands folded; any measurement of an agent's cursor, selection or hold in a 3D scene; a long-session comparison of two skins with an image in the viewport.

## Decision (2026-12-01)

Adopted by the owner on 2026-12-01 through `/dark-inc-feature-backlog`: all fifteen recommended ideas, as issues in `dark-incorporated/bevy_dark_factory`, rows UX-26 to UX-40 of the UX series (tracking issue [#736](https://github.com/dark-incorporated/bevy_dark_factory/issues/736)).
Not adopted: none.

- I1, a mark on every piece the Night Shift changed that you have not looked at: [#752](https://github.com/dark-incorporated/bevy_dark_factory/issues/752) (UX-31).
- I2, a ring on what a held note declares it will write: [#753](https://github.com/dark-incorporated/bevy_dark_factory/issues/753) (UX-32).
- I3, the way back from Look is one frame: [#748](https://github.com/dark-incorporated/bevy_dark_factory/issues/748) (UX-27).
- I4, Look names the workspace you are in: [#749](https://github.com/dark-incorporated/bevy_dark_factory/issues/749) (UX-28).
- I5, the agent reads the person's attention before it moves the view: [#751](https://github.com/dark-incorporated/bevy_dark_factory/issues/751) (UX-30).
- I6, a lighter scope between Work and Look: [#747](https://github.com/dark-incorporated/bevy_dark_factory/issues/747) (UX-26).
- I7, Map and World keep the camera the person left them at: [#757](https://github.com/dark-incorporated/bevy_dark_factory/issues/757) (UX-36).
- I8, a kept hand-back can be looked at again: [#759](https://github.com/dark-incorporated/bevy_dark_factory/issues/759) (UX-38).
- I9, the shell's state is readable by the agent and written on every still: [#750](https://github.com/dark-incorporated/bevy_dark_factory/issues/750) (UX-29).
- I10, Inspect reports the art under a chip's words: [#758](https://github.com/dark-incorporated/bevy_dark_factory/issues/758) (UX-37).
- I11, a skin derived from three seeds and refused by name: [#754](https://github.com/dark-incorporated/bevy_dark_factory/issues/754) (UX-33).
- I12, a refused undo names and rings its blocker: [#760](https://github.com/dark-incorporated/bevy_dark_factory/issues/760) (UX-39), with a comment on [#743](https://github.com/dark-incorporated/bevy_dark_factory/issues/743), whose blocker table it extends.
- I13, the hand-back card shows the turn's before and after: [#761](https://github.com/dark-incorporated/bevy_dark_factory/issues/761) (UX-40).
- I14, the smallest type is stated in arc minutes: [#755](https://github.com/dark-incorporated/bevy_dark_factory/issues/755) (UX-34).
- I15, the bars and the divider follow the sheet live: [#756](https://github.com/dark-incorporated/bevy_dark_factory/issues/756) (UX-35).

Two statements of this document were corrected while the issues were written, from the code itself.
The pinned test for I3 is Cmd+B's slide, so the first release lands only the Look chord and the Art chip in one frame and leaves Cmd+B's slide alone.
The existing test named for I15 uses `bottom_dock_h` as its layout measure, so it stays true while `bar_h` and `divider_w` go live.

Related closed issues named in the issues: #332 (the editor's skin from three seeds, on the Desk preset), #728 and #734 (opaque chips), #460 (the turn record), #720, #703, #704, #707 and #708.

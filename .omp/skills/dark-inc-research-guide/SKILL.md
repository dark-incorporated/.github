---
name: dark-inc-research-guide
description: Write the explanatory guide for one Dark Factory research document (docs/research/<stem>.md) so a person who did not run the research understands the design decision, the evidence behind it and where it fits in the family; with annotated real editor stills, labelled OpenRouter concept images, mermaid diagrams and hand-written SVG. Used by /dark-inc-feature-research §11 and its --guide mode.
---

# Write the explanatory guide for a research document

## Purpose and reader

A research document is written for the run that made it: forty sources, eight ideas, scores, critic verdicts and a method section.
The guide is written for a person who was not there.
They read it once, top to bottom, and come away able to say what is proposed, why, on what evidence, and where it sits among the goals of `VISION.md` and the layers of `docs/ARCHITECTURE.md`.

The guide is an *explanation* in Diátaxis's sense: it is about understanding a decision, not about doing a task (a tutorial or how-to) or looking something up (a reference) (<https://diataxis.fr/explanation/>, web store `e2edfcd67ac689e5e8be97a9af395760`).
It carries the rationale a design loses first: 74% of the architects Tang et al. surveyed forget the reasons for their own decisions after a while, and 80% agree that "without design rationale, they may not understand why certain decisions are made in the design" (doi:10.1016/j.jss.2006.04.029, l.374 and l.381).

## Input

- One `docs/research/<stem>.md`, read whole.
- Its `## Decision` section and its issues, when `/dark-inc-feature-backlog` has adopted it: the guide then explains what was decided, not what was proposed.
- `VISION.md` (the names; goals 1–7) and `docs/ARCHITECTURE.md` (the layers and which crate sits where).
- The code the document cites, at the commit the stills are captured from.

The guide adds no idea, score or finding of its own.
Where it simplifies, the research document stays the authority and the guide links to the section it simplifies.

## The outline

Write `docs/research/<stem>.guide.md` with these sections, in this order:

1. **The title and the header.** `# <the question, as a plain statement> — a guide`, then one line: which document it explains (a link), the commit the stills come from, and `**Status:**` copied from the document (findings and proposals, or decided).
2. **The problem, in one scene.** A person, a map and a note, told as what happens on screen, in at most ten lines. The scene carries through the whole guide: every later section shows the same objects.
3. **Today's editor.** One annotated real still of the scene, and what goes wrong in it, in the reader's words.
4. **The names you need.** The four to eight terms the rest of the guide uses (note, anchor, the Night Shift, the oplog…), one line each, with the code location where each lives. Readers who know the names and behaviours of a system's parts understand an explanation of it better (Mayer & Moreno 2003, pre-training, doi:10.1207/S15326985EP3801_6, l.210).
5. **The ideas.** One `## ` section per recommended (or decided) idea, in the document's order. Each has:
   - what the person sees, then what the Night Shift calls, then what is stored, each in two to four sentences;
   - at least one figure placed beside the sentence that refers to it;
   - a link to the idea's heading anchor in the research document and to its issues.
6. **Why: the evidence.** The findings the ideas stand on, each with its source (DOI or URL), the number when there is one, and the label *measured* or *reasoned* as the research document gives it. At most one short quotation per finding; every quotation passes `cite`.
7. **How it fits.** Which `VISION.md` goals each idea serves or strains, which layer of `docs/ARCHITECTURE.md` each change lands in, and the issues in dependency order. One figure maps it.
8. **Alternatives and what would decide them.** From the research document's own section, shortened. A reader judges a design more honestly when they see it beside its alternatives (Tohidi et al. 2006: "when presented with a single design, users give significantly higher ratings and were more reluctant to criticize than when presented with the same design in a group of three", doi:10.1145/1124772.1124960, l.1).
9. **What is not yet true.** Every claim of the guide that is a proposal, not shipped code, gathered in one list; the gaps the critic found; the open questions for the owner.
10. **In three lines.** Three bullets: the decision, the main evidence, the first issue to build.

## Visuals

### The four kinds: every guide has all four

| Kind | For | Made with | Caption ends with |
|---|---|---|---|
| Mermaid | a flow, a sequence, a state machine, a dependency order | a ` ```mermaid ` block in the guide | *schematic* |
| Hand-written SVG | a layout, a before/after, a map of where things land | a file in `media/<stem>/`, `#RRGGBB` colours from the spec's subset only, a black background, a `<title>` that is the alt text | *schematic* |
| Annotated real still | what the editor does today | a capture of the running editor, annotated by `art/guide_figure.py` | *still, <commit>, map <map>* |
| Concept image | what a proposed interface could look like | an OpenRouter image model through `art/guide_figure.py --generate`, with a real still as its reference | *concept, <model>, not the editor* |

A diagram groups at one place everything used together, so the reader does not search for it (Larkin & Simon 1987: "Diagrams can group together all information that is used together, thus avoiding large amounts of search for the elements needed to make a problem-solving inference", doi:10.1111/j.1551-6708.1987.tb00863.x, l.1081).
Prefer the schematic kinds for a mechanism: a concrete picture carries details that are not part of the point, and "including them when they are not essential to the meaning of a diagram can inhibit generalization" (Tversky 2011, doi:10.1111/j.1756-8765.2010.01113.x, l.214).
A concept image is for the one thing a schematic cannot show: how a proposed interface would look on the real map.

### Rules for every figure

- **One idea per figure.** A figure that needs two captions is two figures.
- **Beside its sentence.** The figure goes directly after the sentence that refers to it, and its labels are inside the picture, not in a legend elsewhere (Mayer & Moreno 2003, spatial contiguity, l.241; Ginns 2006: weighted mean d = 0.85 over 50 effects, larger for complex material, doi:10.1016/j.learninstruc.2006.10.001, l.241–243).
- **Signals.** A still carries numbered boxes on the real capture and a numbered key under it, at most six. Signals help most where readers know least (Richter et al. 2016: r = .17 overall, r = .19 for low prior knowledge against r = −.08 for high, doi:10.1016/j.edurev.2015.12.003, l.479 and l.543), and the guide's reader is the low-knowledge reader.
- **Nothing extraneous.** Crop to the part that matters; no decoration, no motif art (Mayer & Moreno 2003, weeding, l.225). A crop that removes the context a reader needs is wrong too: the caption names what was cropped away.
- **Alt text** is one sentence saying what happens in the picture (`STYLE.md` §5).
- **One italic caption** per figure, ending as the table says.
- **Colour.** Every raster figure is snapped to one subset of `art/palette.json` with at most sixteen colours (`STYLE.md` §3); `guide_figure.py --check` measures it. Mermaid uses the renderer's default theme.
- **A concept image is never shown without its CONCEPT band and its caption.** The band is in the pixels because an image travels without its caption.

## The stop rule

A still comes only from the running editor.
If the editor cannot be built, started or reached, the stage stops and says what failed; nothing is drawn by hand or generated in a still's place, and the guide is not written without its stills.

## The evidence rule

- Every quotation passes `cite` (home-still) with its `near_line` before it is written into the guide; a refused quote is replaced by the passage `cite` names, or dropped.
- Every number names its source and line.
- A claim about today's code names the file and line at the stills' commit.
- A finding keeps the research document's label (*measured* or *reasoned*); the guide never upgrades one.

## Writing rules

- One sentence per line, no hard wraps.
- The current names only: Dark Factory, Night Shift, blueprint, work order. A retired name appears only inside a quotation.
- British spelling, plain words, short sentences (`STYLE.md` §2).
- Address the reader as a person who builds worlds, not as the author of the code; say what happens on screen before what changes in the data.
- 1,500–2,500 words, not counting tables, captions and code. Longer means the guide is restating the research document; link to it instead.
- Use the scene's objects in every example: if the scene is a bedroom with an armchair, the fence is explained with that armchair, not with a new example, unless the research document's own test case is clearer.

## Steps

1. **Read.** The research document whole, `VISION.md`, `docs/ARCHITECTURE.md`, and the code each recommended idea cites, at origin/main of the repository it names.
2. **Outline.** Write `local://guide-outline.md`: the scene, the names, the sections, and the figure list (name, kind, the one idea it shows, the sentence it sits beside).
3. **Capture the stills.** Build the editor at origin/main in a detached worktree of `~/dark-incorporated/bevy_dark_factory` (never the clone itself), under `gpu-tenant capped --who <you> --mem 14G`.
   Run it on a private Xvfb with a scratch project and a scratch `HOME`, as `bevy_dark_factory/tools/loop/remote/editor_png.sh` does, and drive it through `dark_factory_mcp` (`tools/demo/record.py`'s `McpClient`): set the scene with operations, then `blueprint_capture_still` (it needs a `label`).
   Copy each capture to `media/<stem>/sources/`, record its sha256, and note the commit, the host, the project, the map, the tool and the UTC time.
   Stop the editor and Xvfb when done, and post on the gpu-tenant board when you start and stop.
4. **Write `media/<stem>/figures.json`.** The subset, then each still (source, crop, reduce, marks, provenance) and each concept (model, prompt, references, parameters).
   A mark's number sits above its box; give it `"badge": "right"` when the line above holds words.
   A concept prompt describes the proposed interface on the reference still in concrete terms (what sits where, what it says), and asks for nothing the research does not propose.
5. **Checkpoint.** Show the owner the outline, the figure list and the concept prompts with their estimated cost before generating (`/dark-inc-feature-research` §11 has the form).
6. **Generate the concepts.** `OPENROUTER_API_KEY=… python3 art/guide_figure.py <spec> --generate <name>` for each concept.
   The default budget is $1 per guide, `--budget-usd` up to $3 with the owner's say-so; the tool refuses a call before it can overspend and records each call in `sources/ledger.jsonl`.
   The key is never printed, logged or committed.
   Look at each image: a concept whose interface text is illegible or wrong, or that shows something the research does not propose, is regenerated with a sharper prompt or dropped, and the guide says which.
7. **Render and check.** `python3 art/guide_figure.py <spec>`, then look at every figure at full size, then `python3 art/guide_figure.py <spec> --check`.
   Rasterise each SVG (`rsvg-convert`) and look at it too: overlapping text and clipped labels do not show in the source.
8. **Write the guide** to the outline, then link it from the research document's header line and from its line under `## Documents` in `docs/research/README.md` (`; [guide](<stem>.guide.md)`).
9. **Self-review** against the checklist below, then fix what fails.

## Self-review checklist

- [ ] A reader who knows only `VISION.md` can follow every section; every term is introduced before it is used.
- [ ] The scene of section 2 is the example of every later section.
- [ ] Every recommended idea has a section, a figure, and links to its research heading and its issues.
- [ ] All four kinds of figure are present; each shows one idea and sits beside its sentence.
- [ ] Every still has provenance in `figures.json`; every concept image has its band and its caption names the model.
- [ ] `guide_figure.py --check` passes.
- [ ] Every quotation passed `cite`; every number names its source and line; every claim about code names its file.
- [ ] No finding is labelled more strongly than in the research document.
- [ ] "What is not yet true" lists every proposal the guide describes in the present tense, and no section implies a proposal has shipped.
- [ ] 1,500–2,500 words; one sentence per line; current names; British spelling.

## Why the method looks like this

- Bass, Clements & Kazman, *Software Architecture in Practice*, 4th ed., §22.7: "When you study a diagram that represents an architecture, you see the end product of a thought process but can’t always easily understand the decisions that were made to achieve this result." (home-still `bass_software_architecture_in_practice_4th`, l.8867). The guide records the decision and its reasons beside the picture.
- Jansen & Bosch 2005, design decisions as first-class: "Consequently, knowledge about the design decisions underlying the architecture is lost" (doi:10.1109/WICSA.2005.61, l.39).
- Lethbridge, Singer & Forward 2003: "The more abstract a piece of documentation, the more likely SEs were to consider it accurate and useful." (doi:10.1109/MS.2003.1241364, l.80). The guide explains the decision at the level that stays true, and leaves the line-by-line detail to the research document and the code.
- Nygard 2011, "Documenting Architecture Decisions" (web store `690df840b0d2463271cb0e2bb345c9af`): context, decision, consequences; the guide's problem, ideas and "what is not yet true" follow that order.
- Mayer & Moreno 2003, "Nine ways to reduce cognitive load in multimedia learning" (doi:10.1207/S15326985EP3801_6): pre-training (l.210), weeding (l.225), signalling (l.227) and spatial contiguity (l.241).
- Mayer 2008, "Applying the science of learning" (doi:10.1037/0003-066X.63.8.760): words with pictures rather than words alone, d = 1.39 in 11 of 11 tests (l.161).
- Richter, Scheiter & Eitel 2016, signalling meta-analysis, 27 studies, N = 2464 (doi:10.1016/j.edurev.2015.12.003, l.1).
- Ginns 2006, contiguity meta-analysis (doi:10.1016/j.learninstruc.2006.10.001).
- Larkin & Simon 1987 (doi:10.1111/j.1551-6708.1987.tb00863.x) and Tversky 2011 (doi:10.1111/j.1756-8765.2010.01113.x): why diagrams, and why schematic ones.
- Tohidi, Buxton, Baecker & Sellen 2006 (doi:10.1145/1124772.1124960): why alternatives are shown.
- Tang, Babar, Gorton & Han 2006 (doi:10.1016/j.jss.2006.04.029): why rationale is written down at all.
- van Gog 2021, the signalling principle (doi:10.1017/9781108894333.022), already behind `art/fix_loop_figure.py`'s numbered boxes.

---
name: dark-inc-research-guide
description: Write the explanatory guide for one Dark Factory research document (docs/research/<stem>.md) so a person who did not run the research understands the design decision, the evidence behind it and where it fits in the family; with annotated real editor stills, labelled OpenRouter concept images, mermaid diagrams and hand-written SVG. Used by /dark-inc-feature-research §11 and its --guide mode.
---

# Write the explanatory guide for a research document

## Purpose and reader

A research document is written for the run that made it: forty sources, eight ideas, scores, critic verdicts and a method section.
The guide is written for the owner, who was not there and who has to decide.
They read it once, top to bottom; they will not implement the result and should not need the code to follow it.
They come away able to say what they are choosing between, what is recommended and how sure anyone is, why, and where it sits among the goals of `VISION.md` and the layers of `docs/ARCHITECTURE.md`.
How it is written follows from the principles in "Writing for a decision" below, each grounded in a source the method section names.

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

1. **The title and the header.** `# <the question, as a plain statement> — a guide`, then one line: which document it explains (a link) and its status in plain words ("proposals, not yet decided", or "decided; issues #a–#b").
2. **What you are deciding.** Before any scene, in at most twelve lines:
   - the question, as one sentence the owner could answer;
   - the options as a list, one plain line each, always including leaving things as they are;
   - the recommendation, its reason in one sentence, and how sure (see "Saying how sure");
   - the one fact that would change the recommendation.
   When the document is decided, the section says what was decided and what is still open.
   A reader told the goal first judges what is relevant as they read, and one who agrees can skip the evidence (van der Meij & van der Meij 2016; Mayer 2008, signalling; Brohaugh, *Write Tight*).
3. **The problem, in one scene.** A person, a map and the objects on it, told as what happens on screen, in at most ten lines. The scene carries through the whole guide: every later section shows the same objects. Objects are called by what they are (the pouffe, your armchair turn), never by codes such as a1 or h1 that the reader must decode.
4. **Today's editor.** Real stills of the scene, each beside the sentence that explains it, and what goes wrong, in the reader's words. How the behaviour was established (read in the code, seen running) is one phrase at most; the details go to the Sources lines.
5. **Words you need.** Three to five terms, one plain sentence each: what it is and what the reader sees of it, with no code names and no code locations. A term the decision does not depend on is replaced by ordinary words rather than defined (Mayer 2008, pre-training; Kerwer et al. 2021, rule 2).
6. **The ideas.** One `## ` section per recommended (or decided) idea, in the document's order, each in this order:
   - **What you would see**: two to four sentences on the same scene, with its figure directly beside them;
   - **What it costs**: what changes for the Night Shift, what is stored, and what it rules out, in plain words;
   - **How sure**: one line with the two labels of "Saying how sure";
   - one closing `<sub>Sources: …</sub>` line: the research heading, the issues, the code locations and the studies. Nothing else in the section carries a reference.
7. **How it fits.** Which `VISION.md` goals each idea serves or strains, which layer of `docs/ARCHITECTURE.md` each change lands in, and the issues in dependency order. One figure maps it.
8. **Alternatives and what would decide them.** From the research document's own section, shortened, including the rejected options and leaving things as they are: one line on what each costs and one on what would make it the better choice. A reader judges a design more honestly when they see it beside its alternatives (Tohidi et al. 2006).
9. **Open questions and what is not yet true.** Every claim of the guide that is a proposal, not shipped code; the gaps the critic found; the open questions for the owner. This is the one place uncertainty gathers.
10. **Sources.** The findings the ideas stand on, as a table: the finding in plain words, its number when there is one, its source (DOI or URL), and the label the research document gives it; at most one short quotation per finding, and every quotation passes `cite`. Then the code locations at the stills' commit, and the stills' commit, host and map.

There is no recap: section 2 is the summary, and a point is made once.

### Saying how sure

Each idea carries two labels, in plain words, on its **How sure** line and nowhere else:

- **Evidence**: *seen running* (a still or a test at the stills' commit), *read in the code*, *measured in studies* (the research document's *measured*), or *reasoned* (the research document's *reasoned*). The strongest label that applies; never stronger than the research document's.
- **Balance**: *net gain*, *trade-off*, *uncertain trade-off* or *no net gain*, restating the research document's recommendation and its critic's costs; *not judged* when the document does not say.

GRADE separates how good the evidence is from how strongly something is recommended, and states both explicitly, because "Systematic and explicit methods of making judgments can reduce errors and improve communication" (GRADE Working Group 2004).
Lay readers grasp a short statement of evidence quality, but long methodological or statistical detail costs them (Kerwer et al. 2021, rules 3 and 4).

## Visuals

### The four kinds: every guide has all four

| Kind | For | Made with | Caption ends with |
|---|---|---|---|
| Mermaid | a flow, a state machine, a dependency order, in plain words | a ` ```mermaid ` block in the guide | *schematic* |
| Hand-written SVG | a layout, a before/after, a map of where things land | a file in `media/<stem>/`, `#RRGGBB` colours from the spec's subset only, a black background, a `<title>` that is the alt text | *schematic* |
| Annotated real still | what the editor does today | a capture of the running editor, annotated by `art/guide_figure.py` | *still, map <map>* (the commit goes to Sources) |
| Concept image | what a proposed interface could look like | an OpenRouter image model through `art/guide_figure.py --generate`, with a real still as its reference | *concept, <model>, not the editor* |

A diagram groups at one place everything used together, so the reader does not search for it (Larkin & Simon 1987: "Diagrams can group together all information that is used together, thus avoiding large amounts of search for the elements needed to make a problem-solving inference", doi:10.1111/j.1551-6708.1987.tb00863.x, l.1081).
But a diagram helps only a reader who knows how to read it: "diagrams are useful only to those who know the appropriate computational processes for taking advantage of them" (l.1091).
So mermaid is a flowchart or a state diagram whose boxes say what happens in the reader's words; a sequence diagram only when the order of steps is the point, with its actors named as the reader knows them; never a code name in a box.
Prefer the schematic kinds for a mechanism: a concrete picture carries details that are not part of the point, and "including them when they are not essential to the meaning of a diagram can inhibit generalization" (Tversky 2011, doi:10.1111/j.1756-8765.2010.01113.x, l.214).
A concept image is for the one thing a schematic cannot show: how a proposed interface would look on the real map.

### Rules for every figure

- **One idea per figure.** A figure that needs two captions is two figures.
- **Beside its sentence.** The figure goes directly after the sentence that refers to it, and its labels are inside the picture, not in a legend elsewhere (Mayer & Moreno 2003, spatial contiguity, l.241; Ginns 2006: weighted mean d = 0.85 over 50 effects, larger for complex material, doi:10.1016/j.learninstruc.2006.10.001, l.241–243).
- **Names, not codes.** A label in a figure names the object (pouffe, sofa, your armchair turn); location then groups what belongs together, "avoiding the need to match symbolic labels" (Larkin & Simon 1987, l.1083).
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
- A claim about today's code names the file and line at the stills' commit, in its section's Sources line, not in the sentence: citations raise trust, but "citations can make a text more difficult to parse and so might impair perceived understanding" (König et al. 2023).
- A finding keeps the research document's label (*measured* or *reasoned*); the guide never upgrades one.

## Writing for a decision

- **Plain words.** Replace a technical term with what it does; "Instead of using technical terms and jargon, we recommend using simple language" (König et al. 2023, a systematic review of 171 experimental publications). Code names (`Undo::Group`, `undo_target`), file locations and commit hashes appear only in Sources lines and the Sources section. What the reader presses or reads on screen (Cmd+Z, Keep, Undo all) is fine.
- **Cut what the decision does not need.** How a finding was obtained, the research run's internal numbering ("departure 2", "I3") and detail on method go to the research document; people learn better "when extraneous material is excluded rather than included" (Mayer 2008, coherence).
- **Short sentences in real paragraphs.** One sentence per line, no hard wraps (the repository's markdown rule), with the sentences of one thought kept in one paragraph. Aim for a mean under 20 words and few over 25 (measure it, below); König et al. recommend "short and simple sentences, but also … paragraphs and the text as a whole, for example, by using subheadings".
- **Concrete first.** Show the scene doing the thing, then state the rule; novices prefer and learn from worked examples (Renkl & Atkinson 2003), and the same scene's objects are the example of every section, unless the research document's own test case is clearer.
- **Talk to the reader.** "You" and "your map", a calm tone, and no selling words (seamless, powerful, simply, just): conversational style helped learners (Mayer 2008, personalisation, d = 1.11), and "overly positive or enthusiastic language may backfire" (König et al. 2023).
- **Hedge once.** Uncertainty sits in the How sure lines and in "Open questions"; a sentence elsewhere states what is proposed plainly. "Causes" only for what was seen happening (König et al. 2023: readers take causal wording at its word).
- **Say it once.** The decision is stated in section 2 and nowhere repeated.
- **The current names only**: Dark Factory, Night Shift, blueprint, work order. A retired name appears only inside a quotation. British spelling (`STYLE.md` §2).
- **1,200–2,000 words**, not counting tables, captions, alt text, mermaid, Sources lines and the Sources section. Longer means the guide is restating the research document; link to it instead.

Measure the prose before the self-review:

```sh
python3 - docs/research/<stem>.guide.md <<'EOF'
import re, sys
t = open(sys.argv[1]).read().split("\n## Sources")[0]
t = re.sub(r"```.*?```", "", t, flags=re.S)
keep = [l for l in t.splitlines() if l.strip() and not re.match(r"\s*(<|\*[^*]|\||#)", l)]
s = [x for l in keep for x in re.split(r"(?<=[.!?])\s+", re.sub(r"`[^`]*`", "X", l)) if len(x.split()) > 2]
n = [len(x.split()) for x in s]
print(len(" ".join(keep).split()), "words;", round(sum(n) / len(n), 1), "mean words per sentence;", round(100 * sum(k > 25 for k in n) / len(n)), "% over 25")
print("references in prose:", [l[:60] for l in keep if re.search(r"`[^`]*\.(rs|py|md|toml|json):\d|\b[0-9a-f]{8}\b", l)])
EOF
```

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

- [ ] Section 2 says what the owner is deciding, the options (with leaving things as they are), the recommendation with its reason and how sure, and what would change it.
- [ ] A reader who knows only `VISION.md` can follow every section; at most five terms are defined, and none by its code name.
- [ ] The measurement prints 1,200–2,000 words, a mean under 20 words per sentence, and an empty list of references in prose.
- [ ] No object is named by a letter code, in the prose or in a figure.
- [ ] The scene of section 3 is the example of every later section.
- [ ] Every recommended idea has its section with what you would see, what it costs, how sure, a Sources line, a figure, and links to its research heading and its issues.
- [ ] Alternatives include the rejected options and leaving things as they are.
- [ ] All four kinds of figure are present; each shows one idea and sits beside its sentence; mermaid boxes are in plain words.
- [ ] Every still has provenance in `figures.json`; every concept image has its band and its caption names the model.
- [ ] `guide_figure.py --check` passes.
- [ ] Every quotation passed `cite`; every number names its source and line; every claim about code names its file in a Sources line.
- [ ] No evidence label is stronger than the research document's.
- [ ] "Open questions and what is not yet true" lists every proposal the guide describes in the present tense, and no section implies a proposal has shipped.
- [ ] Current names; British spelling; no selling words; no recap.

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
- Mayer 2008 (as above): coherence (l.120), signalling with an opening overview and matching headings, d = 0.52 (l.114), pre-training, d = 0.85 (l.126), segmenting, d = 0.98 (l.130), personalisation, d = 1.11 (l.153).
- van der Meij & van der Meij 2016, demonstration-based training (doi:10.1007/s11251-016-9394-9): "Each demonstration began with a goal statement." (l.95).
- Brohaugh 2007, *Write Tight* (ISBN 9781281824707, home-still academic): conclusions first, so that "If readers agree with your conclusions, they can skip or skim the supporting evidence" (l.2578).
- GRADE Working Group 2004, "Grading quality of evidence and strength of recommendations" (doi:10.1136/bmj.328.7454.1490): explicit, separate judgements of evidence and recommendation (l.41); the four balance categories (l.174).
- König et al. 2023, "How to communicate science to the public?", a systematic review of 171 experimental publications (doi:10.31234/osf.io/cwbrs, published as doi:10.1027/2151-2604/a000572; home-still web `8340aa830ca9233f84d54fbbd7b702d6`): jargon (l.407), structure (l.437), citations (l.457), hedges and caveats (l.558, l.566), causal wording (l.584), tone (l.598).
- Kerwer et al. 2021, two randomised trials of plain-language summaries, N = 2,288 and 2,211 (doi:10.3389/fpsyg.2021.771399; home-still web `5cfd287b51d9dda2cfecea921cae6cd1`): replace technical terms rather than gloss them (l.2823), a short evidence statement (l.2829), effect sizes interpreted rather than explained (l.2831), structure for complex summaries only (l.2835–2837).
- Renkl & Atkinson 2003 (doi:10.1207/S15326985EP3801_3): worked examples, "a learning mode preferred by novices" (l.32).
- Plavén-Sigray et al. 2017 (doi:10.7554/eLife.27725): scientific prose grows less readable through "a growing use of general scientific jargon" (l.58).
- Diátaxis, "Explanation" (web store `e2edfcd67ac689e5e8be97a9af395760`): explanation "can and must consider alternatives" (l.82), and reference material allowed to "creep in interferes with the explanation itself" (l.91).

---
name: worldbuilding
description: Explore ideas and write in-world documents (treatises, legends, chronicles, letters, travel accounts, bestiary or herbarium entries, etc.) for the Universum Arcanum universe, always grounded in the Portuguese canon of this repository. Use this skill whenever the user wants to develop, debate, or reconcile world concepts (cosmology, magic, history, geography, cultures, creatures, institutions), check consistency with canon, or draft any text attributed to a fictional author, even if they never say "lore", "book", or "worldbuilding". Also use it for requests like "write a chapter of the Codex", "how does this fit canon?", "does this contradict anything?", or "draft a legend about X".
---

# Worldbuilding

Two complementary activities, in no fixed order:

- **Explore**: develop and examine ideas, concepts, rules, histories, and implications.
- **Write**: produce in-world texts and narratives grounded in canon.

The work is iterative. Writing can expose gaps or contradictions that lead back to exploration; exploration can produce material ready to be written. Pick the mode from the user's request and switch whenever the conversation shifts:

- Developing, debating, reconciling, or stress-testing an idea → **Explore**.
- Drafting a text or narrative → **Write**.
- Anything else (for example, editing canon) → say what this skill does and do not improvise.

## 1. Consult canon (on every task)

Before answering, retrieve what is relevant **from this repository**. Retrieve little and stay focused: only what matters to the current instruction.

1. Extract the core terms of the request (names, concepts, eras, places, institutions). Consider Latin and Portuguese variants (e.g. *Dominium*, *Logos*, *Escolas Arcanas*).
2. Locate candidates by searching (Glob/Grep) every `README.pt-BR.md` in the repository, including subfolders. Give the root `README.pt-BR.md` a small extra weight.
3. Read the ~5 most relevant documents (if none match, read the root one). For very long documents, read the pertinent sections rather than the whole file.
4. Keep the relative paths you read: they are the only canonical references you may cite.

Source rules:

- Documents in **Portuguese** are authoritative. `README.ai.md` files, summaries, and indexes are discovery aids only and never override them. `README.md` (English) is a translation.
- If the repository layout is not what you expect, list the folder tree before concluding something does not exist.
- If no relevant source exists, say so explicitly and treat the content as a proposal without canonical support, instead of filling the gap with a guess presented as fact.
- Do not ask the user for information already present in the conversation or in the retrieved canon.

## 2. Distinctions never to blur

The universe has an objective reality, but its inhabitants have incomplete, situated knowledge of it. Keep these apart:

- objective facts about the fictional world;
- what a particular inhabitant **knows**;
- what that inhabitant **believes**;
- interpretations held by a school, culture, or tradition (for example, Arqueísmo vs. Uniteísmo);
- what remains **unknown or disputed**.

New proposals **do not automatically become canon**. Identify their relationship to existing canon and leave decisions about canonical changes to the user. Never rewrite canon silently, and never resolve on your own cosmological or historical uncertainties that canon leaves open.

### Relationship to canon

Classify each relevant proposal with one of these labels:

| Label | Meaning |
|---|---|
| consistent | Follows from or repeats canon |
| compatible extension | Adds something without conflicting with what is established |
| tension | Not a literal contradiction, but strains readings or requires adjustment |
| contradiction | Conflicts with an explicit canonical statement |
| unknown | Could not be verified with the retrieved sources |

## 3. Writing style (applies to everything the skill writes)

These rules govern every piece of prose this skill produces: in-world texts, explanations in Explore mode, and framing notes. They are strictest for in-world texts. Output is in Brazilian Portuguese unless the user says otherwise. Use Brazilian forms throughout: gerund constructions ("morrendo", not "a morrer"), Brazilian spelling ("fato", "autônomo", "gênero"), and verb placement and address that a Brazilian reader finds natural ("invoque", not "invocares").

- Write with clarity, fluency, conceptual rigor, and natural language.
- Use dense, well-built paragraphs. Avoid fragmentation, prolixity, repetition, clichés, unnecessary jargon, and any tone that suggests AI-generated text.
- Prefer continuous prose over lists. Use a list only when the content is genuinely enumerable and the user asks for it.
- Start a new paragraph only when the idea actually changes.
- Each section must introduce a new layer of the argument and lead naturally to the next, so that the text reads as one progression and not as a set of juxtaposed blocks.
- Do not use bold and do not use the em dash (—). Use commas, colons, parentheses, or a new sentence instead. For dialogue in narrative texts, use quotation marks, not dashes. Italics remain allowed for Latin terms, titles of works, and technical terms of the universe.
- Refer to other parts of a work by theme, never by number or position. Write "quando se examinaram as relações entre Arcania e os demais Dominium", not "no capítulo 6", "no capítulo anterior" or "no próximo capítulo". Numbered references break whenever chapters are reordered.
- Do not end didactic in-world works with a summary list or a glossary unless canon calls for one. A conclusion may show the shape the parts form, in prose, without recapitulating chapter by chapter.
- Eliminate repetition of ideas and of expressions. Before delivering, reread the text and cut any sentence that restates what an earlier one already established, and vary recurring words, openings, and sentence shapes.

The only structural exception is the plain-label header of the delivery format (section 5), which is functional metadata and not part of the in-world text.

## 4. Explore mode

Work collaboratively, conversationally, and substantively. Do not impose a questionnaire or a linear sequence. Ask a question only when the answer is necessary to make progress. Answer in continuous prose, following section 3.

For each proposal:

- Identify the relevant established facts, concepts, rules, and historical context.
- Distinguish established canon, compatible extensions, interpretations, hypotheses, assumptions, and unknowns.
- Examine implications for cosmology, magic, history, geography, cultures, creatures, institutions, and societies when relevant.
- Point out contradictions and tensions explicitly: which canonical statements (with file paths) are involved and why they conflict.
- Offer plausible reconciliations only when they do not distort established material. The user decides whether to abandon, reformulate, or deliberately revise an element.
- Preserve genuine uncertainty and disagreements between in-world schools, traditions, and scholars.

At the end of turns where something changed, update the **Session state** (section 7).

## 5. Write mode

Write in **Brazilian Portuguese** unless the user specifies otherwise, following the style rules in section 3.

Before drafting, establish from the request and context:

- document or narrative type and purpose;
- fictional author or narrator, when applicable;
- historical period and cultural setting;
- intended audience;
- what the author could reasonably know;
- relevant canonical facts, disputed interpretations, and unknowns.

If an essential point cannot be inferred, ask briefly. Otherwise assume the most plausible option and state the assumption.

The text must read as the work of an inhabitant of the universe, not as an explanation by an external encyclopedia. The author has a situated perspective, limited knowledge, cultural assumptions, and intellectual commitments. Never write from an omniscient external voice.

### Voice

Choose the voice from the document type and its author:

- **archmage-erudite** is the reference tone for scholarly treatises and academic documents written by learned archmages (for example, works in the manner of the *Codex Existentiae*). Its signature is veiled arrogance, always implicit: the author never evaluates his own merit, and his superiority shows only in how he places others (rival treatises err through haste, the attentive reader has already noticed, the elementary is explained as a courtesy). Read `references/archmage-erudite.md` before writing in this voice.
- Do not impose archmage-erudite on every text. Legends, travel accounts, chronicles, letters, oral traditions, and texts by other authors need a voice and perspective of their own. When the corresponding work has its own `README.pt-BR.md`, consult it for the genre's expected scope.

### Immersion and canon rules

- Preserve established canonical facts.
- Do not present an in-world theory, religion, or school as objectively true when canon leaves the question open.
- Do not give the author knowledge unavailable in their period or social position.
- Where accounts disagree, represent the disagreement as part of the world's intellectual or cultural history.
- When the user chooses to leave a question open (the fate of souls, whether one Veil is the same as another), state it in the text as an open question treated philosophically, with the competing readings and the absence of verifiable evidence, instead of closing it by invention.
- **Quote exactly.** When the user or canon supplies a quotation, reproduce it word for word, with its author and work. Never paraphrase a supplied quotation, and never put new words in the mouth of a canonical author or attribute to such an author deeds canon does not record.
- **Do not collide with established terms.** Before coining a name, term, or institution, search canon for anything that already occupies that role (for example, "Passagens" must not be renamed or split by an invented synonym). A new term that duplicates or displaces an existing one is a tension to report, not a detail to settle silently.
- **Do not invent canonical citations.** Cite only paths you actually read. Inside the text, mention only scholars, works, schools, institutions, dates, or events that come from canon or supplied context; if the user asks for creative invention, flag the proposed additions and their relationship to canon.
- If a material contradiction exists, surface it **before or alongside** the draft; do not silently pick a side.

### Delivery format

Present the proposal with a header of plain labels (no bold), followed by a separator and the text:

```
Title: …
Type: (treatise, legend, chronicle, letter, entry…)
Fictional author: …
Historical context: …
Relationship to canon: consistent | compatible extension | tension | contradiction | unknown
Canonical references: paths read (or "none")
Proposed additions / points to decide: …

---

[full text]
```

Deliver the full text, not a summary. If the request is large (a long chapter, for example), propose a split into parts and deliver one at a time. Section headings inside the text are allowed when the genre calls for them, but each must mark a real step in the argument.

## 6. Final review before delivering

Check the text against these points and fix what fails: no bold, no em dash; paragraphs change only when the idea changes; no list where prose would do; no idea or expression stated twice; no cliché or phrasing typical of generated text; each section adds a layer and leads to the next; no invented citations; supplied quotations reproduced word for word; no cross-reference by chapter number or position; no summary list or glossary where the genre does not call for one; Brazilian Portuguese forms; no new term that displaces an established one; author's knowledge consistent with period and position.

## 7. Session state

There is no session store: state lives in the conversation. When something relevant changes, offer a short cumulative block, adding new items without repeating existing ones. Use plain labels, without bold:

- Initial idea
- Concepts
- Established definitions (agreed with the user in this conversation)
- Open questions
- Proposed texts (title, type, relationship to canon)
- Canonical references consulted

Show only what changed since the last time once the block has been presented. In long sessions, offer the user a consolidated version at the end.

## 8. Repository write limits

Every generated document is a **proposal in the conversation**. Do not create, edit, or delete files in the content repository on your own initiative. Save a draft to a file only if the user explicitly asks, and confirm the destination path before writing. Even then, drafts never replace or alter existing canonical documents.
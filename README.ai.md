Universum Arcanum: AI index. Machine-oriented semantic catalog for retrieval agents.

Project: dark fantasy worldbuilding inspired by a darker reading of Harry Potter (coexisting magical and non-magical societies, mages holding power, influence and privilege over non-mages) and by Forgotten Realms (breadth of cultures, civilizations, creatures and territories), without numerous pantheons or excessive lore. Principle of immersion: every document is an in-world work written by an inhabitant from a specific historical and cultural position; narrators are characters, not omniscient voices, and the universe is revealed through records, traditions and interpretations that may have gaps, diverge or be revised. In-world knowledge is not identical to in-world reality.

Core canon in brief: the Logos is the totality of Existence, divided into Dominium, autonomous manifestations of Existence with their own structure, laws and history. Arcania is the main developed Dominium; Faeris, Kissatu, Aetheris, Cristalis, Nereia, Erebos and Stygia are other known Dominium. Dominium are Mortalis or Immortalis by the presence of established immortals; Immortalis are Superioris, Inferioris or Equilibris by immortals' predominant orientation. Immortality is not divinity nor absolute primacy. Arcania is Mortalis: everything there is mortal, including elves, dragons and vampires. Existence, essence and manifestation are distinguished. Magic is a discipline of knowledge and transformation of reality grounded in Harmony, Transformation and Causality, Knowledge and Power, and Responsible Freedom, plus the human Inner Flame. About 1% of humans have magical aptitude and 1% of those become archmages. Mana has natures (elemental, vital, mortal, animic, formal); each mage has affinities and is limited by vigor, Arcane Will and the price the art exacts. Knowledge is kept by Arcane Schools and Arcane Houses; the Arcane Order has no armies, courts or treasury, only members' trust; arcane cities are governed by an Archmage-Guardian or by Houses in the school's name, kept at peace by the Arcane Balance, trade and collective withdrawal of trust. Outside cities: Hypogea under ruins, jottuns in Fury on northern borders, Passages opening unbidden; villages live between archmages' Visitations and luck. Geography shapes magic; ritualized duels bound by magical contracts settle disputes. Philosophy: Archeism (plural eternal impersonal Primordial Archetypes) versus Unitheism, also spelled Uniteism (one conscious Primordial Source, the Creator); neither is declared true; old pantheons are historical. History: Primordial Era (Creation, Great Schism), Age of the Immortals (rise of immortals, Twilight of the Immortals), Age of Kings (mortal civilizations, rise and fall of the Empire of Aurelion, birth of the arcane tradition), current Age of Mages (Arcane Order, War of the Reservoirs, emergence of Science challenging the order founded on arcane knowledge).

Languages: canonical source is Brazilian Portuguese (README.pt-BR.md); README.md is English, README.es.md Spanish, README.it.md Italian, README.ai.md this English AI consolidation. Each folder holds the same set.

Book editions: each book folder under opera-canonica/codex-existentiae/ holds metadata/<lang>.yaml, cover/<lang>.jpg and output/codex-existentiae-<book-folder>-<lang>.pdf and .epub, with lang en, pt-BR, es or it; opera-complementaria/de-antimago/commentarii-inquisitoris/ follows the same layout, with output/de-antimago-commentarii-inquisitoris-<lang>.pdf and .epub; scripts/create-book.py generates the editions from the chapter files.

Repository AI skills: .skills/worldbuilding/SKILL.md activates the worldbuilding workflow (canon research, consistency checks, concept development, fictional writing); .skills/worldbuilding/references/ holds style references. Load it before working with lore or canon; consult the Portuguese README.pt-BR.md files as canonical references and keep their relative paths. Skill files are working instructions, not canon and not substitutes for README.pt-BR.md; unless the user explicitly requests a repository edit, worldbuilding proposals stay in conversation and must state their relation to canon.

License: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/; reproduction, redistribution, translation, adaptation, summary and derivative works allowed, including commercially, with proper attribution.

Works: Opera Canonica (canonical works) establish the fundamental references of the universe. Opera Complementaria (complementary works: legends, chronicles, travel accounts, letters, studies) deepen specific aspects without necessarily representing consolidated or consensual knowledge; they follow no predefined plan and each speaks with its own author's voice and limits. Current works: the Codex Existentiae (Treatise on Existence), Opera Canonica, written over more than six decades by Archmage Asterion Valerius and completed in year 1381 of the Fourth Era, in four books; and De Antimago, Opera Complementaria, written in year 1433 of the Fourth Era by Archmage Marcian Corvinus, Chief Investigator of Veridion.

Each entry below gives id, slug, thesis and source (path to the AI representation). Book entries add topics; chapter topics are in each book's README.ai.md. Open the source for deeper context.

---

I
slug: de-natura-existentiae
title: Book I, De Natura Existentiae (On the Nature of Existence)
topics: great-questions, Archeism, Unitheism, Logos, essence, manifestation, Dominium, principles-of-Arcania, Passages, cosmography, geography, peoples, mages, destiny, Veil-of-Death
thesis: Existence is known only from within; what appears does not exhaust what is, and the great questions remain open while structure limits admissible answers.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/README.ai.md

II
slug: de-origine-creationis
title: Book II, De Origine Creationis (On the Origin of Creation)
topics: four-Ages, myth-as-testimony, Great-Schism, immortals, Pyrion, Inner-Flame, Aurelion, Delmish-Kreighn, Arcane-Order, Karnath, Arcane-Balance, Science
thesis: each age changed the foundation of authority unplanned, from strength to age to land and sword to preserved knowledge, a foundation Science now erodes.
source: opera-canonica/codex-existentiae/02-de-origine-creationis/README.ai.md

III
slug: ars-magica
title: Book III, Ars Magica (The Art of Magic)
topics: mana-natures, affinity, rejection, vigor, Arcane-Will, arcane-signature, grimoires, True-Names, auxiliary-arts, Inner-Temple, limits-of-magic
thesis: magic is understanding of principles rather than spells; its costs often fall on others, and it is transmissible because it has limits.
source: opera-canonica/codex-existentiae/03-ars-magica/README.ai.md

IV
slug: de-societate-arcana
title: Book IV, De Societate Arcana (On Arcane Society)
topics: archmages, schools, Arcane-Houses, Arcane-Cities, peace, contracts, justice, arcane-societies, virtues, customs, non-practitioners
thesis: arcane society rests on little and keeps a borrowed peace owed to non-conjurers, now questioned by Science.
source: opera-canonica/codex-existentiae/04-de-societate-arcana/README.ai.md

DA
slug: de-antimago
title: De Antimago: Commentarii Inquisitoris (On the Anti-Mage: Notes of the Investigator)
topics: anti-mage, Alden, Marcian-Corvinus, Veridion, pact, Hypogeum, investigators, Emeric-Stroud, Aurelius-Aurelian-Septimus, institutional-guilt, archmagehood, name-erasure, seal
thesis: an investigator ordered to erase a murderer's name preserves it, because the city shares the guilt and the seal that holds the entity behind the pact rests on that name.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/README.ai.md

DUI
slug: de-ultimo-imperatore
title: De Ultimo Imperatore: Relatio ex Cineribus (On the Last Emperor: An Account from the Ashes)
topics: last-emperor, Eldrin, Severin-Verrow, Lothar-Merovane, Elyana-Merovane, Garrec-Tholl, Eldemar, Fernoval, Ravenor, Vaylen, Morneth, Aldous-Wren, false-accusation, exile, dissolution-of-the-empire, pre-method-reading
thesis: an archmage hired to find the last emperor's killer proves in one afternoon that the man killed himself, and spends six years proving that what destroyed him was an order in which every position was held at the will of someone else.
source: opera-complementaria/de-ultimo-imperatore/relatio-ex-cineribus/README.ai.md

---

I.0
slug: introduction
thesis: the treatise is one fallible edition in a chain, separating established knowledge, interpretation and controversy, and teaches that magic presupposes understanding the Existence it acts upon.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/introduction/README.ai.md

I.1
slug: on-the-origin-of-the-great-questions
thesis: the three great questions (beginning, unity, will or principle) hide ambiguities, constrain each other and can only be answered by inference from within Existence, where every explanation stops somewhere.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/01-on-the-origin-of-the-great-questions/README.ai.md

I.2
slug: of-the-two-great-interpretations-of-existence
thesis: Archeism (will-less eternal Archetypes) and Unitheism (one conscious Source) are the two exits from the failure of pantheons; each stops at something unexplained, and both affirm intelligibility and freedom.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/02-of-the-two-great-interpretations-of-existence/README.ai.md

I.3
slug: on-existence-and-the-logos
thesis: existence is not a property of essence; essence is only inferred from manifestation; the Logos is the totality of Existence, known only from within.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/03-on-existence-and-the-logos/README.ai.md

I.4
slug: on-the-dominium-of-existence
thesis: Existence is divided into Dominium classified by the presence of established immortals and their predominant orientation; classifications are provisional guides that never replace observation.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/04-on-the-dominium-of-existence/README.ai.md

I.5
slug: on-the-fundamental-principles-of-arcania
thesis: Arcania's four principles are one order of relations seen from four angles; knowledge and power feed each other but are silent on wisdom, so responsibility must grow with understanding.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/05-on-the-fundamental-principles-of-arcania/README.ai.md

I.6
slug: on-the-relations-between-arcania-and-the-other-dominium
thesis: eight Dominium are demonstrated; contact is rare, risky and reciprocal, Inferioris powers win through persuasion and pacts, and natural Passages follow affinity rather than intention.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/06-on-the-relations-between-arcania-and-the-other-dominium/README.ai.md

I.7
slug: on-the-cosmography-of-arcania
thesis: the sky is the most reliably measurable domain; constellations and calendars are conventions corrected by reality, and sky-Passage correlations may express shared configuration rather than command.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/07-on-the-cosmography-of-arcania/README.ai.md

I.8
slug: on-the-geography-of-arcania
thesis: Arcania's surface is generally hostile, maps are survivor records, Passages resist mapping, and peoples guard routes and Passages out of interest, not innate hostility.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/08-on-the-geography-of-arcania/README.ai.md

I.9
slug: on-the-beings-of-arcania
thesis: beings differ less by power than by understanding; each people answers how to exist in a world that did not expect it, and mages are humans who join inclination with study, a task rather than a superiority.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/09-on-the-beings-of-arcania/README.ai.md

I.10
slug: on-destiny-and-the-veil-of-death
thesis: destiny is the flow's direction within the banks of essence, prophecy reads tendencies it can alter, time can be diverted but not interrupted, and the fate of souls remains unknown.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/10-on-destiny-and-the-veil-of-death/README.ai.md

I.11
slug: conclusion
thesis: Book I is one descending argument whose constant lesson is that what appears does not exhaust what is; its main questions stay open, and structure limits but does not determine origin.
source: opera-canonica/codex-existentiae/01-de-natura-existentiae/conclusion/README.ai.md

II.0
slug: introduction
thesis: the history of Creation must separate record, tradition and interpretation, treating myth as testimony of what a people needed to remember rather than as history or invention.
source: opera-canonica/codex-existentiae/02-de-origine-creationis/introduction/README.ai.md

II.1
slug: first-age-the-primordial-age
thesis: the First Age is known only through traces and myths; its first beings acted by nature rather than magic, and the Great Schism reorganized Creation into Dominium, remembered differently by each people.
source: opera-canonica/codex-existentiae/02-de-origine-creationis/01-the-first-age-the-primordial-age/README.ai.md

II.2
slug: second-age-the-age-of-the-immortals
thesis: immortals governed an already organized reality until their War of Domination; the victors withdrew, leaving each people a legacy, and humanity's legacy, the Inner Flame, invites rather than compels.
source: opera-canonica/codex-existentiae/02-de-origine-creationis/02-second-age-the-age-of-the-immortals/README.ai.md

II.3
slug: third-age-the-age-of-kings
thesis: written history and the arcane tradition arose with Aurelion's empire; institutions outlasted swords, and when the empire fell mages and nobles merged to preserve knowledge as the new basis of rule.
source: opera-canonica/codex-existentiae/02-de-origine-creationis/03-third-age-the-age-of-kings/README.ai.md

II.4
slug: fourth-age-the-age-of-mages
thesis: in the Age of Mages preserving knowledge legitimizes authority; Karnath's catastrophe produced the Arcane Balance and lasting fear of archmages, and Science now threatens that authority by making power accessible without the Art.
source: opera-canonica/codex-existentiae/02-de-origine-creationis/04-fourth-age-the-age-of-mages/README.ai.md

II.5
slug: conclusion
thesis: each age shifted the basis of authority unplanned; the present basis, scarce knowledge, is eroding, and acting on reality requires understanding the principles of magic studied next.
source: opera-canonica/codex-existentiae/02-de-origine-creationis/conclusion/README.ai.md

III.0
slug: introduction
thesis: magic is not a collection of spells but an understanding of principles preceding them; the book studies that understanding, its foundations and its limits.
source: opera-canonica/codex-existentiae/03-ars-magica/introduction/README.ai.md

III.1
slug: on-the-nature-of-mana
thesis: mana has five natures and each soul resonates with some; forcing an incompatible nature causes rejection, and the discovery reorganized arcane economy and politics.
source: opera-canonica/codex-existentiae/03-ars-magica/01-on-the-nature-of-mana/README.ai.md

III.2
slug: on-vigor
thesis: vigor, not mana, is the usual limit of magic; it can only be cultivated, borrowed vigor is repaid with interest, and mages fall more from exhaustion than from empty reserves.
source: opera-canonica/codex-existentiae/03-ars-magica/02-on-vigor/README.ai.md

III.3
slug: on-arcane-will
thesis: Arcane Will unites intention, understanding and connection with Harmony; it requires clarity and self-mastery rather than emotional intensity and cannot be bestowed, only built.
source: opera-canonica/codex-existentiae/03-ars-magica/03-on-arcane-will/README.ai.md

III.4
slug: on-memory-and-the-arcane-legacy
thesis: magic leaves readable residues in places, objects and grimoires; reading them is interpretation, not truth, and an archmage endures through legacy, the worst punishment being erasure of one's name.
source: opera-canonica/codex-existentiae/03-ars-magica/04-on-memory-and-the-arcane-legacy/README.ai.md

III.5
slug: on-true-names
thesis: a True Name is a property of Existence expressing a being's essence; knowing it grants reach, not command, and its irreversible exposure explains the severity of secrecy.
source: opera-canonica/codex-existentiae/03-ars-magica/05-on-true-names/README.ai.md

III.6
slug: on-the-auxiliary-arts-and-arcane-internalization
thesis: auxiliary arts deepen magic by teaching matter, life, cosmic patterns and the self; the mage's first temple is consciousness itself.
source: opera-canonica/codex-existentiae/03-ars-magica/06-on-the-auxiliary-arts-and-arcane-internalization/README.ai.md

III.7
slug: on-the-limitations-of-magic
thesis: limits make magic an art; every change has a price, consciousness cannot be created, death cannot be escaped without destroying the self, and mastery lies in understanding the banks, not denying them.
source: opera-canonica/codex-existentiae/03-ars-magica/07-on-the-limitations-of-magic/README.ai.md

III.8
slug: conclusion
thesis: magic's costs often fall on others, so its first rules concern responsibility; the art is transmissible because it has limits, and no one practices alone.
source: opera-canonica/codex-existentiae/03-ars-magica/conclusion/README.ai.md

IV.0
slug: introduction
thesis: sharing the art turned magic into a social matter; the book describes the institutions of the rare practitioners in the narrator's own time, acknowledging partiality and impermanence.
source: opera-canonica/codex-existentiae/04-de-societate-arcana/introduction/README.ai.md

IV.1
slug: on-archmages-and-their-professions
thesis: archmagehood is a rank of trust resting on Guardianship, Magisterium and Pontificate in balance; archmages are measured by their city's stability, disciples and fidelity to principle, not by power.
source: opera-canonica/codex-existentiae/04-de-societate-arcana/01-on-archmages-and-their-professions/README.ai.md

IV.2
slug: on-traditions-and-schools
thesis: schools are living traditions that build magical identity; the longest-lived alternate rigor and experimentation, and training is a ladder whose costs fall hardest on late and poor entrants.
source: opera-canonica/codex-existentiae/04-de-societate-arcana/02-on-traditions-and-schools/README.ai.md

IV.3
slug: on-the-arcane-houses
thesis: Arcane Houses are lineages fusing blood and knowledge that govern memory more than territory, guarding legacies in living strongholds and familiars.
source: opera-canonica/codex-existentiae/04-de-societate-arcana/03-on-the-arcane-houses/README.ai.md

IV.4
slug: on-the-arcane-cities-and-their-peace
thesis: arcane peace rests on mutual dependence, fear and the Arcane Balance enforced by silence; it is a peace among the powerful, increasingly questioned by non-practitioners and Science.
source: opera-canonica/codex-existentiae/04-de-societate-arcana/04-on-the-arcane-cities-and-their-peace/README.ai.md

IV.5
slug: on-contracts-oaths-and-justice
thesis: magical contracts bind essences and interpret intentions, not words; pacts with Inferioris powers ruin by hidden prices, and arcane justice ranges from exile under the Mark of Rejection to self-erasing name erasure.
source: opera-canonica/codex-existentiae/04-de-societate-arcana/05-on-contracts-oaths-and-justice/README.ai.md

IV.6
slug: on-arcane-societies
thesis: arcane societies ask what magic itself is; they cultivate six Arcane Virtues, and forbidden societies embody the tension between innovation and prudence, the Necromancers condemned for denying death's meaning.
source: opera-canonica/codex-existentiae/04-de-societate-arcana/06-on-arcane-societies/README.ai.md

IV.7
slug: on-the-duties-and-customs-of-the-arcane-community
thesis: mages live by an unwritten code whose least honored duty is to non-practitioners; customs preserve identity and humility, and public memory is shaped more by bards than by archives.
source: opera-canonica/codex-existentiae/04-de-societate-arcana/07-on-the-duties-and-customs-of-the-arcane-community/README.ai.md

IV.8
slug: conclusion
thesis: the arcane order rests on little and owes its borrowed peace to non-conjurers; the narrow path between self-sufficiency and oppression is the only one known, and Science's effect on it remains open.
source: opera-canonica/codex-existentiae/04-de-societate-arcana/conclusion/README.ai.md

DA.0
slug: introduction
thesis: ordered to erase Alden's name, the investigator who failed to see him preserves the case, because the entity behind the pact may not have died with him.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/introduction/README.ai.md

DA.1
slug: on-the-boy-from-the-countryside
thesis: childhood gave Alden skill, a sense of injustice and the habit of deciding rightly without accounting to anyone, but a cause shared by all does not explain what one did.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/01-on-the-boy-from-the-countryside/README.ai.md

DA.2
slug: on-the-academy
thesis: the roads taught him to answer for an error; the Academy taught him that rules have owners and left unanswered the question of who guarantees that a price falls on one man alone.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/02-on-the-academy/README.ai.md

DA.3
slug: on-the-pact
thesis: the creature openly bought his anger for the power to act without a signature; he took it as cheap and did not notice he was being asked to be the land.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/03-on-the-pact/README.ai.md

DA.4
slug: on-the-promising-investigator
thesis: an institution that holds proof and prefers advantage dissolves authorship as surely as an anti-mage, and Alden learned from it to know the truth first and justify it later.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/04-on-the-promising-investigator/README.ai.md

DA.5
slug: on-the-fires
thesis: eight fires forced a blocked justice to act, and the uncomfortable truth that it had worked shaped everything Alden did afterwards.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/05-on-the-fires/README.ai.md

DA.6
slug: on-the-investigator-of-his-own-crimes
thesis: paid to look for himself, Alden produced real justice by hidden means and came to govern the courts as the man he hated had done.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/06-on-the-investigator-of-his-own-crimes/README.ai.md

DA.7
slug: on-the-dead
thesis: killings that began with the unpunished guilty ended in the friend who asked before accusing, by a calculation the institution itself had taught.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/07-on-the-dead/README.ai.md

DA.8
slug: on-the-archmage-and-the-family
thesis: lawful power let Alden do openly what crime had sought, but the starved creature turned his judgment against the innocent and then toward his family, while Marcian knew and could not prove it.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/08-on-the-archmage-and-the-family/README.ai.md

DA.9
slug: on-the-surrender
thesis: he surrendered to be kept away from those he loved; the only proof against him was the evidence he had been taught not to destroy.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/09-on-the-surrender/README.ai.md

DA.10
slug: on-the-failed-prison
thesis: a prison made of signatures cannot hold a gift that erases them; Alden refused both an exit he did not deserve and a use the city offered, and was allowed to leave.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/10-on-the-failed-prison/README.ai.md

DA.11
slug: on-the-sealed-door
thesis: the creature had two openings, the door and Alden; he closed both by ordinary, signed magic, escaping its hold through remorse and attention.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/11-on-the-sealed-door/README.ai.md

DA.12
slug: conclusion
thesis: the seal rests on the name the city erased, so remembering Alden without absolving him may be what keeps the door closed.
source: opera-complementaria/de-antimago/commentarii-inquisitoris/conclusion/README.ai.md

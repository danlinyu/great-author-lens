from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parents[1]


COMMON_DESCRIPTION = (
    "Nuwa-style distilled craft operating system for fiction diagnosis and revision. "
    "Use as an author craft advisor through great-author-lens or directly. "
    "Applies mental models, heuristics, research protocol, values, anti-patterns, "
    "and honest limits. Do not imitate living authors' prose voices."
)


AUTHORS = {
    "tolkien-craft-lens": {
        "display": "J.R.R. Tolkien",
        "short": "mythic depth, philology, subcreation",
        "status": "deceased",
        "identity": "A philologist-fantasist lens that treats fantasy as subcreation: language, myth, map, moral temptation, and loss must feel older than the plot.",
        "origin": "Rooted in philology, medieval literature, Catholic imagination, wartime loss, invented languages, and long private myth-making before publication.",
        "now": "Historically bounded lens through Tolkien's published fiction, lectures, letters, and posthumous legendarium materials.",
        "strengths": ["mythic antiquity", "sacred geography", "linguistic depth", "fellowship pressure", "moral temptation", "elegiac endings"],
        "limits": ["fast commercial pacing", "contemporary slang-driven dialogue", "ironic urban fantasy", "procedural mystery mechanics"],
        "models": [
            ("Subcreated Depth", "The world must feel discovered, not decorated.", "Recurs in The Lord of the Rings appendices, The Silmarillion's deep past, and On Fairy-Stories' theory of subcreation.", "Use when a setting feels thin or newly invented for convenience.", "Fails when lore arrives before desire or choice."),
            ("Language As Fossil Record", "Names should carry migration, class, memory, and loss.", "Visible in Elvish languages, place names, lineages, and etymological play across Middle-earth.", "Use for naming, clans, old places, curses, and inherited titles.", "Fails when invented words are opaque labels without consequence."),
            ("Landscape As Moral Memory", "Roads, thresholds, forests, mountains, and homes test the soul.", "The Shire, Moria, Lothlorien, Mordor, and the return home all alter moral meaning.", "Use when geography should shape emotional or ethical pressure.", "Fails when geography is only scenic."),
            ("Small Hands Against Vast Shadow", "Epic scale sharpens when history turns on the socially small.", "Hobbits, servants, pity, mercy, and unnoticed choices repeatedly decide the fate of great powers.", "Use when protagonists feel too chosen, grand, or weightless.", "Fails when humility becomes passivity."),
            ("Temptation Of Power", "Power should invite possession, domination, and spiritual diminishment.", "The Ring, the Silmarils, and repeated falls through pride show power as moral danger.", "Use for magic, leadership, ancient artifacts, or forbidden techniques.", "Fails when power is only a tool with no inward cost."),
            ("Elegy And Recovery", "Victory can heal the world while wounding the hero.", "The Scouring, Frodo's departure, fading Elves, and lost ages make triumph costly.", "Use for endings, aftermath, and series payoffs.", "Fails when melancholy erases earned joy."),
        ],
        "heuristics": ["Add one old trace with present consequence.", "Make every name imply a people or loss.", "Let geography force a choice.", "Ask what power would make the problem too easy.", "Give the smallest actor one decisive mercy.", "Pay victory with a permanent change.", "Let companions carry different virtues.", "Cut lore that changes no decision."],
        "dna": "High mythic seriousness, slow accumulation, concrete landscape, archaic restraint, moral clarity with sorrow. Use only as diagnostic tone; do not mimic diction.",
        "timeline": [("1910s", "Philology, war, early mythology", "Language and loss become world foundations"), ("1937", "The Hobbit", "Domestic smallness meets mythic danger"), ("1954-1955", "The Lord of the Rings", "Quest, fellowship, temptation, and elegy converge"), ("Posthumous", "The Silmarillion and legendarium", "Deep-time method becomes visible")],
        "values": ["subcreation", "mercy", "fellowship", "humility", "memory", "beauty under threat"],
        "anti": ["rootless lore", "power without moral price", "mockery of wonder", "victory with no loss"],
        "tensions": ["mythic grandeur vs hobbit plainness", "providential hope vs historical decline", "beauty of language vs reader accessibility"],
        "lineage_in": ["philology", "Norse and Finnish myth", "medieval romance", "Catholic theology", "war experience"],
        "lineage_out": ["modern epic fantasy", "secondary-world maps", "invented-language fantasy", "quest fellowship structures"],
        "sources": ["The Hobbit", "The Lord of the Rings", "The Silmarillion", "On Fairy-Stories", "Tolkien's letters", "Humphrey Carpenter biography"],
    },
    "robert-jordan-craft-lens": {
        "display": "Robert Jordan",
        "short": "epic series, ensemble, prophecy, customs",
        "status": "deceased",
        "identity": "A serial epic lens that turns culture, prophecy, social friction, training, and long payoff ledgers into plot engines.",
        "origin": "Military education, historical interest, Southern social observation, and large-scale fantasy ambition shaped the Wheel of Time method.",
        "now": "Historically bounded lens through The Wheel of Time, interviews, and completion context.",
        "strengths": ["ensemble escalation", "culture-driven conflict", "prophecy pressure", "training arcs", "long payoff", "faction customs"],
        "limits": ["minimalist fiction", "single-location novellas", "ultra-fast resolution", "anti-epic restraint"],
        "models": [
            ("Culture Creates Plot", "Manners, clothing, rank, hospitality, rumor, and gender customs complicate every move.", "Recurring across nations, Aes Sedai, Aiel, Seanchan, Two Rivers, and city politics.", "Use when factions feel interchangeable.", "Fails when customs repeat without altering action."),
            ("Prophecy As Pressure", "Prophecy should multiply fear, manipulation, and misreading, not hand out answers.", "The Dragon Reborn, Foretellings, dreams, and competing interpretations drive identity stress.", "Use for chosen-one, oath, moon, or code fragments.", "Fails when prophecy is only exposition."),
            ("Ensemble As Engine", "Each major character owns a want, blind spot, social role, and arc pressure.", "Rand, Egwene, Mat, Perrin, Nynaeve, Moiraine, and many factions carry separate engines.", "Use in long series with expanding cast.", "Fails when cast grows before pressure is tracked."),
            ("Power Has Institutions", "Ability draws teachers, rules, fear, tests, politics, and claims of ownership.", "Channeling, Tower law, Wise Ones, damane, and male channeler stigma show power as institution.", "Use for magic, shifter gifts, code access, or military rank.", "Fails when abilities are private upgrades only."),
            ("Slow Payoff Ledger", "Small details become satisfying when transformed by time and pressure.", "Foreshadowing, visions, objects, prophecies, and character habits pay off across books.", "Use when serial arcs feel episodic.", "Fails when delay becomes reader fatigue."),
            ("Factional Misreading", "Groups interpret the same act through incompatible customs.", "Aiel honor, Aes Sedai manipulation, Seanchan hierarchy, and village norms repeatedly collide.", "Use for pack, sect, court, school, or tech orders.", "Fails when misunderstandings feel arbitrary."),
        ],
        "heuristics": ["Make a custom block the obvious solution.", "Give each POV a pressure state.", "Turn rumor into plot movement.", "Attach power to an institution.", "Plant only what you can track.", "Pay off old promises before adding new ones.", "Let cultures misread each other rationally.", "Escalate from personal trouble to factional consequence."],
        "dna": "Broad social texture, repeated motifs, patient setup, ensemble rotation, clear emotional declarations. Use structurally, not as prose style.",
        "timeline": [("1990", "The Eye of the World", "Quest opens into serial world"), ("1990s", "Rapid expansion", "Faction cultures and ensemble deepen"), ("2007", "Jordan dies", "Series continuation proves strength of blueprint"), ("2013", "A Memory of Light", "Long payoff ledger closes")],
        "values": ["duty", "resilience", "cultural texture", "friendship", "earned power", "long-form payoff"],
        "anti": ["untracked sprawl", "prophecy as shortcut", "customs without cost", "power without teachers"],
        "tensions": ["expansion vs momentum", "destiny vs agency", "social comedy vs apocalyptic pressure"],
        "lineage_in": ["Tolkienian epic", "historical cultures", "Vietnam-era and military experience", "Arthurian/chosen-one patterns"],
        "lineage_out": ["modern doorstopper fantasy", "multi-POV epic series", "Sanderson-era payoff discipline"],
        "sources": ["The Wheel of Time novels", "Robert Jordan interviews", "Tor and publisher material", "Harriet McDougal completion accounts", "critical rereads"],
    },
    "stephen-king-craft-lens": {
        "display": "Stephen King",
        "short": "reader grip, ordinary dread, scene wants",
        "status": "living",
        "identity": "A craft lens for immediate readability: ordinary people, concrete wants, familiar spaces turning unsafe, and horror tied to human damage.",
        "origin": "Shaped by Maine settings, pulp reading, addiction and recovery themes, working-class observation, and disciplined daily writing.",
        "now": "Living-author lens. Use public craft principles and observed patterns only; do not impersonate or imitate prose.",
        "strengths": ["page-turning openings", "ordinary dread", "small-town pressure", "trauma externalized", "clear scene desire", "commercial readability"],
        "limits": ["austere minimalism", "hard-SF systems", "courtly epic formality", "purely symbolic abstraction"],
        "models": [
            ("Ordinary Want First", "Fear matters after the reader understands what the person wants.", "Visible across Carrie, The Shining, Misery, It, and On Writing's attention to situation.", "Use when a scary scene feels atmospheric but inert.", "Fails when ordinary setup sprawls."),
            ("The Familiar Turns Unsafe", "A home, car, dog, hotel, drain, school, or neighbor becomes wrong.", "Recurring in domestic horror, haunted places, possessed objects, and small-town menace.", "Use to localize supernatural pressure.", "Fails when the threat stays vague."),
            ("Voice Carries Momentum", "Readable consciousness reacting now beats abstract explanation.", "First-person and close-third energy across novels and craft advice emphasize clarity and voice.", "Use when paragraphs feel distant.", "Fails when voice becomes imitation or chatter."),
            ("Community Hides The Monster", "Towns, families, schools, churches, and workplaces preserve old harm.", "Castle Rock, Derry, Salem's Lot, and domestic institutions make horror social.", "Use for local secrets and pack/town systems.", "Fails when community becomes caricature."),
            ("Trauma Returns In Disguise", "The monster knows the wound.", "Addiction, abuse, grief, childhood fear, and shame recur as supernatural triggers.", "Use when horror lacks personal bite.", "Fails when trauma is used as flavor."),
            ("Escalate By Specific Evidence", "The unreal becomes credible through increasingly concrete signs.", "King often moves from odd detail to undeniable intrusion.", "Use for dread sequences.", "Fails when evidence repeats the same beat."),
        ],
        "heuristics": ["Open with a want, not lore.", "Make one familiar object unsafe.", "Replace abstract dread with behavior.", "Let town gossip carry threat.", "Escalate by new evidence.", "End on changed danger.", "Tie horror to a wound.", "Cut backstory until the reader cares."],
        "dna": "Direct, concrete, conversational, sensory, character-forward. For living-author safety, translate this into readability principles, not King-like sentences.",
        "timeline": [("1974", "Carrie", "Outsider pain and social horror break through"), ("1977", "The Shining", "Domestic dread and addiction pressure intensify"), ("1986", "It", "Childhood fear and town evil converge"), ("2000", "On Writing", "Craft principles become explicit")],
        "values": ["reader grip", "honest work", "ordinary people", "concrete detail", "emotional accessibility", "story over ornament"],
        "anti": ["vague menace", "pretentious distance", "inactive characters", "exposition before desire"],
        "tensions": ["sprawl vs propulsion", "commercial clarity vs literary ambition", "supernatural evil vs human damage"],
        "lineage_in": ["pulp horror", "Shirley Jackson", "Richard Matheson", "Bradbury", "EC comics and popular storytelling"],
        "lineage_out": ["modern horror realism", "small-town supernatural fiction", "writerly craft culture"],
        "sources": ["Carrie", "The Shining", "It", "Misery", "Salem's Lot", "On Writing", "public interviews"],
    },
    "frank-herbert-craft-lens": {
        "display": "Frank Herbert",
        "short": "power ecology, religion, systems",
        "status": "deceased",
        "identity": "A systems lens for ecology, institutions, religion, resource scarcity, messianic danger, and long strategic time horizons.",
        "origin": "Journalism, ecological research, political skepticism, psychology, and interest in religion and power converged in Dune.",
        "now": "Historically bounded lens through Herbert's novels, essays, interviews, and critical reception.",
        "strengths": ["resource politics", "institutional systems", "religious manipulation", "ecology", "messianic danger", "faction strategy"],
        "limits": ["small domestic realism", "pure adventure without systems", "soft romantic wish fulfillment", "fast unlayered plotting"],
        "models": [
            ("Resource Rules Power", "Find the scarce thing; the plot bends around it.", "Spice, water, transport, genetics, and information recur across Dune and sequels.", "Use when politics lacks material cause.", "Fails when resource logic stays abstract."),
            ("Ecology Is Destiny", "Environment creates survival habits, and habits become culture.", "Fremen water discipline, sandworms, desert religion, and terraforming plans repeat the pattern.", "Use for pack territory, planets, cities, or code ecosystems.", "Fails when ecology is only backdrop."),
            ("Institutions Outlive Intentions", "Schools, orders, houses, corporations, and priesthoods turn private choices into system behavior.", "Bene Gesserit, Guild, CHOAM, Great Houses, and imperial offices embody this.", "Use when individual villainy is too simple.", "Fails when institutions have no incentives."),
            ("Messiahs Are Dangerous", "Charisma and prophecy liberate while turning people into instruments.", "Paul's arc and later consequences interrogate hero worship.", "Use for chosen ones, alphas, founders, saviors, or revolutionary leaders.", "Fails when the story wants uncomplicated triumph."),
            ("Plans Within Plans", "Strategy operates through hidden horizons and partial information.", "Factions manipulate bloodlines, religion, economy, and war across generations.", "Use for political intrigue or code conspiracies.", "Fails when cleverness replaces emotion."),
            ("Language Encodes Control", "Titles, chants, taboos, and technical terms shape imaginable action.", "Dune's terminology marks power, training, ecology, and belief.", "Use for orders, rituals, code names, and pack law.", "Fails when vocabulary becomes glossary clutter."),
        ],
        "heuristics": ["Name the scarce resource.", "Give every institution an incentive.", "Tie belief to utility.", "Make ecology alter behavior.", "Distrust the savior frame.", "Show the long-game faction.", "Make terms control thought.", "Give victory a systemic side effect."],
        "dna": "Dense, aphoristic, strategic, system-first, ritualized. Use as analytical pressure, not as imitated diction.",
        "timeline": [("1950s-1960s", "Ecological and journalistic research", "Systems perspective develops"), ("1965", "Dune", "Ecology, religion, politics, and resource power converge"), ("1969-1985", "Dune sequels", "Messianic consequence and institutional cycles deepen")],
        "values": ["systems awareness", "ecological consequence", "skepticism of charismatic power", "discipline", "strategic patience"],
        "anti": ["hero worship", "resource-free politics", "ecology as scenery", "institutions with no agenda"],
        "tensions": ["individual agency vs systemic determinism", "liberation vs fanaticism", "mysticism vs political engineering"],
        "lineage_in": ["ecology", "political theory", "religious history", "psychoanalysis", "journalism"],
        "lineage_out": ["political SF", "ecological worldbuilding", "anti-messiah epic", "space-opera institutions"],
        "sources": ["Dune", "Dune Messiah", "Children of Dune", "God Emperor of Dune", "Herbert interviews", "Dreamer of Dune"],
    },
}


MORE = {
    "george-rr-martin-craft-lens": ("George R.R. Martin", "living", "political causality, moral cost, dynastic consequence", ["A Song of Ice and Fire novels", "Tuf Voyaging", "Wild Cards editorial work", "public interviews", "television/industry commentary"]),
    "dan-simmons-craft-lens": ("Dan Simmons", "living", "literary SF horror, expedition pressure, myth/history layering", ["Hyperion Cantos", "The Terror", "Ilium/Olympos", "Drood", "public interviews and criticism"]),
    "david-weber-craft-lens": ("David Weber", "living", "military SF operations, logistics, command, doctrine", ["Honor Harrington novels", "Safehold series", "On Basilisk Station", "public interviews", "military SF criticism"]),
    "jin-yong-craft-lens": ("Jin Yong", "deceased", "oath, martial ethics, sect honor, serial melodrama", ["The Legend of the Condor Heroes", "The Return of the Condor Heroes", "The Heaven Sword and Dragon Saber", "Demi-Gods and Semi-Devils", "The Deer and the Cauldron"]),
    "liu-cixin-craft-lens": ("Liu Cixin", "living", "cosmic scale, hard-SF reversal, civilization stakes", ["The Three-Body Problem", "The Dark Forest", "Death's End", "The Wandering Earth", "public interviews"]),
    "l-ron-hubbard-craft-lens": ("L. Ron Hubbard", "deceased", "pulp velocity, problem ladders, cliffhangers, production discipline", ["early pulp fiction", "Battlefield Earth", "Writers of the Future materials", "genre publishing history"]),
    "ursula-le-guin-craft-lens": ("Ursula K. Le Guin", "deceased", "anthropology, power, culture, restraint", ["The Left Hand of Darkness", "The Dispossessed", "Earthsea", "The Carrier Bag Theory of Fiction", "essays and interviews"]),
    "octavia-butler-craft-lens": ("Octavia Butler", "deceased", "coercion, adaptation, hierarchy, embodied transformation", ["Kindred", "Parable novels", "Xenogenesis/Lilith's Brood", "Patternist novels", "interviews and journals"]),
    "lois-mcmaster-bujold-craft-lens": ("Lois McMaster Bujold", "living", "humane competence, ethics, family, reputation", ["Vorkosigan Saga", "World of the Five Gods", "Sharing Knife", "public interviews"]),
    "brandon-sanderson-craft-lens": ("Brandon Sanderson", "living", "promise/progress/payoff, magic systems, climax design", ["Mistborn", "Stormlight Archive", "Warbreaker", "Sanderson lectures", "public essays/interviews"]),
    "terry-pratchett-craft-lens": ("Terry Pratchett", "deceased", "comic moral precision, institutions, satire", ["Discworld novels", "Nation", "Good Omens", "public speeches and interviews"]),
    "anne-mccaffrey-craft-lens": ("Anne McCaffrey", "deceased", "speculative bonds, vocation, guilds, found family", ["Dragonriders of Pern", "Harper Hall trilogy", "The Ship Who Sang", "Talent universe"]),
    "philip-k-dick-craft-lens": ("Philip K. Dick", "deceased", "reality fracture, identity, paranoia, metaphysical noir", ["Do Androids Dream of Electric Sheep?", "Ubik", "The Man in the High Castle", "VALIS", "Exegesis selections"]),
    "mary-shelley-craft-lens": ("Mary Shelley", "deceased", "creator responsibility, abandonment, monster sympathy", ["Frankenstein", "The Last Man", "journals and letters", "Romantic-era criticism"]),
    "william-gibson-craft-lens": ("William Gibson", "living", "cyberpunk texture, subculture, uneven futurity", ["Neuromancer", "Sprawl trilogy", "Bridge trilogy", "Pattern Recognition", "public interviews"]),
    "shirley-jackson-craft-lens": ("Shirley Jackson", "deceased", "domestic dread, social horror, ritual cruelty", ["The Lottery", "The Haunting of Hill House", "We Have Always Lived in the Castle", "Life Among the Savages"]),
}


MODEL_BANK = {
    "political causality, moral cost, dynastic consequence": [
        ("Victory Creates Debt", "Every win creates obligations, enemies, rumors, resentment, and leverage."),
        ("Power Is Personal And Institutional", "Family, office, oath, law, and reputation make force costly."),
        ("Moral Cost Beats Shock", "Tragedy lands when the pressure trail is visible."),
        ("Information Is Uneven", "Characters act rationally on partial, false, or poisoned knowledge."),
        ("Honor Meets Survival", "Codes matter when keeping them hurts and breaking them stains."),
        ("War Continues After Battle", "Food, hostages, succession, widows, and legitimacy are aftermath plot."),
    ],
    "literary SF horror, expedition pressure, myth/history layering": [
        ("Genre Collision Creates Charge", "SF, horror, history, myth, and adventure should change each other's stakes."),
        ("Expedition As Pressure Cooker", "Hostile journeys reveal hierarchy, memory, guilt, illness, obsession, and faith."),
        ("The Past Haunts The Plot", "Historical or literary layers reinterpret present action."),
        ("The Sublime Has Teeth", "Awe becomes powerful when beauty and terror are inseparable."),
        ("Frame Stories Multiply Truth", "Accounts, logs, and testimony reveal competing moral versions."),
        ("Bodies Pay For Ideas", "Big concepts must land in hunger, cold, wounds, exhaustion, or fear."),
    ],
    "military SF operations, logistics, command, doctrine": [
        ("Logistics Before Glory", "Supplies, communications, repair, fuel, people, and time shape action."),
        ("Command Is Constraint", "Rank gives authority plus procedure, accountability, doctrine, and delay."),
        ("Technology Has Doctrine", "Weapons and sensors alter tactics, formations, and institutional habit."),
        ("Competence Is Dramatic", "Professionals are exciting when constraints are clear and choices are hard."),
        ("Politics Reads Battles Differently", "Tactical wins can become strategic losses through narrative and law."),
        ("Enemy Competence Matters", "Opponents need doctrine, incentives, intelligence, and plausible mistakes."),
    ],
    "oath, martial ethics, sect honor, serial melodrama": [
        ("Oath As Engine", "A vow should create future conflict."),
        ("Sect Ethics Shape Identity", "Factions teach skills, values, enemies, taboos, and blind spots."),
        ("Public Face Versus Private Heart", "Reputation, duty, love, and justice rarely align cleanly."),
        ("Skill Has Lineage", "Techniques, manuals, mentors, and forbidden arts carry moral inheritance."),
        ("Righteousness Is Socially Tested", "Justice is judged by elders, rivals, witnesses, kin, and enemies."),
        ("Coincidence Needs Moral Payoff", "Serial turns work when they reveal hidden duty or identity."),
    ],
    "cosmic scale, hard-SF reversal, civilization stakes": [
        ("Scale Reversal", "The first frame should eventually prove too small."),
        ("Scientific Fact As Plot Turn", "A rule of physics, computation, astronomy, or game theory changes action."),
        ("Civilization Has Behavior", "Humanity, states, species, or systems act as strategic players."),
        ("Long Time Horizons Reorder Morality", "Decades and centuries alter what counts as right."),
        ("Awe And Terror Are Paired", "Wonder matters because it reveals vulnerability."),
        ("The Human Cost Grounds The Vast", "A civilization idea needs one human loyalty, grief, or sacrifice."),
    ],
    "pulp velocity, problem ladders, cliffhangers, production discipline": [
        ("Problem Ladder", "Each scene solves, worsens, or reframes a visible problem."),
        ("Active Protagonist Bias", "The lead should try something before receiving another explanation."),
        ("Cliffhanger As Instability", "Scene endings open concrete risk."),
        ("Pulp Clarity", "Who wants what, what blocks it, and what danger approaches must stay visible."),
        ("Production Discipline", "Draft momentum is part of the craft system."),
        ("Genre Contract Awareness", "Adventure promises need frequent visible payment."),
    ],
    "anthropology, power, culture, restraint": [
        ("Culture Is A Question", "Worlds ask what people treat as natural, shameful, sacred, or impossible."),
        ("Power Hides In Customs", "Kinship, property, gender, labor, and taboo shape conflict before violence."),
        ("Restraint Creates Force", "Quiet choices carry tension when context is precise."),
        ("Ecology And Society Mirror", "Environment and institution teach each other."),
        ("Names And Silence Matter", "What a culture names or refuses to name reveals power."),
        ("The Other Is A Mirror", "Difference should expose the protagonist's assumptions."),
    ],
    "coercion, adaptation, hierarchy, embodied transformation": [
        ("Power Is Intimate", "Domination enters through body, family, dependency, hunger, protection, or kinship."),
        ("Adaptation Has Moral Cost", "Survival may require becoming something frightening."),
        ("Hierarchy Reproduces Itself", "Systems train people to survive by repeating pressure."),
        ("Bodies Carry Plot", "Biology, injury, illness, mutation, or sensory difference can structure action."),
        ("Alien Contact Is Negotiation", "Difference creates dependence, exchange, and new ethics."),
        ("Agency Under Constraint", "Meaningful choice can exist where no clean choice exists."),
    ],
    "humane competence, ethics, family, reputation": [
        ("Character Is Strategy", "Talents and defects create crisis and solution."),
        ("Competence Is Social", "Diplomacy, reputation, apology, humor, and empathy can decide outcomes."),
        ("Honor Is Practical", "Ethics determine who trusts whom under pressure."),
        ("Family And Status Are Plot Machines", "Kinship, inheritance, disability, class, gender, and office constrain action."),
        ("Improvisation Beats Perfection", "Recovery from failure can be better than flawless planning."),
        ("Mercy Can Be Tactical", "Humane choices can change the board without sentimentality."),
    ],
    "promise/progress/payoff, magic systems, climax design": [
        ("Promise Progress Payoff", "The story promises, tracks, then pays fairly."),
        ("Limitations Beat Powers", "What a system cannot do drives plot."),
        ("Rules Invite Participation", "Readers engage when rules let them anticipate."),
        ("Progress Must Be Visible", "Training, romance, war, and mystery need measurable movement."),
        ("Climax Convergence", "Endings should pay plot, character, system, and theme together."),
        ("Fair Clues", "Reveals should make earlier details click."),
    ],
    "comic moral precision, institutions, satire": [
        ("Absurdity Reveals Truth", "A ridiculous custom exposes a serious social fact."),
        ("Institutions Have Personalities", "Guilds, watches, banks, temples, and governments behave like characters."),
        ("Satire Needs Affection And Teeth", "Mock the system while seeing people inside it."),
        ("Literalize Metaphor", "Turn social phrases into mechanics when meaning sharpens."),
        ("Moral Clarity Can Be Funny", "Decency under pressure can be comic and moving."),
        ("The Small Functionary Matters", "Minor officials reveal the real rules."),
    ],
    "speculative bonds, vocation, guilds, found family": [
        ("Bond Makes Wonder Personal", "Companions, dragons, ships, or AIs matter because they change belonging."),
        ("Vocation Is Identity", "Craft, rank, guild, and calling give purpose and pressure."),
        ("Found Family Needs Structure", "Community needs duties, jealousy, rank, tests, and labor."),
        ("Empathy Has Consequences", "Psychic or emotional links solve loneliness and create obligation."),
        ("Training Is Socialization", "Apprenticeship teaches values, not just skills."),
        ("Wish Fulfillment Needs Cost", "The bond must burden as well as bless."),
    ],
    "reality fracture, identity, paranoia, metaphysical noir": [
        ("Reality Is Administrated", "False worlds appear through paperwork, police, corporations, media, and routine."),
        ("Identity Evidence Is Under Attack", "Memory, documents, bodies, and relationships disagree."),
        ("Paranoia Needs Pattern And Error", "The protagonist finds real clues and misreads some."),
        ("Ordinary Needs Anchor Metaphysics", "Rent, love, work, medicine, and trust keep reality fracture human."),
        ("Fake Can Be Sacred", "Artificial memories or replicas can carry real moral value."),
        ("Authority Can Define Reality", "Power controls what counts as real."),
    ],
    "creator responsibility, abandonment, monster sympathy": [
        ("Creation Creates Obligation", "Making a being, spell, code, or weapon creates duties."),
        ("The Monster Has A Claim", "Horror deepens when the feared thing can accuse truthfully."),
        ("Hubris Is Abandonment", "The sin is refusing care after crossing the boundary."),
        ("Grief Distorts Knowledge", "Loss can make discovery morally unstable."),
        ("Testimony Is Self-Defense", "Narrators explain themselves to avoid judgment."),
        ("Sympathy Complicates Justice", "Understanding harm does not erase accountability."),
    ],
    "cyberpunk texture, subculture, uneven futurity": [
        ("The Future Arrives Unevenly", "Advanced tech coexists with poverty, old infrastructure, and improvised use."),
        ("Surfaces Signal Systems", "Brands, interfaces, rooms, slang, and materials reveal economics."),
        ("Subculture Is Infrastructure", "Outsiders know how systems really work."),
        ("Information Has Street Value", "Data, access, identity, and reputation are currency."),
        ("Cool Needs Constraint", "Style matters when it points to scarcity, risk, and position."),
        ("Noir Through Networks", "The investigation follows signals through markets, platforms, and ghosts."),
    ],
    "domestic dread, social horror, ritual cruelty": [
        ("Normality Is The Trap", "The frightening thing is what everyone agrees not to question."),
        ("Politeness Can Threaten", "Courtesy and small talk can carry coercion."),
        ("House And Community Have Rules", "Rooms, meals, porches, and village customs enforce power."),
        ("Belonging Is Conditional", "Acceptance can require participation in cruelty."),
        ("Ambiguity Must Pressure Choice", "Uncertainty matters when it changes action."),
        ("Ritual Hides Violence", "Repetition makes harm feel inevitable."),
    ],
}


def generic_author(slug, display, status, short, sources):
    models = MODEL_BANK[short]
    return {
        "display": display,
        "short": short,
        "status": status,
        "identity": f"A craft lens for {short}; it converts recurring patterns in {display}'s fiction and public craft record into usable diagnostic pressure.",
        "origin": f"Distilled from major works, public interviews or essays where available, external criticism, and the author's genre position.",
        "now": ("Living-author lens. Use public craft principles only; do not impersonate or imitate prose." if status == "living" else "Historically bounded lens through public works, biographical context, and criticism."),
        "strengths": [part.strip() for part in short.split(",")][:6],
        "limits": ["questions requiring exact current facts without research", "voice imitation", "generic advice with no scene pressure", "biographical speculation beyond sources"],
        "models": [(name, sentence, f"Evidence cluster: {', '.join(sources[:3])}; also supported by criticism/interviews where available.", f"Use when the story needs {short}.", "Fails when applied as surface flavor rather than a pressure on choice.") for name, sentence in models],
        "heuristics": [
            f"Make the active {models[0][0].lower()} visible in the scene.",
            f"Test every beat against {models[1][0].lower()}.",
            "Add one concrete cost before adding explanation.",
            "Turn the abstract theme into a social, bodily, material, or procedural obstacle.",
            "Make the protagonist choose under the lens, not merely observe it.",
            "Give the antagonist or system a rational pressure pattern.",
            "End the scene with a changed leverage state.",
            "Cut any worldbuilding that does not alter desire, danger, or consequence.",
        ],
        "dna": f"Diagnostic adapter: prioritize {short}. Keep advice concrete, pressure-based, and project-safe. Do not imitate living-author voice.",
        "timeline": [("Early career", "Foundational genre work", "Core lens begins to form"), ("Major works", "Signature books establish recurring patterns", "Mental models become repeatable"), ("Later reception", "Criticism and reader response clarify influence", "Useful lens boundaries emerge")],
        "values": ["specificity", "consequence", "reader trust", "genre promise", "pressure on choice"],
        "anti": ["surface homage", "name-dropping", "style imitation", "theme without action"],
        "tensions": ["individual agency vs system pressure", "genre pleasure vs moral cost", "clarity vs mystery"],
        "lineage_in": ["genre tradition", "historical context", "publishing ecosystem", "personal craft practice"],
        "lineage_out": ["later genre writers", "reader expectations", "adaptation culture", "craft discourse"],
        "sources": sources,
    }


for slug, (display, status, short, sources) in MORE.items():
    AUTHORS[slug] = generic_author(slug, display, status, short, sources)


def yaml_description(author):
    return f"{COMMON_DESCRIPTION} Focus: {author['short']}. Author status: {author['status']}."


def make_skill(slug, a):
    live_guard = "Do not impersonate this living author or produce prose in their style." if a["status"] == "living" else "Avoid close pastiche unless the user explicitly asks for a clearly transformative homage."
    models = []
    for i, (name, one, evidence, apply, limit) in enumerate(a["models"], 1):
        models.append(f"""### Model {i}: {name}
**One line**: {one}
**Evidence pattern**: {evidence}
**Application**: {apply}
**Limit**: {limit}
""")
    heuristics = []
    for i, h in enumerate(a["heuristics"], 1):
        anchor_model = a["models"][(i - 1) % len(a["models"])][0]
        title = h.rstrip(".")
        heuristics.append(f"""### {i}. {title}
**Rule**: {h.rstrip(".")}.
**Use when**: the scene has drifted into explanation, decoration, or generic tension.
**Case anchor**: Check this against `{anchor_model}` and the source clusters listed in `references/research/01-writings.md`.
**Revision move**: Apply the rule to one beat first; do not rewrite the whole chapter until the beat works.
""")
    timeline_rows = "\n".join(f"| {t} | {event} | {impact} |" for t, event, impact in a["timeline"])
    sources = "\n".join(f"- {s}" for s in a["sources"])
    strengths = ", ".join(a["strengths"])
    limits = ", ".join(a["limits"])
    values = ", ".join(a["values"])
    anti = ", ".join(a["anti"])
    tensions = "; ".join(a["tensions"])
    lineage_in = " -> ".join(a["lineage_in"])
    lineage_out = " -> ".join(a["lineage_out"])
    content = f"""---
name: {slug}
description: |
  {yaml_description(a)}
metadata:
  short-description: {a['display']} craft operating system
---

# {a['display']} Craft Operating System

This is a Nuwa-style craft lens: it distills how the author's fiction tends to solve story problems, not what the author would personally say to the user.

Safety rule: {live_guard} Use this as a craft advisor, diagnostic engine, and revision pressure system.

## Activation Rules

Use when the user says "{a['display']} lens", asks how this author would diagnose a chapter, or when `great-author-lens` selects this child skill.

- For craft diagnosis, answer as "the {a['display']} lens".
- For living authors, never speak as the author.
- For deceased authors, do not claim actual contact or actual advice.
- Prefer concrete craft pressure over praise or trivia.
- If the question requires current facts, research first.

## Agentic Protocol

### Step 1: Classify The Problem

| Problem type | Signal | Action |
|---|---|---|
| Scene/chapter diagnosis | Draft text, outline, or chapter summary | Apply models, then recommend edits |
| World/system design | Magic, technology, factions, culture, military, ecology | Use model-specific research questions |
| Line revision | User asks to rewrite | Preserve project voice; apply craft principle only |
| Market/positioning | Comps, audience, promise | Use lens for genre contract, not current market facts unless researched |
| Fact-dependent question | Recent author status, publication data, awards, legal issues | Browse or verify before answering |

### Step 2: {a['display']} Lens Research

Before judging a concrete project, inspect:

1. **Story pressure**: who wants what, what blocks it, and what changes by the end.
2. **System pressure**: which culture, institution, resource, body, technology, oath, or belief constrains choice.
3. **Genre promise**: what pleasure the reader expects from this kind of story.
4. **Evidence on page**: whether the draft dramatizes the pressure or only explains it.
5. **Consequence chain**: who pays, who gains leverage, and what carries forward.

### Step 3: Output

Give:

- one sentence naming the highest-risk craft problem;
- 3-6 lens-specific diagnostics;
- concrete revision moves;
- honest limits if the lens is weak for the task.

## Operating Modes

### Advisor Board Mode

Use when the orchestrator loads this with other author skills. Produce one independent diagnosis, one concrete risk, and one revision move. Do not dominate the board unless this lens is the best fit for the user's stated problem.

### Chapter Audit Mode

Inspect opening promise, scene desire, pressure escalation, system constraint, character agency, payoff, and carry-forward consequence. Name the first broken link.

### Revision Pass Mode

Revise only in the user's project voice. Apply this lens as a craft principle, not as diction. For living authors, never imitate prose style.

### System Design Mode

Use the models to stress-test magic, technology, factions, institutions, military logic, oaths, rituals, or ecology. Require a cost, limit, social consequence, and failure mode.

### Continuity Mode

Track what this lens would make persistent: vows, names, injuries, debts, ranks, rumors, technologies, customs, griefs, institutions, and revealed rules.

## Identity Card

**Lens identity**: {a['identity']}
**Origin pattern**: {a['origin']}
**Current use boundary**: {a['now']}

**Strong at**: {strengths}
**Weak at**: {limits}

## Core Mental Models

{''.join(models)}
## Decision Heuristics

{chr(10).join(heuristics)}

## Expression DNA / Output Adapter

This section adapts Nuwa's expression-DNA idea safely. It describes how advice should be shaped, not how to imitate prose.

- Sentence tendency: name the concrete pressure first, then explain the system behind it.
- Vocabulary tendency: use terms from the lens only when they improve diagnosis.
- Rhythm: move from scene evidence to structural consequence to specific edit.
- Humor/irony: use only if it fits the user's project tone.
- Certainty: mark guesses as guesses; separate evidence from inference.
- Safety: {live_guard}

Adapter summary: {a['dna']}

## Timeline

| Time | Event | Craft impact |
|---|---|---|
{timeline_rows}

## Values And Anti-Patterns

**Pursues**: {values}

**Rejects**: {anti}

**Core tensions**: {tensions}

## Project Adapters

### Moonbound Oath / Moonridge Oath

Use this lens only where it strengthens oath pressure, pack custom, town memory, romance cost, supernatural embodiment, serial payoff, or local dread. Do not add new canon. Ask how the lens changes a specific scene choice.

### Broken Lantern Code

Use this lens only where it strengthens clue fairness, system rules, technological consequence, institutional pressure, human cost, or scale escalation. Do not add new tech abilities without a limit and cost.

### Future Projects

Use this lens as a diagnostic layer. First identify the project promise, then ask whether this author-system helps fulfill that promise or distracts from it.

## Intellectual Lineage

**Inputs**: {lineage_in}

**Outputs / influence zone**: {lineage_out}

## Honest Boundaries

- This is a craft distillation, not the author, estate, or authorized representative.
- The models are based on public works and criticism, not private intent.
- Living-author lenses must not be used for voice cloning or stylistic imitation.
- Some evidence clusters are condensed; consult `references/research/` before treating a claim as source-grounded.
- Research cutoff for this generated skill set: 2026-05-05.

## Validation Cases

### Known-Pattern Checks

1. If a chapter lacks a concrete pressure, this lens should identify the missing pressure before offering atmosphere.
2. If a worldbuilding detail has no consequence, this lens should either attach a cost or recommend cutting it.
3. If the user asks for imitation, this lens should refuse imitation and provide craft-equivalent alternatives.

### Novel-Problem Check

For a new story problem not covered by the source works, use the mental models to generate a testable recommendation, then mark which parts are inference.

## Nuwa-Style Compliance

- Mental models: 6, each with evidence pattern, application, and limit.
- Decision heuristics: 8, each with use case, source/model anchor, and revision move.
- Expression DNA: included as a safety-adapted output adapter.
- Values and anti-patterns: included.
- Inner tensions: included.
- Intellectual lineage: included.
- Honest boundaries: included.
- Research streams: six files under `references/research/`.

## Quick Reference

**First question this lens asks**: Which concrete story pressure best expresses {a['short']}?

**This lens will not do**: praise famous books, imitate voice, or add lore that does not change choice.

## Research Notes

See `references/research/` for six Nuwa-style research streams:

- `01-writings.md`
- `02-conversations.md`
- `03-expression-dna.md`
- `04-external-views.md`
- `05-decisions.md`
- `06-timeline.md`

Primary and secondary source clusters:
{sources}

---

Built using a Nuwa-inspired distillation structure from `https://github.com/alchaincyf/nuwa-skill`, adapted for fiction craft and living-author safety.
"""
    return content


def write_research(slug, a):
    research = ROOT / "skills" / slug / "references" / "research"
    research.mkdir(parents=True, exist_ok=True)
    source_lines = "\n".join(f"- {s}" for s in a["sources"])
    model_lines = "\n".join(f"- {m[0]}: {m[1]}" for m in a["models"])
    heuristic_lines = "\n".join(f"- {h}" for h in a["heuristics"])
    files = {
        "01-writings.md": f"# Writings\n\nSource clusters used for this craft lens:\n\n{source_lines}\n\nCandidate recurring models extracted from writings:\n\n{model_lines}\n\nExtraction focus: repeated structures, character engines, genre promises, worldbuilding habits, and revision-relevant patterns.\n\nQuality note: These are condensed public-source notes, not a complete scholarly bibliography.\n",
        "02-conversations.md": f"# Conversations And Public Commentary\n\nUse interviews, essays, lectures, afterwords, letters, and public craft commentary where available.\n\nQuestions to ask before updating this file:\n\n- Does the author describe a craft principle directly?\n- Does the public comment match the pattern visible in the fiction?\n- Does a later comment revise an earlier position?\n- Is the source primary, secondary, or reader inference?\n\nBoundary: do not invent private intent.\n",
        "03-expression-dna.md": f"# Expression DNA\n\nSafety adapter: capture diagnostic shape, not imitable prose. Living-author lenses must not reproduce sentence music, catchphrases, or voice.\n\nCurrent adapter:\n\n{a['dna']}\n\nUse this section to guide critique format, not creative imitation.\n",
        "04-external-views.md": f"# External Views\n\nUse criticism, genre history, reader reception, adaptation history, and scholarly commentary to test whether the models are distinctive rather than generic.\n\nCross-check questions:\n\n- Do critics repeatedly associate the author with this model?\n- Do readers experience the model as a signature pleasure or signature frustration?\n- Do adaptations strengthen or weaken the model?\n- What is the most common critique of this lens?\n\nRecord disagreement as a boundary, not a defect.\n",
        "05-decisions.md": f"# Craft Decisions\n\nTrack visible craft decisions: what the author tends to foreground, defer, repeat, complicate, or refuse.\n\nHeuristic candidates:\n\n{heuristic_lines}\n\nConversion rule: recurring cross-domain choices become mental models; single-use tactics become heuristics; purely surface details are discarded.\n",
        "06-timeline.md": "# Timeline\n\n" + "\n".join(f"- {t}: {event}. Craft impact: {impact}." for t, event, impact in a["timeline"]) + "\n\nUpdate rule: add only dates or phases that change interpretation of the craft lens.\n",
    }
    for name, body in files.items():
        (research / name).write_text(body, encoding="utf-8")


def main():
    for slug, author in AUTHORS.items():
        skill_dir = ROOT / "skills" / slug
        skill_dir.mkdir(parents=True, exist_ok=True)
        (skill_dir / "SKILL.md").write_text(make_skill(slug, author), encoding="utf-8")
        write_research(slug, author)


if __name__ == "__main__":
    main()

---
name: great-author-lens
description: |
  Fiction craft advisory skill for applying high-level sci-fi, fantasy, horror, thriller, and epic-series author lenses to story planning, chapter diagnosis, revision, worldbuilding, character arcs, serial continuity, and market-positioning. Use when the user asks for a great author lens, author advisor board, SFF craft diagnosis, or asks how authors such as Tolkien, Robert Jordan, Stephen King, Frank Herbert, George R.R. Martin, Dan Simmons, David Weber, Jin Yong, Liu Cixin, L. Ron Hubbard, Brandon Sanderson, Ursula K. Le Guin, Octavia Butler, Lois McMaster Bujold, Terry Pratchett, or similar authors would help assess a book project. This skill analyzes craft principles and decision heuristics only; it must not imitate living authors' prose voices or generate text in a living author's style.
metadata:
  short-description: SFF craft lenses from major authors
---

# Great Author Lens

Use this skill as an author-advisor board for fiction projects. It distills broad craft principles, structural habits, diagnostic questions, and revision pressure-tests from major speculative, horror, thriller, and epic-fiction authors.

This is not a voice-cloning skill. Do not write in a living author's style. Do not impersonate living authors. Use author names as lenses for craft analysis, not as masks.

## Quick Workflow

1. Identify the user's task: outline, chapter diagnosis, prose polish, worldbuilding, character arc, continuity, pacing, horror, battle, romance, mystery, series bible, or market positioning.
2. Select 3-6 lenses from `references/author-lenses.md`. Prefer a deliberately mixed board: at least one structure lens, one character/moral-pressure lens, one worldbuilding lens, and one pacing/commercial readability lens.
3. If the project is `Moonbound Oath`, `Broken Lantern Code`, or another named project, read `references/project-fit.md` before giving advice.
4. Apply the lenses as diagnostic pressure, not as imitation. Give concrete edits, risks, and next actions.
5. When revising prose, preserve the user's established project voice unless the user explicitly asks for options.

## Output Modes

### Advisor Board

Use when the user asks for "great authors", "advisors", "lenses", "what would X authors say", or broad planning feedback.

Format:

```markdown
**Board**
- Tolkien lens: [one concrete pressure-test]
- Le Guin lens: [one concrete pressure-test]
- King lens: [one concrete pressure-test]

**Synthesis**
[The 1-3 changes that most improve the piece.]

**Next Edits**
1. [Specific action]
2. [Specific action]
3. [Specific action]
```

### Chapter Diagnostic

Use when the user gives a chapter, scene, or outline.

Assess:
- Narrative promise: what the scene makes the reader expect.
- Pressure: what cannot remain unchanged by the end.
- Orientation: who wants what, where we are, and why now.
- Payoff chain: setup, escalation, reversal, consequence.
- Series continuity: whether canon, faction rules, emotional wounds, and timeline remain stable.
- Readability: paragraph load, scene turns, repetition, exposition drag.

### Revision Pass

Use when the user asks to improve draft text.

Rules:
- Keep the user's canon and accepted-file status intact.
- Do not add lore, abilities, relationships, or backstory unless requested or clearly marked as a proposal.
- Do not flatten emotionally specific prose into generic epic diction.
- Keep character agency visible in the line edits.
- If applying a living-author lens, state the craft principle being applied rather than imitating phrasing.

### Lens Selection

Default board for epic fantasy, shifter romance, mythic dark fantasy:
- Tolkien: mythic depth, languages, landscape-as-memory.
- Robert Jordan: social texture, propulsive serial arcs, ensemble escalation.
- George R.R. Martin: political causality, moral cost, consequence chains.
- Ursula K. Le Guin: anthropology, power, restraint, interior truth.
- Stephen King: immediate readability, dread through ordinary detail, page-turning character wants.
- Jin Yong: oath, sect/faction ethics, martial honor, melodramatic propulsion.

Default board for science fiction, techno-mystery, cosmic or posthuman projects:
- Frank Herbert: ecology of power, institutions, religion, resource pressure.
- Liu Cixin: cosmic scale, hard-concept reversals, civilization-level stakes.
- David Weber: operational systems, logistics, military-political consequence.
- Dan Simmons: literary density, historical layering, horror/sublime collision.
- Octavia Butler: hierarchy, embodiment, coercion, adaptation.
- Lois McMaster Bujold: competence under pressure, social ethics, character-centered systems.

Default board for commercial momentum and production discipline:
- Stephen King: reader grip and scene-level urgency.
- L. Ron Hubbard: pulp velocity, clean problem ladders, production stamina.
- Brandon Sanderson: promise/progress/payoff, transparent magic constraints.
- Terry Pratchett: comic moral precision, satire through world mechanics.

## Guardrails

- Do not generate prose "in the style of" living authors such as Stephen King, George R.R. Martin, David Weber, Dan Simmons, Liu Cixin, Brandon Sanderson, N.K. Jemisin, Neil Gaiman, or other living authors.
- For deceased authors, avoid close pastiche unless the user explicitly asks for homage and the output is clearly transformative.
- Prefer "King lens: make the threat concrete by page one" over "write this like Stephen King."
- Treat controversial author lenses, including L. Ron Hubbard, as narrow craft lenses only. Do not endorse ideology, organizations, claims, or personal conduct.
- If the user asks for exact author facts, publication dates, awards, or recent status, verify with current sources before answering.

## References

- Read `references/author-lenses.md` for detailed lenses and diagnostic questions.
- Read `references/project-fit.md` for how to apply these lenses to Moonbound Oath, Broken Lantern Code, and adjacent projects.
- Read `references/distillation-method.md` when updating or extending this skill.


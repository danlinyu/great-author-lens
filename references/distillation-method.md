# Distillation Method

This repo adapts the public Nuwa approach from `https://github.com/alchaincyf/nuwa-skill`: extract how a thinker works, not a surface imitation of what they say.

The root `great-author-lens` skill is only the orchestrator. Detailed author distillations live as child skills under `skills/<author>-craft-lens/SKILL.md`.

## What To Extract

For each child author skill, capture:

- Core craft model: the repeated way the author organizes story problems.
- Diagnostic question: the question this lens asks that a generic critique might miss.
- Best use: the project or scene type where the lens is most valuable.
- Failure mode: what goes wrong when the lens is over-applied.
- Practical edit: a concrete revision move that can be applied to a chapter.

## Triple Check

A lens is strong only if it passes three checks:

- Cross-domain recurrence: the pattern appears across more than one work, interview, essay, or craft context.
- Generative value: the lens can predict useful advice for a new story problem.
- Distinctiveness: the advice is not just "write better characters" or another generic truth.

## Composite Board Rules

Do not let a single famous-author lens dominate the recommendation. Combine lenses with tension:

- Mythic depth plus commercial readability.
- Political consequence plus emotional intimacy.
- Hard system rules plus numinous mystery.
- Serial sprawl plus chapter-level propulsion.
- Romance/relationship stakes plus external plot stakes.

The synthesis matters more than the name-dropping.

## Updating The Skill Set

When adding an author:

1. Create `skills/<author>-craft-lens/SKILL.md`.
2. Give the child skill its own frontmatter, core models, diagnostic protocol, revision moves, best uses, and failure modes.
3. Add the child skill to `references/skill-map.md`.
4. Avoid long quotes.
5. Avoid style-imitation instructions for living authors.
6. Add project-fit notes only if the author lens materially helps Moonbound Oath, Broken Lantern Code, or a likely future project.

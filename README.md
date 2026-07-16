# CineFlow Skill

CineFlow is a production-oriented Codex Skill that turns creative briefs, scripts, reference-image notes, and revisions into consistent AI filmmaking plans. It solves the gap between a loose visual idea and executable assets, shots, prompts, continuity checks, and versioned Markdown or JSON delivery.

## Core features

- Structured brief analysis without blocking on incomplete information
- Bounded reference-image responsibilities and conflict resolution
- Executable cinematography and reusable asset specifications
- Time-feasible shot design and image/video prompt compilation
- Continuity checks with PASS, WARNING, and FAIL findings
- Versioned Markdown and schema-backed JSON outputs

## Project structure

The Skill lives at `.agents/skills/cineflow/`. Its concise `SKILL.md` routes Codex to detailed `references/`, reusable `assets/`, and deterministic validation `scripts/`. `examples/` contains a six-shot desert-caravan package; `tests/` verifies structure and validation behavior; `docs/` contains architecture, demo, and Devpost copy.

## Install and discovery

Clone the repository, then open its root as a Codex workspace. Codex discovers repository skills under `.agents/skills/`. To expose it in another repository, copy or symlink `.agents/skills/cineflow` into that repository's `.agents/skills/` directory.

Invoke it explicitly with `$cineflow`, or ask Codex to plan an AI film, commercial, storyboard, cinematic scene, character asset, shot list, reference-image policy, or continuity review.

## Input example

> Use `$cineflow` to turn a 30-second desert caravan commercial into a six-shot production package. Four riders move from a dark desert toward a green oasis. Preserve identities, clothing, camels, geography, and light direction. Exclude vehicles, text, logos, and watermarks.

## Output example

See `examples/output/production-plan.md`, `shot-list.md`, the image/video prompts, continuity report, and `production-output.json`.

## Validation and tests

```bash
python .agents/skills/cineflow/scripts/validate_skill.py
python .agents/skills/cineflow/scripts/validate_output.py examples/output/production-output.json
pytest
```

## How Codex was used

Codex created the Skill architecture and project files, implemented validation scripts, created and ran tests, debugged failures, managed Git, built the example package, and organized Devpost submission materials. This section reports only work performed in the development session.

## How GPT-5.6 was used

GPT-5.6 was used during the Build Week development session to understand complex creative requirements, translate filmmaking language into technical rules, perform multi-stage reasoning, assign reference responsibilities, plan assets and shots, compile structured prompts, check continuity and contradictions, and produce Markdown and JSON outputs. No separate model API call or benchmark claim is implied.

## Codex + GPT-5.6 workflow

1. The user submits a creative brief, script, or reference-image description.
2. GPT-5.6 performs interpretation, reasoning, and filmmaking planning.
3. CineFlow constrains the execution workflow and output structure.
4. Codex manages files, code, tests, versions, and delivery.
5. The result is readable Markdown and automation-ready JSON.

## Limitations

CineFlow does not generate media unless the user explicitly requests and enables a generation tool. Reference placeholders do not prove that image files exist. Validation catches structural and common semantic problems but cannot guarantee artistic quality or compatibility with every generation model.

## Roadmap

- Add model-specific prompt adapters backed by verified vendor limits
- Add optional timeline and edit-decision exports
- Expand forward-tested examples across commercials, narrative shorts, and storyboards

## Devpost project

CineFlow Skill is prepared for OpenAI Build Week Devpost submission. Submission copy and honest placeholders for the repository, demo video, and `/feedback` Session ID are in `docs/devpost-submission.md`.

## License

MIT

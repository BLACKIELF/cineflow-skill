# Devpost submission copy

## Project name

CineFlow Skill

## Tagline

From creative intent to consistent, executable AI filmmaking workflows.

## About the project

CineFlow is a reusable Codex Skill for AI films, commercials, shorts, storyboards, and visual production. It converts briefs, scripts, reference-image descriptions, and revision notes into production plans, reusable asset specifications, feasible shot lists, structured prompts, continuity reports, and versioned Markdown or JSON documents.

## Inspiration

AI filmmaking often fails between ideation and execution: references silently overreach, characters drift, shots contain impossible action, and prompts contradict one another. CineFlow treats these as production-system problems rather than adjective problems.

## What it does

It normalizes incomplete briefs, assigns bounded duties to references, translates mood into cinematography, locks recurring assets, designs timed shots, compiles prompts in a stable priority order, and reports continuity issues as PASS, WARNING, or FAIL.

## How we built it

We used Codex to create the repository Skill architecture, progressive reference documents, templates, a JSON schema, Python validators, pytest checks, a six-shot desert-caravan example, Git history, and submission materials. GPT-5.6 was used to reason about creative requirements, cinematography rules, reference responsibilities, assets, shots, prompts, and continuity; no separate API-call or benchmark claim is made.

## Challenges

The main challenge was preserving creative flexibility while making reference permissions, asset identity, shot timing, and output validation precise enough to reuse across projects.

## What we learned

Continuity improves when reference authority is explicit, assets separate immutable from variable traits, and prompts are compiled from a fixed priority order instead of adjective stacking.

## Accomplishments

The project includes a discoverable Skill, six progressive references, reusable templates, schema-backed JSON, CLI validation, automated tests, and a complete example that does not depend on missing image files.

## What's next

We plan to add verified model adapters, edit-timeline exports, and forward-tested examples for more production types.

## Built with

Codex, GPT-5.6 where available, Python, pytest, JSON Schema, Markdown, Git, and GitHub.

## Links

- Code repository URL: `[ADD AFTER VERIFIED PUSH]`
- Video demo URL: `[ADD AFTER VERIFIED UPLOAD]`
- `/feedback` Session ID: `[ADD AFTER FEEDBACK SUBMISSION]`

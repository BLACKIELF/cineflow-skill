---
name: cineflow
description: A production-oriented AI filmmaking workflow skill that converts creative briefs, scripts, reference images, and revision notes into structured asset specifications, shot plans, storyboard prompts, image prompts, video prompts, continuity checks, and versioned Markdown or JSON production documents. Use when a user asks to plan, structure, generate, revise, inspect, or document an AI film, commercial, storyboard, cinematic scene, character asset, shot list, or visual production workflow.
---

# CineFlow

Turn incomplete creative material into an executable, versioned production package. Continue with determinable work; label assumptions and open questions instead of stopping.

## Load rules

- Read `references/workflow-stages.md` for every full production package.
- Read `references/reference-image-policy.md` whenever images or visual references are mentioned.
- Read `references/cinematography-language.md` when translating mood into camera, lens, light, color, material, atmosphere, or motion choices.
- Read `references/prompt-compiler-rules.md` before producing prompts.
- Read `references/continuity-checklist.md` before a continuity report or final delivery.
- Read `references/output-schemas.md` before Markdown or JSON delivery.
- Copy and fill templates from `assets/`; do not modify the originals.

## Workflow

1. Parse the brief into project type, goal, audience, duration, aspect ratio, platform, story, emotion, visual direction, characters, wardrobe, props, locations, references, technical constraints, must-keep items, exclusions, assumptions, and open questions.
2. Assign every reference a bounded responsibility using `{{Image N}}` or `{{Mixed N}}`. State what it controls, what it cannot influence, priority, and conflict resolution.
3. Translate abstract visual language into executable cinematography parameters.
4. Define reusable character, wardrobe, prop, vehicle, architecture, location, and environment assets. Separate immutable, variable, and forbidden traits.
5. Design shots with feasible action timing. Include shot ID, purpose, duration, framing, camera position/height/angle, focal length, composition, subject position, action, movement, focus, light, environment motion, sound, transition, and continuity notes.
6. Compile prompts in this order: task, reference permissions, immutable structure, identities/assets, composition/camera, action/performance, light/color, materials/environment, quality, exclusions, output format.
7. Run continuity checks and label each finding `PASS`, `WARNING`, or `FAIL`, with a concrete correction.
8. Deliver Markdown and/or JSON as requested. Start formal output at `v1`; increment versions and preserve prior formal versions unless explicitly told to overwrite.

## Output behavior

- If asked for a prompt, output text only; call image/video tools only after an explicit generation or editing request.
- Put each complete prompt in one Markdown code block. Put Chinese and English prompts in separate code blocks.
- Keep layout compact and never insert two consecutive blank lines.
- Keep Nano Banana Pro prompts below 10,000 characters; target 8,000–8,500 unless the task needs less.
- Use only `{{Image N}}` and `{{Mixed N}}` for image references.
- Resolve choices; do not add unrequested alternatives joined by “or”.
- Never claim generation, rendering, validation, testing, or upload that was not executed.

## Final checks

Reject contradictory prompts, infeasible action timing, reference overreach, unresolved placeholders, duplicate shot IDs, invalid versions, and unreported continuity failures. Run `scripts/validate_output.py` for JSON packages.

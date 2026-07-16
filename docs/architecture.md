# Architecture

CineFlow separates trigger and execution guidance from detailed production knowledge. `SKILL.md` is the routing layer. It loads one-level `references/` only when relevant, fills reusable `assets/`, and invokes deterministic `scripts/` for structural checks. Human-readable Markdown and schema-backed JSON are parallel delivery formats. Formal outputs are immutable versions beginning at `v1`.

The minimal data flow is: brief → normalized requirements → reference responsibility map → visual system → asset locks → feasible shots → compiled prompts → continuity findings → versioned output.

# Output schemas

## Markdown package

Use: version header; brief analysis; assumptions/open questions; reference responsibility table; visual system; asset specifications; shot list; prompts; continuity report; revision notes.

## JSON package

Conform to `assets/production-output.schema.json`. Required root keys: `version`, `project`, `references`, `assets`, `shots`, `prompts`, and `continuity`. Use unique shot IDs and versions matching `v1`, `v2`, and so on. Reference IDs must match `{{Image N}}` or `{{Mixed N}}`.

Validate with:

```bash
python .agents/skills/cineflow/scripts/validate_output.py path/to/output.json
```

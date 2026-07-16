import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "examples/output/production-output.json").read_text(encoding="utf-8"))
SCHEMA = json.loads((ROOT / ".agents/skills/cineflow/assets/production-output.schema.json").read_text(encoding="utf-8"))
def test_schema_is_json_schema(): assert SCHEMA["type"] == "object" and set(SCHEMA["required"]) <= DATA.keys()
def test_example_required_fields(): assert {"version", "project", "references", "assets", "shots", "prompts", "continuity"} <= DATA.keys()
def test_unique_shot_ids():
    ids = [shot["id"] for shot in DATA["shots"]]; assert len(ids) == len(set(ids))
def test_version(): assert re.fullmatch(r"v[1-9]\d*", DATA["version"])

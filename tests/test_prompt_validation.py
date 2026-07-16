import importlib.util
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; PATH = ROOT / ".agents/skills/cineflow/scripts/validate_output.py"
spec = importlib.util.spec_from_file_location("validator", PATH); validator = importlib.util.module_from_spec(spec); spec.loader.exec_module(validator)
def test_empty_prompt_rejected():
    data = {"version":"v1","project":{},"references":[],"assets":[],"shots":[],"prompts":{"image":"","video":"ok"},"continuity":[]}
    assert "prompts.image must not be empty" in validator.validate(data)
def test_reference_placeholder_format():
    bad = {"version":"v1","project":{},"references":[{"id":"Image 1","controls":[],"must_not_control":[],"priority":1}],"assets":[],"shots":[],"prompts":{"image":"ok","video":"ok"},"continuity":[]}
    assert any("invalid placeholder" in error for error in validator.validate(bad))
def test_conflicting_reference_permissions_rejected():
    bad = {"version":"v1","project":{},"references":[{"id":"{{Image 1}}","controls":["light"],"must_not_control":["light"],"priority":1}],"assets":[],"shots":[],"prompts":{"image":"ok","video":"ok"},"continuity":[]}
    assert any("contradictory" in error for error in validator.validate(bad))

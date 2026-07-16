from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]; SKILL = ROOT / ".agents/skills/cineflow"
def test_required_structure():
    required = [SKILL / "SKILL.md", SKILL / "references", SKILL / "scripts", SKILL / "assets", ROOT / "README.md", ROOT / "examples/output/production-output.json"]
    assert all(path.exists() for path in required)
def test_front_matter():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    assert front and re.search(r"^name: cineflow$", front.group(1), re.M)
    assert re.search(r"^description: .+", front.group(1), re.M)

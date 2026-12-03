import tempfile
from pathlib import Path
import skills

lib = skills.library()
assert {"learn", "playbook", "okf-bundle", "secrets-hygiene", "conventions", "adr"} <= set(lib), lib.keys()
assert "architecture" in lib["adr"]["tags"] and lib["adr"]["description"]
d = Path(tempfile.mkdtemp()) / "skills"
assert skills.main(["add", "adr", "--to", str(d)]) == 0 and (d / "adr" / "SKILL.md").exists()
assert skills.main(["add", "nope", "--to", str(d)]) == 1
assert skills.main(["add", "--tag", "security", "--to", str(d)]) == 0 and (d / "secrets-hygiene").exists()
(d / "adr" / "SKILL.md").write_text("modifie")
skills.main(["update", "--to", str(d)])
assert (d / "adr" / "SKILL.md").read_text() == "modifie"  # modification locale preservee
assert skills.main(["add", "conventions", "--link", "--to", str(d)]) == 0 and (d / "conventions").is_symlink()
print("ok")

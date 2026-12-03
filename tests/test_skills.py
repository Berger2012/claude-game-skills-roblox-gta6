"""Structure checks for every skill: frontmatter, bilingual triggers, links, size, privacy."""
import pathlib, re, unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return m.group(1) if m else ""


class SkillTests(unittest.TestCase):
    def test_skills_exist(self):
        self.assertEqual({p.parent.name for p in SKILLS}, {"roblox-game-studio", "gta6-creator"})

    def test_frontmatter(self):
        for p in SKILLS:
            fm = frontmatter(p.read_text())
            self.assertIn(f"name: {p.parent.name}", fm, p)
            desc = re.search(r"description:\s*(.+)", fm)
            self.assertTrue(desc and 80 < len(desc.group(1)) <= 1024, p)

    def test_bilingual_triggers(self):
        words = {"roblox-game-studio": ["Roblox", "Luau", "Spiel"], "gta6-creator": ["GTA 6", "TikTok", "Clip"]}
        for p in SKILLS:
            fm = frontmatter(p.read_text())
            for w in words[p.parent.name]:
                self.assertIn(w, fm, f"{p.parent.name}: {w}")

    def test_size(self):
        for p in SKILLS:
            self.assertLessEqual(len(p.read_text().splitlines()), 250, p)

    def test_links_resolve(self):
        for md in (ROOT / "skills").rglob("*.md"):
            for target in LINK.findall(md.read_text()):
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                self.assertTrue((md.parent / target).exists(), f"{md.relative_to(ROOT)} -> {target}")

    def test_references_are_routed(self):
        for p in SKILLS:
            text = p.read_text()
            for ref in (p.parent / "references").glob("*.md"):
                self.assertIn(f"references/{ref.name}", text, f"{p.parent.name} does not route {ref.name}")

    def test_references_not_trivial(self):
        for ref in (ROOT / "skills").glob("*/references/*.md"):
            if ref.name == "cheats.md":
                continue
            self.assertGreaterEqual(len(ref.read_text().splitlines()), 40, ref)

    def test_no_private_paths(self):
        for f in ROOT.rglob("*"):
            if f.is_file() and ".git" not in f.parts and f.suffix in {".md", ".py", ".luau", ".json", ".toml"}:
                self.assertNotRegex(f.read_text(errors="ignore"), r"/" + r"Users/|/" + r"home/[a-z]", f)


if __name__ == "__main__":
    unittest.main()

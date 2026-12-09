"""Offline regression checks. Run: python3 -m unittest discover -s evals -v"""
import importlib.util
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(os.environ.get("SKILL_PATH", Path(__file__).resolve().parents[1] / "design-core-2"))

def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

release = load("release")
html = load("check_html")
COMMIT = "a" * 40
VERSION = "1.0.2"
STATUS = f"""phase: approved
sketch-version: {VERSION}
sketch-commit: {COMMIT}
approved-version: {VERSION}
approved-commit: {COMMIT}
approval-evidence: I explicitly approve this tested sketch version
"""

class Versions(unittest.TestCase):
    def test_patch(self): self.assertEqual(release.next_version("2.0.0","patch"),"2.0.1")
    def test_minor_reset(self): self.assertEqual(release.next_version("2.0.9","minor"),"2.1.0")
    def test_major_reset(self): self.assertEqual(release.next_version("2.9.9","major"),"3.0.0")
    def test_large(self): self.assertEqual(release.next_version("1.0.999","patch"),"1.0.1000")
    def test_invalid(self):
        for value in ("v1.2.3","1.2","1.02.3","-1.2.3","1.2.3-rc","1.2.3\n"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                release.next_version(value,"patch")
    def test_bad_level(self):
        with self.assertRaises(ValueError): release.next_version("1.0.0","oops")

class Approval(unittest.TestCase):
    def test_valid(self): self.assertIn("matches",release.gate(STATUS,VERSION,COMMIT))
    def test_production_phase(self): release.gate(STATUS.replace("approved\n","production\n",1),VERSION,COMMIT)
    def test_wrong_phase(self):
        for phase in ("intake","clean","simulation","review"):
            with self.subTest(phase=phase), self.assertRaises(ValueError):
                release.gate(STATUS.replace("phase: approved",f"phase: {phase}"),VERSION,COMMIT)
    def test_stale_version(self):
        with self.assertRaises(ValueError): release.gate(STATUS, "1.0.3", COMMIT)
    def test_changed_commit(self):
        with self.assertRaises(ValueError): release.gate(STATUS,VERSION,"b"*40)
    def test_short_commit(self):
        with self.assertRaises(ValueError): release.gate(STATUS,VERSION,"abc")
    def test_missing_approval(self):
        with self.assertRaises(ValueError): release.gate(STATUS.split("approval-evidence:")[0],VERSION,COMMIT)
    def test_empty_evidence(self):
        for evidence in ("", "-", "   "):
            with self.subTest(evidence=evidence), self.assertRaises(ValueError):
                release.gate(STATUS.split("approval-evidence:")[0]+"approval-evidence: "+evidence,VERSION,COMMIT)
    def test_duplicate_field(self):
        with self.assertRaises(ValueError): release.gate(STATUS+"phase: approved\n",VERSION,COMMIT)
    def test_mismatched_approved_version(self):
        with self.assertRaises(ValueError): release.gate(STATUS.replace("approved-version: 1.0.2","approved-version: 1.0.1"),VERSION,COMMIT)
    def test_mismatched_approved_commit(self):
        with self.assertRaises(ValueError): release.gate(STATUS.replace("approved-commit: "+COMMIT,"approved-commit: "+"b"*40),VERSION,COMMIT)
    def test_cli_fail_closed(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/"STATUS.md"; f.write_text(STATUS.replace("approved-version: 1.0.2","approved-version: -"))
            r=subprocess.run([sys.executable,str(ROOT/"scripts/release.py"),"gate",str(f),"--version",VERSION,"--commit",COMMIT],capture_output=True)
            self.assertEqual(r.returncode,1)

class Offline(unittest.TestCase):
    def test_embedded(self): self.assertEqual(html.check('<html><style>p{color:red}</style><img src="data:image/png;base64,abc"/><script>let x=1</script></html>'),[])
    def test_no_script(self): self.assertTrue(html.check("<html></html>"))
    def test_remote_scripts(self): self.assertTrue(html.check('<script src="https://e.test/main.js"></script>'))
    def test_relative_scripts(self): self.assertTrue(html.check('<script src="./assets/main.js"></script>'))
    def test_css_external(self): self.assertTrue(html.check('<style>@import "external.css";</style><script>0</script>'))
    def test_css_url(self): self.assertTrue(html.check('<style>p{background:url(./image.png)}</style><script>0</script>'))
    def test_inline_style(self): self.assertTrue(html.check('<p style="background:url(https://e.test/a)"></p><script>0</script>'))
    def test_data_css(self): self.assertFalse(html.check('<style>p{background:url(data:image/png;base64,a)}</style><script>0</script>'))
    def test_link(self): self.assertTrue(html.check('<link rel="stylesheet" href="style.css"><script>0</script>'))
    def test_srcset(self): self.assertTrue(html.check('<img srcset="a.png 1x"><script>0</script>'))
    def test_base(self): self.assertTrue(html.check('<base href="/"><script>0</script>'))
    def test_anchor(self): self.assertFalse(html.check('<a href="https://example.com">Link</a><script>0</script>'))
    def test_cli_missing(self):
        r=subprocess.run([sys.executable,str(ROOT/"scripts/check_html.py"),"/nonexistent/design-core-2.html"],capture_output=True)
        self.assertEqual(r.returncode,1)

class Structure(unittest.TestCase):
    def test_frontmatter(self):
        text=(ROOT/"SKILL.md").read_text()
        fm=text.split("---",2)[1]
        self.assertRegex(fm,r"(?m)^name: design-core-2$")
        self.assertLessEqual(len(re.search(r'(?m)^description: "(.*)"$',fm).group(1)),1024)
        self.assertLess(len(text.splitlines()),500)
        self.assertLess(len(text.split()),5000)
    def test_links(self):
        for doc in ROOT.rglob("*.md"):
            for path in re.findall(r"\]\(([^)]+)\)",doc.read_text()):
                if "://" not in path:
                    self.assertTrue((doc.parent/path).is_file(),f"{doc}: {path}")
    def test_no_placeholders(self):
        for doc in ROOT.rglob("*.md"):
            self.assertNotIn("[TODO",doc.read_text(),str(doc))
    def test_preview_branch(self):
        wf=(ROOT/"assets/pages-preview.yml").read_text()
        self.assertIn("branches: [preview]",wf)
        self.assertEqual(wf.count("github.ref == 'refs/heads/preview'"),2)
        self.assertIn("contents: read",wf)
        self.assertNotIn("secrets.",wf)

if __name__ == "__main__":
    unittest.main()

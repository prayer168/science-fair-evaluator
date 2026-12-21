"""Build the Agensi upload zip from this repository. Run: python3 tools/build-agensi-zip.py [out_dir]

The zip holds one folder named after the skill, with SKILL.md at its root,
references/, examples/ and a buyer-facing README.md. Repository-only files
(agensi/, tools/, agents/, version.md, CHANGELOG.md, .git) are left out.
Agensi listing fields are added to the packaged SKILL.md frontmatter only,
so the repository copy stays valid for agents with strict frontmatter rules.
"""
import pathlib, re, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "science-fair-evaluator"
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "dist")
INCLUDE_DIRS = ["references", "examples"]
FORBIDDEN_LINK = re.compile(r"github\.com|prayer168|github\.io", re.I)


def packaged_skill_md():
    text = (ROOT / "SKILL.md").read_text(encoding="utf8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        sys.exit("SKILL.md has no frontmatter")
    front = m.group(1)
    if not re.search(r"^name: ", front, re.M) or not re.search(r"^description: ", front, re.M):
        sys.exit("frontmatter needs name and description")
    front = re.sub(r"^metadata:\n(  .*\n?)+", "", front + "\n", flags=re.M).rstrip()
    extra = (ROOT / "agensi" / "frontmatter-extra.yaml").read_text(encoding="utf8").rstrip()
    return f"---\n{front}\n{extra}\n---\n" + text[m.end():]


def main():
    files = {"SKILL.md": packaged_skill_md(),
             "README.md": (ROOT / "agensi" / "PACKAGE_README.md").read_text(encoding="utf8")}
    for d in INCLUDE_DIRS:
        for p in sorted((ROOT / d).rglob("*")):
            if p.is_file() and not p.name.startswith("."):
                files[p.relative_to(ROOT).as_posix()] = p.read_text(encoding="utf8")
    bad = [k for k, v in files.items() if FORBIDDEN_LINK.search(v)]
    if bad:
        sys.exit(f"remove off-platform links (Agensi Terms 6.3a) from: {bad}")
    try:
        import yaml
        yaml.safe_load(files["SKILL.md"].split("---\n")[1])
    except ImportError:
        print("note: PyYAML not installed, frontmatter parse not checked")
    OUT.mkdir(parents=True, exist_ok=True)
    zpath = OUT / f"{NAME}.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for rel, content in files.items():
            z.writestr(f"{NAME}/{rel}", content)
    size = zpath.stat().st_size
    print(f"{zpath} {len(files)} files, {size} bytes")


if __name__ == "__main__":
    main()

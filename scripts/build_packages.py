"""Build and check Common Motion Animations packages. Requires PyYAML."""

from pathlib import Path
import zipfile, json, yaml, re, posixpath, urllib.parse as url, os, subprocess

if not __debug__:
    raise RuntimeError("Run without -O to enable validation")
src = Path(__file__).resolve().parents[1]
out = src / "dist"
out.mkdir(exist_ok=True)
version = (src / "VERSION").read_text().strip()
assert re.fullmatch(r"[0-9]+[.][0-9]+[.][0-9]+", version)
sha = (
    os.getenv("GITHUB_SHA")
    or subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=src, text=True).strip()
)
assert re.fullmatch("[0-9a-f]{40}", sha)
root = (
    "https://raw.githubusercontent.com/gabrielguimma/common-motion-animation/"
    + sha
    + "/"
)
docs = ["SKILL.md", "LICENSE", "CITATION.cff"] + [
    p.relative_to(src).as_posix()
    for folder in ["references", "examples"]
    for p in sorted((src / folder).rglob("*.md"))
]
assert len([x for x in docs if x.startswith("references/")]) == 24
ids = {1, 36, 41, 86, 101, 136, 176, 226, 296, 321, 351, 391, 436, 471}


def dest(path):
    return path.replace("assets/ ", "assets/")


def pack(name, plugin=False, lite=False):
    prefix = "skills/cmotion/" if plugin else "cmotion/"

    res = {}
    if plugin:
        m = {
            "name": "common-motion",
            "version": version,
            "description": "Common Motion Animations — motion graphics for video, with 24 reference modules and 500 visual studies.",
            "author": {"name": "Gabriel Guimarães Lopes Cerqueira Santos"},
        }
        res[".claude-plugin/plugin.json"] = json.dumps(
            m, ensure_ascii=False, indent=2
        ).encode()

    def convert(match):
        target = match[1]
        path = posixpath.normpath(
            posixpath.join(posixpath.dirname(doc), url.unquote(target))
        )
        assert path.startswith("assets/") and (src / path).is_file(), path
        if lite and not (
            path.startswith("assets/studies/") and int(Path(path).name[:3]) in ids
        ):
            return "](" + root + url.quote(path) + ")"
        res[prefix + dest(path)] = (src / path).read_bytes()
        return "](" + target.replace("assets/%20", "assets/") + ")"

    for doc in docs:
        s = (src / doc).read_text()
        s = re.sub(r"\]\(((?:\.\./)*assets/[^)]+)\)", convert, s)
        if doc == "SKILL.md":
            if plugin:
                s = s.replace(
                    "invoke `/cmotion` in Claude Code",
                    "invoke `/common-motion:cmotion` in Claude Code for this plugin",
                ).replace(
                    "so Claude Code exposes /cmotion and Codex exposes $cmotion for direct invocation.",
                    "for standalone installations. Claude Code namespaces this plugin skill as /common-motion:cmotion.",
                )
            elif lite:
                s = s.replace(
                    "## 1. Identity",
                    """## 1. Identity

### Portable edition

All 24 reference modules and all 500 study descriptions are included. Both the GIF and annotated PNG are local for studies 001, 036, 041, 086, 101, 136, 176, 226, 296, 321, 351, 391, 436 and 471. Other visual files are linked to a fixed GitHub revision. Consult only the relevant study. Without network access, use the local examples and written guidance. State when an external visual could not be inspected.""",
                )
            s = s.replace(
                "Original references use the existing repository assets. Preserve filename case and encoded spaces.",
                "Follow the media links as written and preserve filename case.",
            )
        res[prefix + doc] = s.encode()
    for ext in ["gif", "png"]:
        files = [p for p in res if "/assets/studies/" in p and p.endswith("." + ext)]
        print(name, ext, len(files))
        assert len(files) == (len(ids) if lite else 500)
    assert len(res) == len(set(p.lower() for p in res))
    for path, data in res.items():
        assert (
            re.fullmatch(r"[a-zA-Z0-9_./() ,\-]+", path)
            and ".." not in path
            and len(path) < 472
        ), path
        if not path.endswith(".md"):
            continue
        for target in re.findall(r"\]\(([^)]+)\)", data.decode()):
            if target.startswith(root):
                assert (src / url.unquote(target[len(root) :])).is_file()
                continue
            if target.startswith(("http", "#")):
                continue
            f = posixpath.normpath(
                posixpath.join(
                    posixpath.dirname(path), url.unquote(target.split("#")[0])
                )
            )
            assert f in res, (path, f)
    with zipfile.ZipFile(out / name, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for p, data in res.items():
            z.writestr(p, data)
    with zipfile.ZipFile(out / name) as z:
        assert z.testzip() == None
        info = yaml.safe_load(z.read(prefix + "SKILL.md").decode().split("---", 2)[1])
        assert info["name"] == "cmotion" and 0 < len(info["description"]) < 1024
        assert sum(x.endswith("/SKILL.md") for x in z.namelist()) == 1
        if plugin:
            assert (
                json.loads(z.read(".claude-plugin/plugin.json"))["name"]
                == "common-motion"
            )
        size = sum(x.file_size for x in z.infolist())
        print(name, len(res), size, (out / name).stat().st_size)
        assert max(size, (out / name).stat().st_size) < (
            30000000 if lite else 200000000
        )


pack("cmotion-lite.zip", lite=True)
pack("cmotion-claude-plugin.zip", plugin=True)
pack("cmotion-codex.zip")

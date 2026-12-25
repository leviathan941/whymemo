"""Check repository documents and the contents of individual skill installs."""

import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from strictyaml import Bool, Map, YAMLError, load
from skills_ref.errors import ParseError
from skills_ref.parser import parse_frontmatter
from skills_ref.validator import validate_metadata


class RepositoryChecks:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.markdown = MarkdownIt().enable("table")

    def run(self) -> list[str]:
        listing = subprocess.check_output(
            ["git", "ls-files", "-co", "--exclude-standard", "-z"],
            cwd=self.root,
        )
        files = [Path(name) for name in listing.decode().split("\0") if name]
        errors: list[str] = []
        skills: dict[str, list[Path]] = {}
        for path in files:
            source = self.root / path
            if not source.is_file():
                errors.append(f"{path}: missing file")
                continue
            if path.parts[0] == "skills":
                if len(path.parts) < 3 or source.is_symlink():
                    errors.append(f"{path}: expected a regular file inside a skill directory")
                    continue
                skills.setdefault(path.parts[1], []).append(path)
            elif path.suffix.lower() == ".md":
                errors.extend(self.check_document(root=self.root, path=path))
            if path.suffix in {".py", ".yml", ".yaml", ".txt"}:
                text = source.read_text(encoding="utf-8")
                errors.extend(self.check_whitespace(path=path, text=text))

        for name, paths in sorted(skills.items()):
            errors.extend(self.check_install(name=name, paths=paths))
        if not skills:
            print("No production skills found. Only synthetic skills are tested.")
        return errors

    def check_install(self, name: str, paths: list[Path]) -> list[str]:
        local = self.root / ".local"
        local.mkdir(exist_ok=True)
        with TemporaryDirectory(dir=local) as temp:
            skill = Path(temp) / name
            errors: list[str] = []
            for path in paths:
                target = skill / path.relative_to("skills", name)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(self.root / path, target)
            if not (skill / "SKILL.md").is_file():
                return [f"skills/{name}: missing SKILL.md"]
            errors.extend(self.check_manifest(skill=skill))
            for doc in skill.rglob("*.md"):
                errors.extend(self.check_document(root=skill, path=doc.relative_to(skill)))
            return [f"skills/{name}: {problem}" for problem in errors]

    def check_manifest(self, skill: Path) -> list[str]:
        try:
            manifest = (skill / "SKILL.md").read_text(encoding="utf-8")
            metadata, _ = parse_frontmatter(content=manifest)
        except ParseError as error:
            return [str(error)]
        if skill.name in {"whymemo-import", "whymemo-audit"}:
            # Validate Claude's extension separately from the standard fields.
            if metadata.pop("disable-model-invocation", None) != "true":
                return ["Claude Code requires disable-model-invocation: true"]
            policy = skill / "agents" / "openai.yaml"
            schema = Map({"policy": Map({"allow_implicit_invocation": Bool()})})
            try:
                config = load(policy.read_text(encoding="utf-8"), schema=schema)
            except (OSError, YAMLError) as error:
                return [f"Invalid agents/openai.yaml: {error}"]
            if config.data["policy"]["allow_implicit_invocation"]:
                return ["Codex requires allow_implicit_invocation: false"]
        return validate_metadata(metadata=metadata, skill_dir=skill)

    def check_whitespace(self, path: Path, text: str) -> list[str]:
        return [
            f"{path}:{line_number}: trailing whitespace"
            for line_number, line in enumerate(text.splitlines(), start=1)
            if line.rstrip() != line
        ]

    def check_document(self, root: Path, path: Path) -> list[str]:
        doc = root / path
        text = doc.read_text(encoding="utf-8")
        errors = self.check_whitespace(path=path, text=text)
        for block in self.markdown.parse(text):
            for token in block.children or []:
                if token.type == "link_open":
                    link = token.attrGet("href")
                elif token.type == "image":
                    link = token.attrGet("src")
                elif (
                    root != self.root
                    and token.type == "code_inline"
                    and token.content.startswith(("references/", "scripts/", "assets/"))
                ):
                    link = token.content
                else:
                    continue
                try:
                    url = urlsplit(str(link))
                except ValueError:
                    errors.append(f"{path}: malformed target {link}")
                    continue
                if url.scheme or url.netloc or not url.path:
                    continue
                target = (doc.parent / unquote(url.path)).resolve()
                if not target.is_relative_to(root) or not target.exists():
                    errors.append(f"{path}: missing or out-of-scope target {link}")
        return errors

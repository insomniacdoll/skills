# /// script
# requires-python = ">=3.11,<3.15"
# dependencies = ["PyYAML==6.0.3"]
# ///

import argparse
from html import escape
from pathlib import Path
import re
import sys

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
README = ROOT / "README.md"
START = "<!-- skills:start -->"
END = "<!-- skills:end -->"


def validate_name(name: str) -> None:
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("name must be 1–64 lowercase letters, digits, or single hyphens between words")


def validate_description(description: object) -> str:
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("description must be a non-empty string of at most 1024 characters")
    return description.strip()


def create_skill(name: str, description: str) -> None:
    validate_name(name)
    description = validate_description(description)
    frontmatter = yaml.safe_dump(
        {"name": name, "description": description}, allow_unicode=True, sort_keys=False
    )
    title = name.replace("-", " ").capitalize()
    body = (
        f"# {title}\n\n"
        "## 工作流程\n\n"
        "<!-- 写清关键步骤、决策条件和预期产物。 -->\n"
    )
    folder = SKILLS / name
    try:
        folder.mkdir(parents=True)
    except FileExistsError as error:
        raise ValueError(f"skills/{name} already exists") from error
    path = folder / "SKILL.md"
    with path.open("x", encoding="utf-8") as file:
        file.write(f"---\n{frontmatter}---\n\n{body}")
    print(f"Created {path.relative_to(ROOT)}")


def read_skill(folder: Path) -> str:
    path = folder / "SKILL.md"
    if not path.is_file():
        raise ValueError("missing SKILL.md")
    opening, _, content = path.read_text(encoding="utf-8").partition("\n")
    if opening != "---":
        raise ValueError("expected YAML frontmatter at the top")
    boundary = re.search(r"^---[ \t]*$", content, re.MULTILINE)
    if boundary is None:
        raise ValueError("missing closing --- for YAML frontmatter")
    metadata = yaml.safe_load(content[:boundary.start()])
    if not isinstance(metadata, dict):
        raise ValueError("frontmatter must be a YAML mapping")
    validate_name(folder.name)
    if metadata.get("name") != folder.name:
        raise ValueError(f"name must match its directory ({folder.name})")
    if not content[boundary.end():].strip():
        raise ValueError("add instructions below the frontmatter")
    return validate_description(metadata.get("description"))


def catalog_rows() -> list[str]:
    rows = []
    errors = []
    for folder in sorted(SKILLS.glob("*")):
        if not folder.is_dir():
            continue
        try:
            description = read_skill(folder)
        except (OSError, ValueError, yaml.YAMLError) as error:
            errors.append(f"skills/{folder.name}/SKILL.md: {error}")
            continue
        cell = escape(" ".join(description.split()), quote=False).replace("|", "&#124;")
        rows.append(f"| [{folder.name}](skills/{folder.name}/SKILL.md) | {cell} |")
    if errors:
        raise ValueError("\n".join(errors))
    return rows


def update_catalog(*, write: bool) -> None:
    rows = catalog_rows()
    readme = README.read_text(encoding="utf-8").splitlines(keepends=True)
    markers = [line.rstrip("\n") for line in readme]
    if markers.count(START) != 1 or markers.count(END) != 1:
        raise ValueError("README.md needs one skills:start marker and one skills:end marker")
    start = markers.index(START)
    end = markers.index(END)
    if start >= end:
        raise ValueError("README.md skills:start must appear before skills:end")

    table = "\n".join(["", "| Skill | 说明 |", "| --- | --- |", *rows, "", ""])
    if table != "".join(readme[start + 1:end]):
        if not write:
            raise ValueError("README.md catalog is stale. Run `uv run scripts/skills.py sync`.")
        README.write_text("".join(readme[:start + 1]) + table + "".join(readme[end:]), encoding="utf-8")
    print(f"Checked {len(rows)} skill(s) and the README catalog.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Create and maintain Agent Skills in this repository.")
    commands = parser.add_subparsers(dest="command", required=True)
    new = commands.add_parser("new", help="Create a SKILL.md template")
    new.add_argument("name")
    new.add_argument("--description", required=True, help="What the skill does and when to use it")
    commands.add_parser("sync", help="Validate skills and regenerate the README catalog")
    commands.add_parser("check", help="Validate skills and check the README catalog without editing it")
    args = parser.parse_args()
    try:
        if args.command == "new":
            create_skill(args.name, args.description)
        else:
            update_catalog(write=args.command == "sync")
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

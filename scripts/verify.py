#!/usr/bin/env python3
"""Canonical verification gate for exitzero.

Pure Python standard library (zero external dependencies).
Checks:
  1. Agent Skills spec frontmatter (strict 6 fields, naming, description cap, broken links).
  2. Cross-client plugin manifests (valid JSON, no path traversal, matching name/version/license).
  3. Static skill-security patterns (hidden Unicode/bidi, unsafe shell/eval, download-and-exec, secrets).
  4. Required legal, attribution, and governance files + zero citation tag leakage.
  5. Optional --release check ensuring template placeholders are replaced before publishing.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path

ALLOWED_FRONTMATTER_FIELDS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
BACKTICK_PATH_PATTERN = re.compile(r"`((?:references|scripts|assets)/[A-Za-z0-9._/-]+)`")
MARKDOWN_LINK_PATTERN = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
HTML_ATTR_PATH_PATTERN = re.compile(r"""\b(?:src|srcset|href)=["']([^"']+)["']""")

REQUIRED_ROOT_FILES = (
    "LICENSE",
    "NOTICE",
    "THIRD_PARTY_NOTICES.md",
    "CREDITS.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "AGENTS.md",
    "README.md",
    "CHANGELOG.md",
)

MANIFEST_PATHS = (
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".cursor-plugin/plugin.json",
)

# Avoid embedding literal forbidden bidi chars or fake secret prefixes.
BIDI_CONTROL_CHARS = {
    "\u202a", "\u202b", "\u202c", "\u202d", "\u202e",
    "\u2066", "\u2067", "\u2068", "\u2069", "\u200b", "\ufeff",
}

SECURITY_CONTENT_RULES = (
    ("download-pipe-shell", re.compile(r"\b(?:curl|wget)\b[^\n|]*\|\s*(?:sh|bash|zsh)\b", re.I),
     "Remove download-and-execute shell pipes; verify artifacts before executing."),
    ("unsafe-eval-exec", re.compile(r"\b(?:eval|exec)\s*\("),
     "Remove dynamic eval/exec calls; use explicit parsing or safe stdlib helpers."),
    ("shell-true", re.compile(r"shell\s*=\s*True"),
     "Pass argument lists to subprocess without shell=True."),
    ("credential-pattern", re.compile(r"\b(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16})\b"),
     "Remove hardcoded credentials and rotate the exposed token immediately."),
    ("ssh-or-env-access", re.compile(r"~/\.ssh/|id_rsa\b"),
     "Remove unrequested SSH key path access from skill instructions or scripts."),
)

PLACEHOLDER_PATTERNS = (
    ("owner-placeholder", re.compile(r"YOUR_GITHUB_USER")),
    ("org-placeholder", re.compile(r"YOUR_NAME_OR_ORG")),
    ("license-holder-placeholder", re.compile(r"<Your Name or Organization>")),
)


def parse_frontmatter(text: str, rel_path: str) -> tuple[dict[str, object], str, list[str]]:
    """Parse minimal YAML frontmatter (top-level scalars + 1-level metadata map)."""
    errors: list[str] = []
    if not text.startswith("---\n"):
        return {}, text, [f"{rel_path}: missing opening YAML frontmatter delimiter '---'. Add frontmatter with name and description."]
    parts = text.split("\n---\n", 1)
    if len(parts) != 2:
        return {}, text, [f"{rel_path}: missing closing YAML frontmatter delimiter '---'."]

    raw_header, body = parts[0][4:], parts[1]
    data: dict[str, object] = {}
    current_map: str | None = None

    for lineno, raw_line in enumerate(raw_header.splitlines(), start=2):
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        if "\t" in raw_line:
            errors.append(f"{rel_path}:{lineno}: tab character in YAML frontmatter; replace tabs with two spaces.")
            continue

        if raw_line.startswith("  "):
            if current_map != "metadata":
                errors.append(f"{rel_path}:{lineno}: unexpected indented line outside metadata map.")
                continue
            nested = raw_line.strip()
            if ":" not in nested:
                errors.append(f"{rel_path}:{lineno}: invalid metadata entry '{nested}'; expected 'key: \"value\"'.")
                continue
            k, v = nested.split(":", 1)
            k = k.strip()
            v = v.strip().strip('"\'')
            meta = data.setdefault("metadata", {})
            assert isinstance(meta, dict)
            if k in meta:
                errors.append(f"{rel_path}:{lineno}: duplicate metadata key '{k}'.")
            meta[k] = v
            continue

        current_map = None
        if ":" not in raw_line:
            errors.append(f"{rel_path}:{lineno}: invalid frontmatter line '{raw_line}'; expected 'key: value'.")
            continue
        key, value = raw_line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if key in data:
            errors.append(f"{rel_path}:{lineno}: duplicate frontmatter field '{key}'.")
            continue
        if key not in ALLOWED_FRONTMATTER_FIELDS:
            allowed = ", ".join(sorted(ALLOWED_FRONTMATTER_FIELDS))
            errors.append(f"{rel_path}:{lineno}: unsupported frontmatter field '{key}'. Allowed Agent Skills spec fields: {allowed}.")
            continue
        if value == "":
            if key == "metadata":
                data[key] = {}
                current_map = "metadata"
            else:
                errors.append(f"{rel_path}:{lineno}: frontmatter field '{key}' cannot be empty.")
        else:
            data[key] = value.strip('"\'')

    return data, body, errors


def check_within_root(root: Path, rel_target: str, source_file: str) -> str | None:
    """Reject paths escaping repository root (Agent Plugins §4.1 containment rule)."""
    resolved_root = root.resolve()
    if rel_target.startswith("/") or ".." in Path(rel_target).parts:
        return f"{source_file}: path '{rel_target}' escapes or ignores repo root; use a safe relative path starting with './'."
    resolved_target = (root / rel_target).resolve()
    try:
        resolved_target.relative_to(resolved_root)
    except ValueError:
        return f"{source_file}: resolved path '{rel_target}' leaves repo root; remove symlinks or parent traversals."
    if not resolved_target.exists():
        return f"{source_file}: referenced path '{rel_target}' does not exist."
    return None


def verify_skills(root: Path, max_desc: int) -> tuple[int, list[str]]:
    errors: list[str] = []
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return 0, ["skills/: directory missing. Place each skill at skills/<skill-name>/SKILL.md."]

    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    if not skill_dirs:
        return 0, ["skills/: no skill folders found."]

    notices_path = root / "THIRD_PARTY_NOTICES.md"
    notices_text = notices_path.read_text(encoding="utf-8") if notices_path.is_file() else ""

    for sdir in skill_dirs:
        rel_skill = f"skills/{sdir.name}/SKILL.md"
        skill_md = sdir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{rel_skill}: missing SKILL.md inside skill directory.")
            continue

        text = skill_md.read_text(encoding="utf-8")
        fm, body, fm_errors = parse_frontmatter(text, rel_skill)
        errors.extend(fm_errors)

        name = fm.get("name")
        if not isinstance(name, str) or not NAME_PATTERN.match(name) or len(name) > 64:
            errors.append(f"{rel_skill}: invalid 'name' ({name!r}); use lowercase a-z, 0-9, single hyphens, max 64 chars.")
        elif name != sdir.name:
            errors.append(f"{rel_skill}: frontmatter name '{name}' does not match directory '{sdir.name}'. Rename one to match.")

        desc = fm.get("description")
        if not isinstance(desc, str) or not desc.strip():
            errors.append(f"{rel_skill}: missing or empty 'description'. Describe both what it does and when to use it.")
        elif len(desc) > max_desc:
            errors.append(f"{rel_skill}: description is {len(desc)} chars (max {max_desc} for portable upload compatibility). Trim it.")

        if not fm.get("license"):
            errors.append(f"{rel_skill}: missing 'license' field. Set an SPDX identifier such as MIT.")

        body_lines = body.strip().splitlines()
        if not body_lines:
            errors.append(f"{rel_skill}: SKILL.md body is empty.")
        elif len(body_lines) > 500:
            errors.append(f"{rel_skill}: body has {len(body_lines)} lines (limit 500). Move detail into references/.")

        if "\u2014" in text or "\u2013" in text:
            errors.append(f"{rel_skill}: contains em-dash or en-dash; replace with hyphen, colon, or period.")

        meta = fm.get("metadata")
        if isinstance(meta, dict):
            attr = meta.get("attribution")
            if isinstance(attr, str) and attr and not (root / attr).is_file():
                errors.append(f"{rel_skill}: metadata.attribution points to missing file '{attr}'.")
            elif isinstance(attr, str) and attr == "THIRD_PARTY_NOTICES.md" and not notices_text:
                errors.append(f"{rel_skill}: THIRD_PARTY_NOTICES.md is empty or missing.")

        # Validate relative resource links inside SKILL.md.
        referenced = set(BACKTICK_PATH_PATTERN.findall(body))
        for link in MARKDOWN_LINK_PATTERN.findall(body):
            if link.startswith(("http://", "https://", "mailto:")):
                continue
            referenced.add(link)
        for ref in sorted(referenced):
            err = check_within_root(sdir, ref, rel_skill)
            if err:
                errors.append(err)

    # Verify umbrella orchestrator routes to every sibling skill when invoked via 'exitzero'.
    orch_md = skills_dir / "exitzero" / "SKILL.md"
    if not orch_md.is_file():
        errors.append("skills/exitzero/SKILL.md: required umbrella trigger skill missing.")
    else:
        orch_text = orch_md.read_text(encoding="utf-8")
        orch_fm, orch_body, _ = parse_frontmatter(orch_text, "skills/exitzero/SKILL.md")
        orch_desc = str(orch_fm.get("description", ""))
        if "exitzero" not in orch_desc.lower():
            errors.append("skills/exitzero/SKILL.md: description must mention 'exitzero' trigger keyword so agents auto-activate it.")
        for sdir in skill_dirs:
            if sdir.name == "exitzero":
                continue
            if not re.search(rf"`{re.escape(sdir.name)}`", orch_body):
                errors.append(f"skills/exitzero/SKILL.md: does not route to sibling skill '{sdir.name}'. Add backtick reference so exitzero covers all skills.")

    return len(skill_dirs), errors


def verify_manifests(root: Path) -> list[str]:
    errors: list[str] = []
    seen_versions: dict[str, str] = {}
    seen_names: dict[str, str] = {}

    for mpath in MANIFEST_PATHS:
        full = root / mpath
        if not full.is_file():
            errors.append(f"{mpath}: required plugin manifest missing.")
            continue
        try:
            data = json.loads(full.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{mpath}: invalid JSON ({exc}).")
            continue

        if mpath.endswith("marketplace.json"):
            plugins = data.get("plugins")
            if not isinstance(plugins, list) or not plugins:
                errors.append(f"{mpath}: 'plugins' must be a non-empty list.")
                continue
            entry = plugins[0]
            src = entry.get("source", "")
            err = check_within_root(root, src, mpath)
            if err:
                errors.append(err)
            skills_rel = entry.get("skills", "")
            err = check_within_root(root, skills_rel, mpath)
            if err:
                errors.append(err)
            if entry.get("name"):
                seen_names[mpath] = entry["name"]
            if entry.get("version"):
                seen_versions[mpath] = entry["version"]
            continue

        for key in ("name", "version", "description", "license", "skills"):
            if not data.get(key):
                errors.append(f"{mpath}: missing required field '{key}'.")
        skills_rel = data.get("skills", "")
        if isinstance(skills_rel, str):
            err = check_within_root(root, skills_rel, mpath)
            if err:
                errors.append(err)
        if data.get("name"):
            seen_names[mpath] = data["name"]
        if data.get("version"):
            seen_versions[mpath] = data["version"]

    if len(set(seen_names.values())) > 1:
        errors.append(f"Plugin manifest name mismatch: {seen_names}. Keep all manifests aligned.")
    if len(set(seen_versions.values())) > 1:
        errors.append(f"Plugin manifest version mismatch: {seen_versions}. Keep all manifests aligned.")
    return errors


def verify_security_and_hygiene(root: Path, release_mode: bool) -> list[str]:
    errors: list[str] = []
    self_path = (root / "scripts/verify.py").resolve()
    test_path = (root / "tests/test_verify.py").resolve()

    for path in sorted(root.rglob("*")):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        rel = path.relative_to(root).as_posix()
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        # Bidi/invisible control characters are banned everywhere, including self.
        bad_chars = sorted({ch for ch in BIDI_CONTROL_CHARS if ch in content})
        if bad_chars:
            codes = ", ".join(f"U+{ord(c):04X}" for c in bad_chars)
            errors.append(f"{rel}: contains invisible/bidi control character(s) ({codes}); remove hidden Unicode.")

        cite_marker = "[" + "cite:"
        if cite_marker in content:
            errors.append(f"{rel}: contains internal draft citation marker; remove draft citation tags.")

        if path.suffix == ".py":
            try:
                ast.parse(content, filename=rel)
            except SyntaxError as exc:
                errors.append(f"{rel}:{exc.lineno}: Python syntax error ({exc.msg}). Fix syntax before running checks.")

        # Skip self-definition files for static regex and release-placeholder pattern checks.
        if path.resolve() not in (self_path, test_path):
            for rule_id, pattern, fix_hint in SECURITY_CONTENT_RULES:
                if pattern.search(content):
                    errors.append(f"{rel}: security check '{rule_id}' triggered. {fix_hint}")

            if release_mode:
                for pid, pattern in PLACEHOLDER_PATTERNS:
                    if pattern.search(content):
                        errors.append(f"{rel}: release blocker '{pid}' unreplaced; customize before public release.")

    return errors


def verify_required_files(root: Path) -> list[str]:
    return [
        f"{name}: required repository legal/governance file missing."
        for name in REQUIRED_ROOT_FILES
        if not (root / name).is_file()
    ]


def verify_readme_links(root: Path) -> list[str]:
    readme = root / "README.md"
    if not readme.is_file():
        return []
    text = readme.read_text(encoding="utf-8")
    candidates = set(MARKDOWN_LINK_PATTERN.findall(text)) | set(HTML_ATTR_PATH_PATTERN.findall(text))
    errors: list[str] = []
    for raw in sorted(candidates):
        target = raw.split("#", 1)[0].split("?", 1)[0].strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        err = check_within_root(root, target, "README.md")
        if err:
            errors.append(err)
    return errors


def verify_repo(root: Path, max_desc: int = 200, release_mode: bool = False) -> tuple[int, list[str]]:
    errors: list[str] = []
    errors.extend(verify_required_files(root))
    errors.extend(verify_readme_links(root))
    skill_count, skill_errors = verify_skills(root, max_desc=max_desc)
    errors.extend(skill_errors)
    errors.extend(verify_manifests(root))
    errors.extend(verify_security_and_hygiene(root, release_mode=release_mode))
    return skill_count, errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify agent skills repository structure, security, and legal hygiene.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--max-desc", type=int, default=200, help="Max SKILL.md description length (default: 200).")
    parser.add_argument("--release", action="store_true", help="Fail if template placeholders remain unreplaced.")
    args = parser.parse_args()

    skill_count, errors = verify_repo(args.root, max_desc=args.max_desc, release_mode=args.release)
    if errors:
        print(f"FAIL ({len(errors)} issue(s)) across {skill_count} skill(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    mode = "release" if args.release else "template"
    print(f"PASS ({mode}): {skill_count} skills, {len(MANIFEST_PATHS)} manifests, {len(REQUIRED_ROOT_FILES)} legal/governance files, 0 issues.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

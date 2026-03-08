#!/usr/bin/env python3
"""Validate all plugins in the DS Skills Marketplace."""

import json
import os
import re
import sys
from pathlib import Path

ERRORS = []
WARNINGS = []
STATS = {"plugins": 0, "skills": 0, "commands": 0}


def error(msg: str):
    ERRORS.append(msg)
    print(f"  ❌ {msg}")


def warn(msg: str):
    WARNINGS.append(msg)
    print(f"  ⚠️  {msg}")


def ok(msg: str):
    print(f"  ✅ {msg}")


def parse_frontmatter(filepath: Path) -> dict:
    """Parse YAML-like frontmatter from a markdown file."""
    content = filepath.read_text(encoding="utf-8")
    match = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return {}
    fm = {}
    for line in match.group(1).strip().split("\n"):
        if ":" in line:
            key, _, value = line.partition(":")
            fm[key.strip()] = value.strip().strip('"').strip("'")
    return fm


def validate_skill(skill_dir: Path, plugin_name: str):
    """Validate a single skill directory."""
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.exists():
        error(f"{plugin_name}/{skill_dir.name}: missing SKILL.md")
        return

    fm = parse_frontmatter(skill_file)
    if not fm.get("name"):
        error(f"{plugin_name}/{skill_dir.name}: SKILL.md missing 'name' in frontmatter")
    elif fm["name"] != skill_dir.name:
        error(
            f"{plugin_name}/{skill_dir.name}: SKILL.md name '{fm['name']}' "
            f"does not match directory name '{skill_dir.name}'"
        )
    else:
        ok(f"{plugin_name}/{skill_dir.name}: name matches")

    if not fm.get("description"):
        error(f"{plugin_name}/{skill_dir.name}: SKILL.md missing 'description' in frontmatter")

    STATS["skills"] += 1


def validate_command(cmd_file: Path, plugin_name: str):
    """Validate a single command file."""
    fm = parse_frontmatter(cmd_file)
    if not fm.get("description"):
        error(f"{plugin_name}/commands/{cmd_file.name}: missing 'description' in frontmatter")

    STATS["commands"] += 1


def validate_plugin(plugin_dir: Path):
    """Validate a single plugin directory."""
    plugin_name = plugin_dir.name
    print(f"\n📦 {plugin_name}")

    # Check plugin.json
    plugin_json = plugin_dir / ".claude-plugin" / "plugin.json"
    if not plugin_json.exists():
        error(f"{plugin_name}: missing .claude-plugin/plugin.json")
    else:
        try:
            data = json.loads(plugin_json.read_text(encoding="utf-8"))
            if data.get("name") != plugin_name:
                error(
                    f"{plugin_name}: plugin.json name '{data.get('name')}' "
                    f"does not match directory name"
                )
            for field in ("version", "description"):
                if not data.get(field):
                    error(f"{plugin_name}: plugin.json missing '{field}'")
            ok(f"plugin.json valid")
        except json.JSONDecodeError as e:
            error(f"{plugin_name}: plugin.json is not valid JSON: {e}")

    # Check README.md
    readme = plugin_dir / "README.md"
    if not readme.exists():
        warn(f"{plugin_name}: missing README.md")

    # Validate skills
    skills_dir = plugin_dir / "skills"
    if skills_dir.exists():
        for skill_dir in sorted(skills_dir.iterdir()):
            if skill_dir.is_dir():
                validate_skill(skill_dir, plugin_name)
    else:
        warn(f"{plugin_name}: no skills/ directory")

    # Validate commands
    commands_dir = plugin_dir / "commands"
    if commands_dir.exists():
        for cmd_file in sorted(commands_dir.iterdir()):
            if cmd_file.suffix == ".md":
                validate_command(cmd_file, plugin_name)
    else:
        warn(f"{plugin_name}: no commands/ directory")

    STATS["plugins"] += 1


def main():
    root = Path(__file__).parent

    # Validate marketplace.json
    marketplace = root / ".claude-plugin" / "marketplace.json"
    print("🏪 Marketplace")
    if marketplace.exists():
        try:
            data = json.loads(marketplace.read_text(encoding="utf-8"))
            ok(f"marketplace.json valid — {len(data.get('plugins', []))} plugins listed")
        except json.JSONDecodeError as e:
            error(f"marketplace.json is not valid JSON: {e}")
    else:
        error("Missing .claude-plugin/marketplace.json")

    # Find and validate all plugin directories
    plugin_dirs = sorted(
        d for d in root.iterdir()
        if d.is_dir() and d.name.startswith("ds-") and (d / ".claude-plugin").exists()
    )

    if not plugin_dirs:
        error("No plugin directories found (expected ds-* directories with .claude-plugin/)")

    for plugin_dir in plugin_dirs:
        validate_plugin(plugin_dir)

    # Summary
    print(f"\n{'='*50}")
    print(f"📊 Summary: {STATS['plugins']} plugins, {STATS['skills']} skills, {STATS['commands']} commands")
    if ERRORS:
        print(f"❌ {len(ERRORS)} error(s)")
    if WARNINGS:
        print(f"⚠️  {len(WARNINGS)} warning(s)")
    if not ERRORS and not WARNINGS:
        print("✅ All validations passed!")

    return 1 if ERRORS else 0


if __name__ == "__main__":
    sys.exit(main())

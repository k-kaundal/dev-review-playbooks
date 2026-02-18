#!/usr/bin/env python3
"""Validate that all SKILL.md files have required YAML frontmatter fields."""

import os
import sys
import yaml

REQUIRED_FIELDS = ["name", "description"]
ERRORS = []

def parse_frontmatter(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    if not content.startswith("---"):
        return None, f"{filepath}: Missing frontmatter (file must start with ---)"

    parts = content.split("---", 2)
    if len(parts) < 3:
        return None, f"{filepath}: Malformed frontmatter (missing closing ---)"

    try:
        data = yaml.safe_load(parts[1])
        return data, None
    except yaml.YAMLError as e:
        return None, f"{filepath}: Invalid YAML in frontmatter — {e}"

def validate_skill(filepath):
    data, error = parse_frontmatter(filepath)
    if error:
        ERRORS.append(error)
        return

    for field in REQUIRED_FIELDS:
        if field not in data or not data[field]:
            ERRORS.append(f"{filepath}: Missing required frontmatter field '{field}'")

def find_skill_files(root="."):
    for dirpath, _, filenames in os.walk(root):
        # Skip hidden dirs and node_modules
        if any(part.startswith(".") or part == "node_modules" for part in dirpath.split(os.sep)):
            continue
        for filename in filenames:
            if filename == "SKILL.md":
                yield os.path.join(dirpath, filename)

def main():
    skill_files = list(find_skill_files())

    if not skill_files:
        print("⚠️  No SKILL.md files found")
        sys.exit(1)

    print(f"🔍 Validating {len(skill_files)} SKILL.md file(s)...\n")

    for filepath in sorted(skill_files):
        validate_skill(filepath)
        status = "✅" if not any(filepath in e for e in ERRORS) else "❌"
        print(f"  {status} {filepath}")

    print()

    if ERRORS:
        print("❌ Validation failed:\n")
        for error in ERRORS:
            print(f"  • {error}")
        sys.exit(1)
    else:
        print("✅ All SKILL.md files are valid!")

if __name__ == "__main__":
    main()
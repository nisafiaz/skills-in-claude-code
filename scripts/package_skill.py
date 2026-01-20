#!/usr/bin/env python3
import os
import sys
import argparse
import zipfile
from pathlib import Path
import yaml


def validate_skill(skill_path):
    """Validate that the skill has the required structure and content."""
    skill_dir = Path(skill_path)

    errors = []

    # Check if SKILL.md exists
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        errors.append("SKILL.md file is missing")
    else:
        # Check if SKILL.md has valid YAML frontmatter
        with open(skill_md, 'r', encoding='utf-8') as f:
            content = f.read()

        if not content.startswith('---'):
            errors.append("SKILL.md must start with YAML frontmatter (---)")
        else:
            # Extract frontmatter
            parts = content.split('---', 2)
            if len(parts) < 3:
                errors.append("SKILL.md must have proper YAML frontmatter (--- ... ---)")
            else:
                frontmatter = parts[1]
                try:
                    data = yaml.safe_load(frontmatter)
                    if not data:
                        errors.append("SKILL.md frontmatter is empty")
                    elif 'name' not in data or 'description' not in data:
                        errors.append("SKILL.md frontmatter must contain 'name' and 'description' fields")
                    else:
                        # Validate skill name
                        skill_name = data['name']
                        if not skill_name.replace('-', '').replace('_', '').isalnum():
                            errors.append(f"Skill name '{skill_name}' contains invalid characters (only alphanumeric, hyphens, and underscores allowed)")

                        # Validate description
                        description = data['description']
                        if not description.strip():
                            errors.append("Description field in SKILL.md cannot be empty")

                        # Check for trigger phrases in description
                        desc_lower = description.lower()
                        if 'use' not in desc_lower and 'when' not in desc_lower:
                            print(f"Warning: Description in SKILL.md should indicate when to use the skill")

                except yaml.YAMLError as e:
                    errors.append(f"Invalid YAML in SKILL.md frontmatter: {str(e)}")

    # Check for required directories
    required_dirs = ['scripts', 'references', 'assets']
    for dir_name in required_dirs:
        dir_path = skill_dir / dir_name
        if not dir_path.exists():
            print(f"Warning: {dir_name} directory is missing (not required but often useful)")

    # Validate that directories are actually directories, not files
    for item in skill_dir.iterdir():
        if item.is_file() and item.name in required_dirs:
            errors.append(f"'{item.name}' should be a directory, not a file")

    return errors


def package_skill(skill_path, output_dir=None):
    """Package the skill into a .skill file."""
    skill_dir = Path(skill_path)

    if not skill_dir.exists():
        raise FileNotFoundError(f"Skill directory does not exist: {skill_dir}")

    if not skill_dir.is_dir():
        raise ValueError(f"Path is not a directory: {skill_dir}")

    # Validate the skill first
    errors = validate_skill(skill_path)
    if errors:
        print("Validation errors found:")
        for error in errors:
            print(f"  - {error}")
        raise ValueError("Skill validation failed")

    # Determine skill name from SKILL.md
    skill_md = skill_dir / "SKILL.md"
    with open(skill_md, 'r', encoding='utf-8') as f:
        content = f.read()

    parts = content.split('---', 2)
    frontmatter = parts[1]
    data = yaml.safe_load(frontmatter)
    skill_name = data['name']

    # Determine output path
    if output_dir is None:
        output_dir = Path.cwd()
    else:
        output_dir = Path(output_dir)

    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{skill_name}.skill"

    # Create the zip archive
    with zipfile.ZipFile(output_file, 'w', zipfile.ZIP_DEFLATED) as zipf:
        # Add all files from the skill directory
        for file_path in skill_dir.rglob('*'):
            if file_path.is_file():
                # Add file to zip with relative path
                arcname = file_path.relative_to(skill_dir)
                zipf.write(file_path, arcname)

    print(f"Skill packaged successfully: {output_file}")
    return output_file


def main():
    parser = argparse.ArgumentParser(description="Package a skill into a distributable .skill file")
    parser.add_argument("skill_path", help="Path to the skill directory")
    parser.add_argument("--output-dir", "-o", help="Output directory for the packaged skill (default: current directory)")

    args = parser.parse_args()

    try:
        packaged_file = package_skill(args.skill_path, args.output_dir)
        print(f"Skill successfully packaged as {packaged_file}")
    except Exception as e:
        print(f"Error packaging skill: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
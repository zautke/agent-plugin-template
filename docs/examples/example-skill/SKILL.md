---
name: example-skill
description: Demonstrates the Agent Plugins skill layout. Use when validating that this plugin is installed correctly, when scaffolding a new skill from this template, or when testing skill discovery, activation, or references loading.
---

# Example Skill

This skill exists so the template plugin is installable and its discovery path can be verified end to end. Replace it with a real skill.

## When to use

- Verifying that the plugin installed correctly in a client.
- Scaffolding a new skill: copy this directory, rename it, and edit `SKILL.md`.

## How to use

1. Confirm the skill loads (the client lists `example-skill`).
2. Ask the agent to "run the example skill checklist".
3. The agent walks through the checklist below.

## Checklist

- [ ] `SKILL.md` frontmatter parses (`name` matches the directory name).
- [ ] `references/REFERENCE.md` loads on demand.
- [ ] `scripts/example.sh` runs and exits 0.

For the full checklist and naming rules, see `references/REFERENCE.md`.

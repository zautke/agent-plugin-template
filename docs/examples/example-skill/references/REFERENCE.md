# Example Skill Reference

## Naming rules (Agent Skills spec)

- `name`: 1-64 chars, lowercase alphanumerics and hyphens, no leading/trailing hyphen, no consecutive hyphens, must equal the parent directory name.
- `description`: 1-1024 chars; say what the skill does AND when to use it; include trigger keywords.
- Keep `SKILL.md` under ~500 lines; move detail here.
- Relative paths only, resolved from the skill root. No deep nesting.

## Layout

```
skills/<name>/
├── SKILL.md        # required
├── references/     # on-demand docs (this file)
├── scripts/        # executable helpers
└── assets/         # static resources
```

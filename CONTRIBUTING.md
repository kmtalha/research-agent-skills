# Contributing to Research Agent Skills

Contributions are welcome—whether adding a new domain skill, improving an MCP tool, or refining verification scripts.

## How to Contribute

1. **Fork & Clone** the repository.
2. **Keep Changes Lean & Zero-API-Key:** All bundled MCP tools should rely on free, public APIs without mandatory API keys.
3. **Follow Skill Frontmatter Rules:** Every `SKILL.md` under `router/` or `skills/` must include valid YAML frontmatter (`name` and `description`), wrapping any description containing `: ` or ` #` in double quotes.
4. **Run Validation Before Opening a PR:**
   ```bash
   python scripts/validate_skills.py
   ```
5. **Submit a Pull Request** describing what you added or improved and how you tested it.

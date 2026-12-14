# oca-skills

Agent skills for working with the OCA conventions. One source tree serves
Claude Code as a plugin and the other agents through `scripts/install.sh`.

`CLAUDE.md` is a symlink to this file: edit `AGENTS.md`.

## Repository layout

| Path | Purpose |
| --- | --- |
| `.claude-plugin/plugin.json` | Claude Code plugin manifest. No `version`: an install follows the commits of `master`. |
| `.claude-plugin/marketplace.json` | Marketplace `oca` with one plugin, the repository root (`"source": "./"`), so `references/` is installed too. |
| `skills/<skill>/SKILL.md` | One skill per folder. Files only this skill reads go in its subfolders (`guidelines/`, `versions/`). |
| `references/` | Text shared by several skills, linked as `../../references/<file>.md`. |
| `scripts/install.sh` | Copies `skills/` and `references/` to `~/.agents` (or `<project>/.agents`) for the agents without the plugin. |
| `scripts/check_skills.py`, `tests/` | Format checker and the tests; the GitHub workflow runs both. |

## Adding a skill

1. Create `skills/<skill>/SKILL.md` with a YAML header: `name` equal to the
   folder, and `description` saying what it does and when to use it.
2. Keep `SKILL.md` under 500 lines; move detail to files in subfolders and link
   them with relative links.
3. Shared text goes in `references/`. Link it relatively, never with
   `${CLAUDE_PLUGIN_ROOT}`: other agents do not expand it.
4. Add the skill to the table in `README.md`. No manifest changes: the plugin
   finds every `skills/*/SKILL.md`.

Renaming or removing a skill folder breaks it for its users: say so in the PR.

## Install and test

```bash
python3 -m unittest discover -s tests -v   # validator and install.sh
python3 scripts/check_skills.py            # format, links and manifests
claude plugin validate .                   # plugin and marketplace manifests
claude --plugin-dir .                      # this tree as the plugin, one session
scripts/install.sh --project /tmp/try      # the copy other agents read
```

In a session started with `--plugin-dir`, run `/reload-plugins` after an edit.

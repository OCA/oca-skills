# oca-skills

Agent skills for working with the OCA conventions. One source tree serves
Claude Code as a plugin and the other agents through `scripts/install.sh`.

`CLAUDE.md` is a symlink to this file: edit `AGENTS.md`. The words, names and
layout below hold for every skill, even when the source it was adapted from
says otherwise.

## Repository layout

| Path | Purpose |
| --- | --- |
| `.claude-plugin/plugin.json` | Claude Code plugin manifest. No `version`: an install follows the commits of `master`. |
| `.claude-plugin/marketplace.json` | Marketplace `oca` with one plugin, the repository root (`"source": "./"`), so `references/` is installed too. |
| `skills/<skill>/SKILL.md` | One skill per folder. Files only this skill reads go in its subfolders (`references/`, `versions/`, see below). |
| `references/` | Text shared by several skills, linked as `../../references/<file>.md`. |
| `scripts/install.sh` | Copies `skills/` and `references/` to `~/.agents` (or `<project>/.agents`) for the agents without the plugin. |
| `scripts/check_skills.py`, `tests/` | Format checker and the tests; the GitHub workflow runs both. |

Inside a skill:

```
skills/<skill>/
    SKILL.md                         header, procedure, the table of sections
    references/<topic>.md            the detail: one topic per file
    references/generic.md            the rules that hold in every version
    references/<from>-to-<to>.md     rules for a range of versions
    references/<from>-and-later.md   rules from a version on
    versions/<version>.md            what changes in one version: 20.0.md
```

- File and folder names are lowercase, words joined by hyphens. The only
  uppercase names are `SKILL.md` and the repository files (`README.md`,
  `AGENTS.md`, `LICENSE`, `CONTRIBUTING.md`).
- `references/` is the folder name of the Agent Skills format
  (agentskills.io). Do not name it after the kind of content.

## Adding a skill

1. Create `skills/<skill>/SKILL.md` with a YAML header: `name` equal to the
   folder, and `description` saying what it does and when to use it.
2. Keep `SKILL.md` under 500 lines; move detail to files in subfolders and link
   them with relative links.
3. Shared text goes in `references/`. Link it relatively, never with
   `${CLAUDE_PLUGIN_ROOT}`: other agents do not expand it.
4. Add the skill to the table in `README.md`. No manifest changes: the plugin
   finds every `skills/*/SKILL.md`.
5. Put what the skill needs from the machine or the session (a CLI and its
   login, an environment variable, a connector) in its `## Requirements`
   section, never in its `description`. A skill that needs only the files it
   works on has none.

The section is a table with one row per requirement:

```markdown
| Needed for | Requirement | Check and fix |
|---|---|---|
| all | `git` | `git --version`; install it |
| Reading the PR | `gh` logged in to github.com | `gh auth status`; `gh auth login` |
```

"Needed for" is `all` or the step that uses it. When a requirement is
missing, the skill stops the part that needs it (the whole skill for `all`)
and gives the user the fix; it never installs a tool, logs in or sets a
variable for them.

Renaming or removing a skill folder breaks it for its users: say so in the PR.

Text that several skills need lives once in `references/`, and each skill
points to it: a copy in each skill drifts. A skill that needs the Odoo version
points to `references/find-the-version.md` in the first step of its procedure.
A skill names another skill by its name (`` see `oca-git` ``), never by a
path.

## Vocabulary

One word for one thing. Use the term in the first column. A synonym is
accepted, so do not rewrite text only to replace it; an alternative under
"Not" is a mistake.

| Term | Meaning | Synonym | Not |
| --- | --- | --- | --- |
| addon | The unit Odoo installs: a folder with a `__manifest__.py`. | module, the word of the Odoo code (`ir.module.module`) | |
| addons repository | An OCA repository that holds addons (`OCA/sale-workflow`). | | module repository |
| version | An Odoo series, written with its minor number: `16.0`, `20.0`. In headings and file names a range uses the major numbers only (`16-to-19`), because a dot breaks the anchor of a heading. | | `v16`, `Odoo 16` |
| addon version | The `version` key of `__manifest__.py`: `20.0.1.0.0`. | module version | |
| version branch | The branch of an addons repository named after a version (`20.0`). In OCA the branch is the version. | | |
| PR | A GitHub pull request. Write `pull request` in full only in the `description` of a skill, where people type both. | | |
| skill | A folder of `skills/` with a `SKILL.md`. | | |
| procedure | The numbered steps of a skill, under `## Procedure`. | | protocol, process, workflow |
| convention | A set of rules that holds on every change, without anyone asking for it: the commit format, the coding rules. | | guideline skill |
| rule | One statement a convention or a skill asks for. | | |
| section | A heading of a reference file, linked from the table of its skill. | | guideline |
| reference file | A file of a `references/` folder: the detail a `SKILL.md` links to. | | guideline file |
| version file | A file of `versions/`: what changes in one version. | | |
| finding | One problem a review or an audit reports. | | issue, remark |
| Odoo skill | A skill published by Odoo in `odoo/odoo` (`odoo-guidelines`, `odoo-git`...). | | |

"The OCA guidelines" is the name of the OCA coding rules, which
`oca-guidelines` and `oca-web-guidelines` carry. It is not a generic word for
a rule or a file.

## Skill names

- `oca-<verb>-<artifact>`: lowercase letters, digits and hyphens, 64
  characters at most. The verb is the job, the artifact what the job acts on:
  `oca-migrate-addon`, `oca-review-pr`, `oca-audit-security`. The model
  matches a request against the job, and the artifact tells apart two skills
  with the same verb.
- A convention shipped as a skill keeps its noun name (`oca-git`,
  `oca-guidelines`, `oca-web-guidelines`). A convention must reach the agent
  on every change, and a skill loads only when the model picks it: these are
  to become always-on text, a separate proposal. Until then, a new convention
  follows their layout.
- The `name` of the header equals the folder name. Renaming a skill renames
  it for everyone who installed it: treat it as a breaking change.
- No version in the name. A skill covers several versions and reads the right
  version file.
- The `description` says what the skill covers and when to use it, in 1024
  characters at most.

## Sections of a SKILL.md

These headings are fixed: a skill that has the part uses the name as it is.

- `# <title>`: what the skill is for, naming its object (`Migrating an OCA
  addon`), followed by a paragraph that says what it covers.
- `## Requirements`: what the skill needs to run, right after the title
  paragraph (see _Adding a skill_).
- `## Procedure`: the numbered steps, near the top.
- `## Rules`: the rules that hold over the whole procedure.
- The table of sections, with the header `| Section | Read it when |`: one
  row per section of a reference file, linked to its anchor.
- `## If an Odoo skill is also loaded`: which rules win, and which ones of
  the Odoo skill to ignore. It comes after the sections specific to the
  skill; only `## Examples` may follow it.

## Writing

- English, present tense, imperative for an instruction ("Read",
  "Report").
- Lines of 80 characters at most in Markdown, except tables.
- ASCII punctuation.
- A rule says why when the reason is not obvious. The reader is an agent and
  a person: both need the reason to judge a case the rule does not cover.

## Install and test

```bash
python3 -m unittest discover -s tests -v   # validator and install.sh
python3 scripts/check_skills.py            # format, links and manifests
claude plugin validate .                   # plugin and marketplace manifests
claude --plugin-dir .                      # this tree as the plugin, one session
scripts/install.sh --project /tmp/try      # the copy other agents read
```

In a session started with `--plugin-dir`, run `/reload-plugins` after an edit.

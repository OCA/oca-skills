# Find the Odoo version

Several skills read files by Odoo version. Find the version the code targets
in this order:

- the git branch: OCA names it after the version, `20.0` or `20.0-<topic>`
  (for a PR, its base branch);
- else `version` in the addon's `__manifest__.py` (`20.0.1.0.0` is 20.0);
- else, if you have an Odoo checkout, `version_info` in `odoo/release.py`
  (that is the version of the checkout, which may not be the addon's).

If they disagree, trust the branch (in a migration the manifest keeps the old
version until it is bumped), and say which source you used.

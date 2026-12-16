`$repo` is the OCA repository that hosts the module, `$module` its name,
`$user_org` your GitHub login or organization, `$to` the target version
(`19.0`) and `$from` the version of the branch the module comes from (`18.0`).

# Before migrating

- Update yourself with the latest OCA conventions:
  <https://odoo-community.org/page/contributing>.
- Subscribe to the mailing list of the project that owns the repository:
  <https://odoo-community.org/groups>.
- Look for an existing migration PR, open or closed, so that nobody does
  the work twice: `gh pr list -R OCA/$repo --state all --search "$module"`,
  and the issue "Migration to version `$to`" of the repository.
- Check that the module is still needed in `$to`: its features may now be in
  Odoo, or in another OCA module. Search the fields, methods and views in
  the Odoo source of `$to`, and the `renamed_modules` and `merged_modules` of
  `openupgrade_scripts/apriori.py` in OpenUpgrade for `$to`. If they are
  covered, say so before migrating: drop the module, or reduce it to what is
  left.
- Check that the dependencies of the module exist in `$to`, OCA ones
  included.
- Check that the authors of the commits you replay
  (`git log --format='%an <%ae>' origin/$to..` after `git am`) are covered by
  the OCA CLA: the CLA check of the PR fails otherwise. A company CLA covers
  only the addresses it lists, so rewriting an author to a company address
  fixes nothing unless that address is listed.
- On the GitHub issue of the repository named "Migration to version `$to`",
  announce which modules you want to migrate.
- Install pre-commit:
  <https://github.com/OCA/maintainer-tools/wiki/Install-pre-commit>.

# The git process

The module is brought from the branch of the previous version, with its
history, and then adapted.

```
git clone https://github.com/OCA/$repo -b $to
cd $repo
git checkout -b $to-mig-$module origin/$to
git format-patch --keep-subject --stdout origin/$to..origin/$from -- $module | git am -3 --keep
pre-commit run -a   # linters and formatters; ignore the pylint errors at this stage
git add -A
git commit -m "[IMP] $module: pre-commit auto fixes" --no-verify
```

- Do all the formatting in that one commit, the first time.
- There may be nothing to commit after pre-commit. Then ignore the message
  "nothing to commit".
- To reduce the commits of the bots, see
  [Squash the administrative commits](#squash-the-administrative-commits).

`oca-port` (<https://github.com/OCA/oca-port>) runs these steps for you: it
creates the branch, replays the commits, makes the pre-commit commit and
the `[MIG]` commit with the version bump. The source can be a branch of a
fork, for a module that never reached OCA. Its prompts need answers: run it
interactively, or feed them (`yes y | oca-port ...`); `--non-interactive`
only reports what it would do. Adapt the module afterwards and amend the
`[MIG]` commit.

Then adapt the module to the target version (see the tasks in `tasks.md` and
the file of the version), and upload it:

```
git add --all
git commit -m "[MIG] $module: Migration to $to"
git remote add $user_org git@github.com:$user_org/$repo.git   # needs an SSH key in your GitHub account
# or
git remote add $user_org https://github.com/$user_org/$repo.git   # asks for user and password each time
git push $user_org $to-mig-$module --set-upstream
```

# Squash the administrative commits

Optional: it reduces the noise of the PR.

- Fold each bot commit (`OCA-git-bot`, `oca-travis`, `oca-transbot`,
  `weblate`: `[UPD] README.rst`, `[UPD] Update $module.pot`, "Update
  translation files") into the commit that produced it.
- Squash translation commits together only when they have the same
  translator and the same language ("Added translation using Weblate" and
  "Translated using Weblate" by one person in one language). Never across
  translators or languages, and never a translator's commit into a bot or
  code commit: it would erase the authorship.
- Moving commits can conflict. Make two passes: fixups that need no
  reordering first, then the ones that do. On a conflict, abort the rebase
  and leave those commits as they are.
- An agent has no interactive editor for `git rebase -i`: give it the edits
  through `GIT_SEQUENCE_EDITOR="sed -i -e '<edits>'" git rebase -i origin/$to`.
  `git config rebase.instructionFormat "(%an <%ae>) %s"` shows the author of
  each line of the todo list.
- A history rewrite runs the commit hooks on every amended commit, and they
  leave generated files behind: amend with `--no-verify` during the rebase.

# If the module is renamed

Rename the whole commit history. If you do not, the next version brings only
the latest commit, because the commands above follow the old name.

With older versions of git:

```
git filter-branch --tree-filter 'if [ -d $module ]; then mv $module $new_module_name; fi' HEAD
git rebase origin/$to
```

With newer ones:

```
git filter-repo --path-rename $module/:$new_module_name/ --refs HEAD --force
```

# A patch that does not apply

The process can stop with `error: ...: patch does not apply`. One cause is a
patch that removes a whole file, which `git am` cannot resolve. Add
`--ignore-whitespace` to the `git am` command: the conflicts that remain are
solved the usual way.

```
git am --abort
git format-patch --keep-subject --stdout origin/$to..origin/$from -- <module path> | git am -3 --keep --ignore-whitespace
# resolve the conflicts (for example git rm <file>)
git add --all
git am --continue
```

# Open the PR

Follow the link that git prints after the push, or see how to create a PR
from a fork in the GitHub documentation. Name it
`[$to][MIG] <module>: Migration to $to`, so that it can be found and nobody
duplicates the work.

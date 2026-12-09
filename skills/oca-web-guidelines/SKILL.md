---
name: oca-web-guidelines
description: >-
  Conventions for the JavaScript, Owl templates and CSS of an OCA addon, Odoo
  16.0 to 20.0, Owl components only: where files go, hooks and reactivity of
  Owl 2 and Owl 3, patching, RPC calls, assets, icons, SCSS, and tour and test
  rules. Use when you write, review or move files under static/src/ or
  static/tests/ of an OCA repository, add an Owl component, a template or a
  tour, or ask how to extend the web client, even if the user does not say
  "JavaScript".
---

# OCA web guidelines

Rules for the web framework code an OCA addon ships in `static/src/` and
`static/tests/`: JavaScript, Owl templates (XML) and SCSS. They do not apply to
`static/lib/`, which holds vendored libraries. They are complete on their own
and do not depend on any Odoo skill.

Only Owl components are covered. If the code is a legacy widget (it extends
`Widget` or `AbstractField`, or uses the old `odoo.define` classes instead of
an Owl component), say so and do not apply these rules to it.

## Protocol

1. Find the Odoo version the code targets, in this order:
   - the git branch: OCA names it after the version, `20.0` or `20.0-<topic>`
     (for a pull request, its base branch);
   - else `version` in the module's `__manifest__.py` (`20.0.1.0.0` is 20.0);
   - else, if you have an Odoo checkout, `version_info` in `odoo/release.py`
     (that is the version of the checkout, which may not be the module's).
   If they disagree, trust the branch (in a migration the manifest keeps the
   old version until it is bumped), and say which source you used.
2. Read [references/generic.md](references/generic.md): the rules that hold in
   every version. Read the sections that match the code you touch, not the
   whole file.
3. Read the file of the version. It says which Owl you are writing for and
   what is specific to that range.

   | Module version | Read |
   | --- | --- |
   | 16.0, 17.0, 18.0, 19.0 | [references/16-to-19.md](references/16-to-19.md) |
   | 20.0 and later | [references/20-and-later.md](references/20-and-later.md) |
   | 15.0 or older, or unknown | none: say the version is not covered and apply only `generic.md` |

4. If you write or change a JavaScript test or a tour, read also the tests
   file of the version. Its limit is not the one of Owl:

   | Module version | Read |
   | --- | --- |
   | 16.0, 17.0 (QUnit) | [references/tests-qunit.md](references/tests-qunit.md) |
   | 18.0 and later (Hoot) | [references/tests-hoot.md](references/tests-hoot.md) |

5. Before you use an API of the constructs table of the version, check that
   the source of the module's Odoo version has it.

| Guideline | Read it when |
| --- | --- |
| [JavaScript basics](references/generic.md#javascript-basics) | writing or formatting any JS file |
| [File layout](references/generic.md#file-layout) | creating a file, or deciding where new code lives |
| [Patching Odoo code](references/generic.md#patching-odoo-code) | extending or overriding behavior that already exists |
| [Batch RPCs](references/generic.md#batch-rpcs) | calling the server from a loop, or twice for one user action |
| [Order concurrent calls](references/generic.md#order-concurrent-calls) | sending a request each time the user acts on the same state |
| [End a sort comparator on a unique key](references/generic.md#end-a-sort-comparator-on-a-unique-key) | writing a comparator for `sort()` or `toSorted()` |
| [Avoid getters](references/generic.md#avoid-getters) | adding a computed value to a class or a component |
| [Give every icon a role and a label](references/generic.md#give-every-icon-a-role-and-a-label) | adding or changing an icon in a template |
| [Assets](references/generic.md#assets) | adding an image, a font or a library |
| [CSS and SCSS](references/generic.md#css-and-scss) | touching `*.scss` or `*.css` |
| [Pair every absence check with a positive one](references/generic.md#pair-every-absence-check-with-a-positive-one) | asserting in a test or a tour that an element is absent |
| [QUnit tests in 16 and 17](references/tests-qunit.md#qunit-tests-in-16-and-17) | adding or registering a JS unit test in 16.0 or 17.0 |
| [Tours in 16 and 17](references/tests-qunit.md#tours-in-16-and-17) | writing a tour in 16.0 or 17.0 |
| [Hoot unit tests in 18 and later](references/tests-hoot.md#hoot-unit-tests-in-18-and-later) | adding or registering a JS unit test in 18.0 or later |
| [Tours in 18 and later](references/tests-hoot.md#tours-in-18-and-later) | writing a tour in 18.0 or later |
| [Hoot: absence checks](references/tests-hoot.md#pair-every-absence-check-with-a-positive-one) | asserting absence in a Hoot test or a tour of 18.0 or later |
| [Freeze the time when a test meets a timer](references/tests-hoot.md#freeze-the-time-when-a-test-meets-a-timer) | a Hoot test that types in a search, opens a delayed popover or debounces |

## If an Odoo skill is also loaded

`odoo-web-guidelines` is written for the Odoo repository and for its newest
version. For an OCA addon use this skill. Where they disagree (patching,
formatting, file names), this one wins.
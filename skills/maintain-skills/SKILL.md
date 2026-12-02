---
name: maintain-skills
description: Use when creating, updating, renaming, or removing a Skill in the Hiyoru Skills repository, or when its README catalog is out of date.
---

# Maintain Skills

Run repository commands from the Hiyoru Skills checkout that contains `scripts/skills.py`. If working from an installed copy of this Skill, locate the target checkout before editing.

## Create or update a Skill

1. Identify one recurring request the Skill should handle and the outcome the user expects. Write the `description` using language a user would use when making that request.
2. For a new Skill, run `uv run scripts/skills.py new <name> --description '<description>'`. For an update, read the existing `SKILL.md` and linked resources so the edit preserves behavior outside the request.
3. Put decisions that affect the outcome in `SKILL.md`. Link long reference material from `references/` at the step where it becomes useful. Before extracting a repeated command to `scripts/`, identify its inputs, working-directory assumptions, and any state supplied by earlier steps.
4. When renaming or removing a Skill, search the checkout for the old name. Update links and explicit invocation examples that refer to it. Regenerate the catalog from the resulting directories.

## Verify

```bash
uv run scripts/skills.py sync
uv run scripts/skills.py check
```

Check modified resource links and exercise any changed script with representative inputs. When the `description` changes, try a request that should activate the Skill and a similar request outside its scope. For example, a Skill that summarizes existing PR feedback should trigger for “把这组评审意见整理成待办” and stay inactive for “帮我评审这段代码”。

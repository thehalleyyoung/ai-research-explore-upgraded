# Agent YAML polish (OpenAI / Codex skill metadata)

Incumbent `agents/openai.yaml` (when present) is a short prompt stub. The upgraded
file adds structured install pointers, invocation examples, and icon paths so
host UIs can surface dual-install UX without reading all of SKILL.md.

## Fields

| Field | Purpose |
|-------|---------|
| `display_name` / `short_description` | Host skill picker |
| `interface.*` | Optional branded chrome + icons |
| `default_prompt` | System/default agent preamble |
| `argument_hint` | Slash tail hint (matches SKILL frontmatter) |
| `invocation_examples` | Copy-paste freeze/explore/verify/resume/audit |
| `install.*` | Paths to install/uninstall/doctor/smoke/validate_args |

## Sync rules

1. `argument_hint` must match SKILL.md frontmatter.
2. `install.script` must remain `install.sh`.
3. Invocation examples must stay consistent with `references/slash_invocation_examples.md`.
4. Do not claim novelty proof in `default_prompt`.

## Verify

```bash
python3 -c "import yaml,sys; yaml.safe_load(open('agents/openai.yaml'))" 2>/dev/null || \
  python3 evals/run_agent_yaml_eval.py
```

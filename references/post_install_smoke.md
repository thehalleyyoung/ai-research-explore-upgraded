# Post-install smoke

`install.sh` verifies required files exist in destinations. That is necessary but
not sufficient: Python scripts can be present yet fail to compile, and
`validate_args` / doctor can be missing from partial copies.

`scripts/post_install_smoke.py` is the fast smoke agents should run after install
(and after uninstall→reinstall) before claiming the skill is ready.

## Usage

```bash
bash install.sh ai-research-explore-upgraded
python3 scripts/post_install_smoke.py
# package-only (CI / no home installs):
python3 scripts/post_install_smoke.py --skip-dest
```

## Checks

1. Critical paths exist (`SKILL.md`, install/uninstall, verify/orchestrate, harness).
2. Critical `.py` files `py_compile`.
3. `doctor.py --skip-dest` PASS.
4. `validate_args.py --schema` returns intents.
5. Unless `--skip-dest`: both Claude and Cursor destinations have `SKILL.md` + `verify_gate.py`.

## Missing destination errors

When a dest is missing, smoke emits:

```text
Missing install destination: ~/.claude/skills/<name>. Run: bash install.sh <name>
```

Incomplete dests emit:

```text
Incomplete destination …: need SKILL.md + scripts/verify_gate.py
```

Do not proceed to campaign freeze until smoke PASS (or explicit `--skip-dest` for package CI).

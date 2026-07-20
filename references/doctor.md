# Doctor (install health)

```bash
python3 scripts/doctor.py --root .
python3 scripts/doctor.py --skip-dest   # package tree only
```

Checks:

1. `SKILL.md` present
2. Required scripts present + `py_compile`
3. Optional: both dual-install destinations contain `SKILL.md`

Read-only — does not install or modify destinations.

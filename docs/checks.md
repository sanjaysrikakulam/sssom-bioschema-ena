# Checks and validators

How to check that this project reproduces, how to rebuild a mapping file, and which validators are used. Run every
command from the project root.

## Check that everything reproduces

```bash
bash reproduce.sh
```

It works in a temporary folder and changes nothing in the project. Expected last line: `All checks passed.`
It checks that:
1. Python and PyYAML are present.
2. The downloaded sources match their recorded sha256 (`sources/manifest.tsv`).
3. The source inventory re-extracts byte for byte from the sources.
4. The target inventory re-extracts byte for byte from the sources.
5. The ENA core-field ids exist in the ENA sample XML schema.
6. The mapping files equal the latest snapshot in `mapping/versions/`.
7. That snapshot rebuilds byte for byte from its own copied inputs.
8. Both mapping files pass the validator with 0 errors.
9. The checklist answers are valid for the workbook.
10. The skill's unit tests pass.
11. The version comparisons in `mapping/comparison/` match their snapshots and regenerate identically.
12. No shared file contains an absolute local path (`/home/...`, `/Users/...`).
13. Optional: both mapping files pass sssom-py's `sssom validate` (SKIP when sssom-py is not installed).
14. The skill names no crosswalk pair of this project (a leak check for the blind benchmark).

## Rebuild a mapping file

The result is identical to the file already there:

```bash
S=.claude/skills/sssom-crosswalk-mapping/scripts
python3 -I $S/build_sssom.py mapping/set_config.main.yaml
python3 -I $S/validate_sssom.py mapping/bioschemas-biosample-0.2-draft_to_ena-erc000053.sssom.tsv --config mapping/set_config.main.yaml
```

Both commands print three warnings per file: the creator is TODO, and there is no author or reviewer ID. They are
expected until a person signs off.

## Validators

Files are validated twice:

| Validator | What it checks | Needs |
|---|---|---|
| `validate_sssom.py` (this project's own, in the skill) | SSSOM 1.0.0 from the pinned schema (`assets/sssom_schema_v1.0.0.yaml`), plus the project rules. This is the gate. | PyYAML only |
| [sssom-py](https://github.com/mapping-commons/sssom-py) `sssom validate` 0.4.23 (the reference SSSOM toolkit, MIT) | The SSSOM schema through [LinkML](https://linkml.io/), the schema language SSSOM is written in. sssom-py 0.4.23 uses `sssom-schema` 1.1.0a6. Optional second check, run by `reproduce.sh` check 13 when installed. | sssom-py 0.4.23 (`pip install sssom==0.4.23`), which brings LinkML |

- Both mapping files pass `sssom validate` (exit 0). Its only warnings are about the four extension columns that
  are not in the SSSOM schema (`No attr for value_transformation`, …).
- It does not report a missing `mapping_set_id` or `license`, because its parser fills in defaults first.
  `validate_sssom.py` reports both. See [learnings.md](learnings.md) L21 (what sssom-py checks and what it does not).

### Install sssom-py

Install it into a local `.venv` (git-ignored):

```bash
bash .claude/skills/sssom-crosswalk-mapping/scripts/setup_sssom_py.sh
```

It uses uv if installed, else `python3 -m venv` + pip, and installs the version pinned in
`.claude/skills/sssom-crosswalk-mapping/assets/requirements-sssom-py.txt` (`sssom==0.4.23`).

What was used here: this machine's Python (3.12, Ubuntu) has no `ensurepip`, so `python3 -m venv .venv` fails and
uv is not installed. The venv was made without pip, and pip was installed from its PyPI wheel after a sha256 check.
These commands reproduce it (checked in a fresh copy of the project, followed by `bash reproduce.sh` with check 13
passing):

```bash
python3 -m venv --without-pip .venv
curl -fsSLO https://files.pythonhosted.org/packages/07/25/ee8c38ae72d66b844ce8eb9711ba905dba21ca1a8a0c960057c41cd23337/pip-26.3-py3-none-any.whl
echo "f3b60b20ffaadd4415ed7957212a38ac63fa4c5fa375bd0f4a797777940fad13  pip-26.3-py3-none-any.whl" | sha256sum -c
.venv/bin/python pip-26.3-py3-none-any.whl/pip install --no-index pip-26.3-py3-none-any.whl
rm pip-26.3-py3-none-any.whl
.venv/bin/pip install -r .claude/skills/sssom-crosswalk-mapping/assets/requirements-sssom-py.txt
.venv/bin/sssom --version
```

Not run here: `setup_sssom_py.sh` on a machine with uv, or with a Python that has `ensurepip`.

<!-- markdownlint-disable -->

# Hardening Report: duriantaco--skylos/v5.13.0

> This file was generated automatically by the hardening agent.

**Policy SHA:** `d636be7e43ef829af6e853da6b3c7566db9f72fe`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **duriantaco--skylos/v5.13.0** was hardened automatically. 2 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### github-env-injection (severity: high)

Step 'Run Skylos Scan' (id: scan) in the composite action writes `echo "diff_base=$BASE" >> "$GITHUB_OUTPUT"`. BASE is built from the inherited env var GITHUB_BASE_REF (BASE="origin/$GITHUB_BASE_REF"), and the value is never passed through the required `printf '%s' ... | tr -d '\n\r'` step before the write. The regex check `^[A-Za-z0-9._/-]+$` limits which characters are allowed, but this check requires the explicit sanitization pipeline right before every write of a workflow-derived value to a special file. Fix: `safe=$(printf '%s' "$BASE" | tr -d '\n\r'); echo "diff_base=$safe" >> "$GITHUB_OUTPUT"`.

Locations:

- `action.yml:263`

### script-injection (severity: high)

Rule (b): in step 'Upload to Skylos Dashboard', the workflow-controlled input inputs.verify-model (env SKYLOS_VERIFY_MODEL_INPUT) is appended to a string variable (`FLAGS="$FLAGS --verify-model $SKYLOS_VERIFY_MODEL_INPUT"`). FLAGS is then expanded unquoted on the command line (`$FLAGS \` in `python -I -m skylos.cli "$SKYLOS_PATH" --confidence "$SKYLOS_CONFIDENCE" $FLAGS --upload`). The value is checked against `^[A-Za-z0-9._:/-]{1,100}$` first, but it is still an unquoted expansion of workflow-controlled data, and it is not an exempt array assignment. Fix: build the flags in a bash array (FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")) and expand it as "${FLAGS[@]}".

Locations:

- `action.yml:360`
- `action.yml:366`

## Iteration Notes

### Iteration 1

**Fixes applied:** github-env-injection, script-injection

**Notes:**

Scan step: diff_base is now passed through printf '%s' | tr -d '\n\r' before it is written to GITHUB_OUTPUT. Upload step: FLAGS is now a bash array built with literal flags plus (--verify-model "$SKYLOS_VERIFY_MODEL_INPUT"), and expanded as "${FLAGS[@]}", so the arguments stay the same. I left the scan step's FLAGS string alone because it only ever holds fixed flag literals.


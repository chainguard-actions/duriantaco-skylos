<!-- markdownlint-disable -->

# Hardening Report: duriantaco--skylos/v5.11.0

> This file was generated automatically by the hardening agent.

**Policy SHA:** `d636be7e43ef829af6e853da6b3c7566db9f72fe`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **duriantaco--skylos/v5.11.0** was hardened automatically. 2 finding(s) were identified and resolved across 2 iteration(s).

## Findings Fixed

### github-env-injection (severity: high)

Step 'Run Skylos Scan' writes a value built from workflow-controlled data to $GITHUB_OUTPUT without the required sanitization pipeline. BASE="origin/$GITHUB_BASE_REF" (github.base_ref) is written with `echo "diff_base=$BASE" >> "$GITHUB_OUTPUT"`. A bash regex check (^[A-Za-z0-9._/-]+$) runs first, but the check calls for `safe=$(printf '%s' "$BASE" | tr -d '\n\r')` immediately before the write.

Locations:

- `action.yml:263`

### script-injection (severity: high)

Rule (b) violation in step 'Upload to Skylos Dashboard'. The input verify-model (SKYLOS_VERIFY_MODEL_INPUT) is added to a string variable with `FLAGS="$FLAGS --verify-model $SKYLOS_VERIFY_MODEL_INPUT"`. That variable is then expanded unquoted in the CLI call (`$FLAGS \` before `--upload`), so the shell word-splits and glob-expands workflow-controlled data. A regex limits the characters, but the expansion is still unquoted. The fix is to build the flags as a bash array (FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")) and expand it as "${FLAGS[@]}".

Locations:

- `action.yml:360`
- `action.yml:366`

## Iteration Notes

### Iteration 1

**Fixes applied:** github-env-injection, script-injection

**Notes:**

Sanitized diff_base with printf|tr -d '\n\r' before writing to GITHUB_OUTPUT; converted the upload step's FLAGS string to a bash array with --verify-model and its value as separate quoted elements, expanded as "${FLAGS[@]}".

### Iteration 2

**Fixes applied:** github-env-injection

**Notes:**

In the 'Run Skylos Image Scan' step of action.yml, the report path is now cleaned with printf '%s' "$REPORT" | tr -d '\n\r' and stored in SAFE_REPORT before it is written to GITHUB_OUTPUT. The rest of the step still uses the original REPORT unchanged. I looked at the step's other GITHUB_OUTPUT writes and found nothing else to fix: they write fixed text, or COUNT, which is the length of a list worked out in Python and so always a whole number. I haven't run the action or a new analysis pass to confirm the finding no longer appears.


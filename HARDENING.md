<!-- markdownlint-disable -->

# Hardening Report: duriantaco--skylos/v5.12.0

> This file was generated automatically by the hardening agent.

**Policy SHA:** `d636be7e43ef829af6e853da6b3c7566db9f72fe`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **duriantaco--skylos/v5.12.0** was hardened automatically. 2 finding(s) were identified and resolved across 2 iteration(s).

## Findings Fixed

### github-env-injection (severity: high)

Step 'Run Skylos Scan' writes `echo "diff_base=$BASE" >> "$GITHUB_OUTPUT"`, where BASE="origin/$GITHUB_BASE_REF". GITHUB_BASE_REF comes from the calling workflow's environment and holds a branch name. An earlier regex allowlist (^[A-Za-z0-9._/-]+$) checks it, and that already blocks newlines. But the check requires the `printf '%s' ... | tr -d '\n\r'` step right before the write, and it is missing. Fix: `safe=$(printf '%s' "$BASE" | tr -d '\n\r'); echo "diff_base=$safe" >> "$GITHUB_OUTPUT"`.

Locations:

- `action.yml:263`

### script-injection (severity: high)

Rule (b): in step 'Upload to Skylos Dashboard', the shell variable FLAGS holds workflow-controlled data and is expanded unquoted. Line 360 appends the input-derived `$SKYLOS_VERIFY_MODEL_INPUT` (inputs.verify-model) to FLAGS (`FLAGS="$FLAGS --verify-model $SKYLOS_VERIFY_MODEL_INPUT"`). Line 366 then expands FLAGS unquoted on the `python -I -m skylos.cli ...` command line (`          $FLAGS \`). A regex allowlist (^[A-Za-z0-9._:/-]{1,100}$) checks the input first, so this is not exploitable today. Still, input data reaches the command line through an unquoted, word-split expansion. Fix: build FLAGS as a bash array (FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")) and expand it as "${FLAGS[@]}". The same unquoted $FLAGS in 'Run Skylos Scan' (line 291) holds only literal flags, so it is not reported.

Locations:

- `action.yml:366`
- `action.yml:360`

## Iteration Notes

### Iteration 1

**Fixes applied:** github-env-injection, script-injection

**Notes:**

Fixed both findings in action.yml. In 'Run Skylos Scan', diff_base now goes through printf '%s' | tr -d '\n\r' before it is written to GITHUB_OUTPUT. The regex allowlist that was already there is unchanged. In 'Upload to Skylos Dashboard', FLAGS is now a bash array: each flag is added with FLAGS+=(...), --verify-model and its value are added as two separate quoted elements, and the array is expanded as "${FLAGS[@]}". Nothing else changed. The scan step's FLAGS holds only fixed flags, so I left it as a string, as the finding said.

### Iteration 1

**Fixes applied:** github-env-injection

**Notes:**

In the 'Run Skylos Image Scan' step of action.yml, the report path is now cleaned before it is written to $GITHUB_OUTPUT: safe_report=$(printf '%s' "$REPORT" | tr -d '\n\r'). The step itself still uses the original $REPORT. This is safe because a temp directory created under RUNNER_TEMP has no newlines in its name, so cleaning does not change the path. The scan step also writes report="skylos-report.json", but that is a fixed string, so I left it alone. Nothing was run to test the change.


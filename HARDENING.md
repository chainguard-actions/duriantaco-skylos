<!-- markdownlint-disable -->

# Hardening Report: duriantaco--skylos/v5.10.0

> This file was generated automatically by the hardening agent.

**Policy SHA:** `d636be7e43ef829af6e853da6b3c7566db9f72fe`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **duriantaco--skylos/v5.10.0** was hardened automatically. 2 finding(s) were identified and resolved across 2 iteration(s).

## Findings Fixed

### github-env-injection (severity: high)

Step 'Run Skylos Image Scan' writes `echo "report=$REPORT" >> "$GITHUB_OUTPUT"`. REPORT comes from REPORT_DIR, which is a mkdtemp path built under the inherited process env var $RUNNER_TEMP. The script reads RUNNER_TEMP rather than setting it, so the calling workflow controls it. The value is written without the required `printf '%s' ... | tr -d '\n\r'` sanitization, so a newline in the path could inject extra outputs.

Locations:

- `action.yml:157`

### github-env-injection (severity: high)

Step 'Run Skylos Scan' writes `echo "diff_base=$BASE" >> "$GITHUB_OUTPUT"`. BASE is built from the inherited env var $GITHUB_BASE_REF (`BASE="origin/$GITHUB_BASE_REF"`), which is untrusted. A regex allowlist (`^[A-Za-z0-9._/-]+$`) restricts it first, but the required `printf '%s' "$BASE" | tr -d '\n\r'` sanitization is not applied immediately before the write to the special file.

Locations:

- `action.yml:263`

## Iteration Notes

### Iteration 1

**Fixes applied:** github-env-injection

**Notes:**

In action.yml, two steps wrote values to $GITHUB_OUTPUT without stripping newlines. Both now pass the value through printf '%s' ... | tr -d '\n\r' first. 'Run Skylos Image Scan' does this for the report path built under $RUNNER_TEMP, and 'Run Skylos Scan' does it for the diff_base value built from $GITHUB_BASE_REF. Each command substitution is a plain assignment, so errexit still works and nothing else in the steps changed. Nothing was run to test the edits.

### Iteration 1

**Fixes applied:** script-injection

**Notes:**

Fixed the script-injection finding in the 'Upload to Skylos Dashboard' step of action.yml. FLAGS used to be a string that was expanded without quotes. It is now a bash array: each flag is added with FLAGS+=(...), the model is added as FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT"), and the array is expanded as "${FLAGS[@]}". The command receives the same arguments as before, and the regex check on verify-model is unchanged. Nothing was run or tested after the edit. The 'Run scan' step still builds its own unquoted $FLAGS string, but that string only ever holds fixed flags and no input values, so I left it alone.


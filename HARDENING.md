<!-- markdownlint-disable -->

# Hardening Report: duriantaco--skylos/v5.12.2

> This file was generated automatically by the hardening agent.

**Policy SHA:** `d636be7e43ef829af6e853da6b3c7566db9f72fe`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **duriantaco--skylos/v5.12.2** was hardened automatically. 3 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### github-env-injection (severity: high)

Step 'Run Skylos Scan' (id: scan) writes `echo "diff_base=$BASE" >> "$GITHUB_OUTPUT"`. BASE is built from the inherited GITHUB_BASE_REF env var (github.base_ref, the PR target branch). The value is checked against an anchored allowlist regex (^[A-Za-z0-9._/-]+$) first, so in practice it cannot contain a newline. But the required `printf '%s' ... | tr -d '\n\r'` step is not run right before the write. Fix: safe=$(printf '%s' "$BASE" | tr -d '\n\r'); echo "diff_base=$safe" >> "$GITHUB_OUTPUT".

Locations:

- `action.yml:263`

### github-env-injection (severity: high)

Step 'Run Skylos Image Scan' (id: image_scan) writes `echo "report=$REPORT" >> "$GITHUB_OUTPUT"`. REPORT is derived from the inherited RUNNER_TEMP env var: it is the directory python's mkdtemp creates under $RUNNER_TEMP. The calling environment controls that variable, and the path is written without the required `printf '%s' ... | tr -d '\n\r'` step. Low practical risk, because the directory must already exist, but the check requires the step. Fix: safe=$(printf '%s' "$REPORT" | tr -d '\n\r') before the write.

Locations:

- `action.yml:157`

### script-injection (severity: high)

Rule (b) in step 'Upload to Skylos Dashboard': the input verify-model is added to a plain string (`FLAGS="$FLAGS --verify-model $SKYLOS_VERIFY_MODEL_INPUT"`), and that string is then expanded unquoted (`  $FLAGS \`) in the python -m skylos.cli command. The input is checked against ^[A-Za-z0-9._:/-]{1,100}$ first, which limits the damage. Still, this is an unquoted expansion of workflow-controlled data that is not an array assignment with a shellcheck directive. Fix: build FLAGS as a bash array (FLAGS=(); FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")) and expand it as "${FLAGS[@]}".

Locations:

- `action.yml:360`
- `action.yml:366`

## Iteration Notes

### Iteration 1

**Fixes applied:** github-env-injection, script-injection

**Notes:**

I fixed all three findings in action.yml. Nothing was run or tested after the edits.

- **github-env-injection, 'Run Skylos Image Scan' step:** newlines are now stripped from the report path (`printf '%s' | tr -d '\n\r'`) right before it is written to $GITHUB_OUTPUT. Later commands in the step still use the original $REPORT path.
- **github-env-injection, 'Run Skylos Scan' step:** newlines are now stripped from BASE in the same way right before `diff_base` is written to $GITHUB_OUTPUT.
- **script-injection, 'Upload to Skylos Dashboard' step:** FLAGS is now a bash array. The verify-model value is added as `--verify-model "$SKYLOS_VERIFY_MODEL_INPUT"` and the array is expanded as `"${FLAGS[@]}"`, so the value stays a single quoted argument. The existing regex check on verify-model is unchanged.
- **Extra change, not flagged:** the 'Run Skylos Scan' step built FLAGS the same way, as a string expanded unquoted. It only ever held fixed flags, so it wasn't a vulnerability, but I converted it to the same array form so a later scan doesn't flag it. The command still gets the same arguments.


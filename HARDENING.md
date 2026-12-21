<!-- markdownlint-disable -->

# Hardening Report: duriantaco--skylos/v5.12.1

> This file was generated automatically by the hardening agent.

**Policy SHA:** `374911c4be584df24e6da57af2d990570ef0f859`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **duriantaco--skylos/v5.12.1** was hardened automatically. 1 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### script-injection (severity: high)

Rule (b): in the 'Upload to Skylos Dashboard' step, the value of inputs.verify-model (env SKYLOS_VERIFY_MODEL_INPUT) is added to the string FLAGS (`FLAGS="$FLAGS --verify-model $SKYLOS_VERIFY_MODEL_INPUT"`). FLAGS is then expanded without quotes on the command line: `$FLAGS \` in `python -I -m skylos.cli "$SKYLOS_PATH" --confidence "$SKYLOS_CONFIDENCE" $FLAGS --upload`. A regex allowlist (^[A-Za-z0-9._:/-]{1,100}$) limits the risk, but workflow-controlled data still reaches an unquoted shell expansion. Build FLAGS as a bash array (FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")) and expand it as "${FLAGS[@]}".

Locations:

- `action.yml:352`

## Iteration Notes

### Iteration 1

**Fixes applied:** script-injection

**Notes:**

Changed the 'Upload to Skylos Dashboard' step in action.yml so FLAGS is a bash array instead of a string. Each flag is now added with FLAGS+=(...), the model goes in as FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT"), and the command expands "${FLAGS[@]}". The verify-model input therefore reaches the command as one quoted argument and is never word-split. Upstream's regex allowlist is still in place. The scan step's FLAGS is still a plain string: it only ever holds fixed flags and no workflow input, so I left it as upstream wrote it. I did not run the action to test the change.


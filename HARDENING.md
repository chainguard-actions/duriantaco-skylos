<!-- markdownlint-disable -->

# Hardening Report: duriantaco--skylos/v5.15.0

> This file was generated automatically by the hardening agent.

**Policy SHA:** `374911c4be584df24e6da57af2d990570ef0f859`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **duriantaco--skylos/v5.15.0** was hardened automatically. 1 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### script-injection (severity: high)

Rule (b): in the 'Upload to Skylos Dashboard' step, the workflow-controlled input verify-model (env SKYLOS_VERIFY_MODEL_INPUT) is added to a plain string with `FLAGS="$FLAGS --verify-model $SKYLOS_VERIFY_MODEL_INPUT"`. That string is then expanded unquoted in `python -I -m skylos.cli "$SKYLOS_PATH" --confidence "$SKYLOS_CONFIDENCE" $FLAGS --upload`. This is a plain string expanded unquoted, not an array assignment with a shellcheck directive. The value is first checked against ^[A-Za-z0-9._:/-]{1,100}$, which lowers the real risk, but workflow-controlled data still reaches an unquoted expansion. Fix: build FLAGS as a bash array (FLAGS=(); FLAGS+=(--danger); FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")) and expand it as "${FLAGS[@]}".

Locations:

- `action.yml:333`

## Iteration Notes

### Iteration 1

**Fixes applied:** script-injection

**Notes:**

In action.yml, the 'Upload to Skylos Dashboard' step now builds FLAGS as a bash array instead of a string. The verify-model input is added as two separate words, --verify-model and "$SKYLOS_VERIFY_MODEL_INPUT", and the command expands "${FLAGS[@]}" with quotes. The existing regex check on verify-model is still there. I made the same array change in the scan step, which was not flagged because its FLAGS only ever held fixed flags. Both steps run under shell: bash, and every argument the command receives is the same as before.


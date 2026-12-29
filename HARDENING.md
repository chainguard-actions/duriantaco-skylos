<!-- markdownlint-disable -->

# Hardening Report: duriantaco--skylos/v5.14.0

> This file was generated automatically by the hardening agent.

**Policy SHA:** `374911c4be584df24e6da57af2d990570ef0f859`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **duriantaco--skylos/v5.14.0** was hardened automatically. 1 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### script-injection (severity: high)

Rule (b), unquoted expansion of workflow-controlled data. In the 'Upload to Skylos Dashboard' step, the value of `inputs.verify-model` (SKYLOS_VERIFY_MODEL_INPUT) is added to the plain string FLAGS (`FLAGS="$FLAGS --verify-model $SKYLOS_VERIFY_MODEL_INPUT"`). FLAGS is then expanded unquoted as `$FLAGS \` in the `python -I -m skylos.cli ... --upload` command. An allowlist regex (^[A-Za-z0-9._:/-]{1,100}$) checks the value first, so exploiting this today is very unlikely. Still, the unquoted expansion carries input-derived data and the shellcheck-directive array exemption does not cover it. Fix: build FLAGS as a bash array (FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")) and expand it as "${FLAGS[@]}".

Locations:

- `action.yml:349`

## Iteration Notes

### Iteration 1

**Fixes applied:** script-injection

**Notes:**

In the 'Upload to Skylos Dashboard' step, FLAGS is now a bash array instead of a plain string. The verify-model value is added as its own separate argument with FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT"), and the command now uses "${FLAGS[@]}" instead of the unquoted $FLAGS. The allowlist check on verify-model is unchanged. The scan step built FLAGS the same way, though only from fixed flag names, so I changed it to an array too to keep the two steps consistent. Both steps pass the same arguments as before. I haven't run the action to confirm this.


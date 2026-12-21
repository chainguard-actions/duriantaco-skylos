<!-- markdownlint-disable -->

# Hardening Report: duriantaco--skylos/v5.13.0

> This file was generated automatically by the hardening agent.

**Policy SHA:** `374911c4be584df24e6da57af2d990570ef0f859`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **duriantaco--skylos/v5.13.0** was hardened automatically. 3 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### github-env-injection (severity: high)

Carried forward from this version's previous harden, which fixed it; fix it again unless the code no longer has the problem. Step 'Run Skylos Scan' (id: scan) in the composite action writes `echo "diff_base=$BASE" >> "$GITHUB_OUTPUT"`. BASE is built from the inherited env var GITHUB_BASE_REF (BASE="origin/$GITHUB_BASE_REF"), and the value is never passed through the required `printf '%s' ... | tr -d '\n\r'` step before the write. The regex check `^[A-Za-z0-9._/-]+$` limits which characters are allowed, but this check requires the explicit sanitization pipeline right before every write of a workflow-derived value to a special file. Fix: `safe=$(printf '%s' "$BASE" | tr -d '\n\r'); echo "diff_base=$safe" >> "$GITHUB_OUTPUT"`.

Locations:

- `action.yml:263`

### script-injection (severity: high)

Carried forward from this version's previous harden, which fixed it; fix it again unless the code no longer has the problem. Rule (b): in step 'Upload to Skylos Dashboard', the workflow-controlled input inputs.verify-model (env SKYLOS_VERIFY_MODEL_INPUT) is appended to a string variable (`FLAGS="$FLAGS --verify-model $SKYLOS_VERIFY_MODEL_INPUT"`). FLAGS is then expanded unquoted on the command line (`$FLAGS \` in `python -I -m skylos.cli "$SKYLOS_PATH" --confidence "$SKYLOS_CONFIDENCE" $FLAGS --upload`). The value is checked against `^[A-Za-z0-9._:/-]{1,100}$` first, but it is still an unquoted expansion of workflow-controlled data, and it is not an exempt array assignment. Fix: build the flags in a bash array (FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")) and expand it as "${FLAGS[@]}".

Locations:

- `action.yml:360`
- `action.yml:366`

### prior-fix (severity: high)

Carried forward from this version's previous harden, which fixed it; fix it again unless the code no longer has the problem. The previous harden changed action.yml without recording a finding for it, and this analysis reported nothing there. Re-apply its security changes unless the code no longer needs them. The previous patch:
```diff
diff --git a/action.yml b/action.yml
index a2596bf..29dad98 100644
--- a/action.yml
+++ b/action.yml
@@ -260,7 +260,8 @@ runs:
           if MERGE_BASE="$(git merge-base "$BASE" HEAD 2>/dev/null)"; then
             export SKYLOS_POLICY_BASE="$MERGE_BASE"
             DIFF_ARGS=(--diff-base "$BASE" --diff "$BASE")
-            echo "diff_base=$BASE" >> "$GITHUB_OUTPUT"
+            safe_base=$(printf '%s' "$BASE" | tr -d '\n\r')
+            echo "diff_base=$safe_base" >> "$GITHUB_OUTPUT"
           else
             echo "::notice::Skylos scanned the whole repository: no common history with $BASE. Set fetch-depth: 0 on actions/checkout to check only this pull request's changes."
           fi
@@ -332,38 +333,38 @@ runs:
           echo "::notice::Skylos Cloud upload skipped: no token input and no GitHub OIDC. To upload, add permissions: id-token: write (with the Skylos GitHub App installed) or the token input."
           exit 0
         fi
-        FLAGS=""
+        FLAGS=()
         if echo "$SKYLOS_ANALYSIS" | grep -q "security"; then
-          FLAGS="$FLAGS --danger"
+          FLAGS+=(--danger)
         fi
         if echo "$SKYLOS_ANALYSIS" | grep -q "quality"; then
-          FLAGS="$FLAGS --quality"
+          FLAGS+=(--quality)
         fi
         if echo "$SKYLOS_ANALYSIS" | grep -q "ai-defects"; then
-          FLAGS="$FLAGS --ai-defects"
+          FLAGS+=(--ai-defects)
         fi
         if echo "$SKYLOS_ANALYSIS" | grep -q "secrets"; then
-          FLAGS="$FLAGS --secrets"
+          FLAGS+=(--secrets)
         fi
         if [[ "$SKYLOS_ANALYSIS" =~ (^|[[:space:]])(dependency|dependencies|sca)($|[[:space:]]) ]]; then
-          FLAGS="$FLAGS --sca"
+          FLAGS+=(--sca)
         fi
 
         # Plan 7.3: AI evidence levels ride along with the upload (display only).
         if [ "$SKYLOS_VERIFY_SECURITY" = "true" ]; then
-          FLAGS="$FLAGS --verify-security"
+          FLAGS+=(--verify-security)
           if [ -n "$SKYLOS_VERIFY_MODEL_INPUT" ]; then
             if [[ ! "$SKYLOS_VERIFY_MODEL_INPUT" =~ ^[A-Za-z0-9._:/-]{1,100}$ ]]; then
               echo "::error::verify-model may only contain letters, digits and . _ : / -"
               exit 2
             fi
-            FLAGS="$FLAGS --verify-model $SKYLOS_VERIFY_MODEL_INPUT"
+            FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")
           fi
         fi
 
         python -I -m skylos.cli "$SKYLOS_PATH" \
           --confidence "$SKYLOS_CONFIDENCE" \
-          $FLAGS \
+          "${FLAGS[@]}" \
           --upload || echo "Upload failed (non-fatal)"
 
     - name: Post GitHub Annotations

```

Locations:

- `action.yml`

## Iteration Notes

### Iteration 1

**Fixes applied:** github-env-injection, script-injection, prior-fix

**Notes:**

I re-applied the previous harden's fixes to action.yml. I haven't run the action to test them.

1. 'Run Skylos Scan' step: BASE now goes through `printf '%s' "$BASE" | tr -d '\n\r'` before it is written to diff_base in $GITHUB_OUTPUT.
2. 'Upload to Skylos Dashboard' step: the flags are now built in a bash array. verify-model is added as its own quoted argument, and the array is expanded as "${FLAGS[@]}".

The scan step also builds a FLAGS string and expands it unquoted. I left that as upstream wrote it, because it only ever holds fixed flags (--danger, --quality and so on), never input text. No finding covered it.


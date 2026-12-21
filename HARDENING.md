<!-- markdownlint-disable -->

# Hardening Report: duriantaco--skylos/v5.12.2

> This file was generated automatically by the hardening agent.

**Policy SHA:** `374911c4be584df24e6da57af2d990570ef0f859`

**Test Policy SHA:** `843adf9e4b8f85d0c08b27b9d0b09dd094b54702`

**Harden Agent Version:** `2`

Action **duriantaco--skylos/v5.12.2** was hardened automatically. 4 finding(s) were identified and resolved across 1 iteration(s).

## Findings Fixed

### github-env-injection (severity: high)

Carried forward from this version's previous harden, which fixed it; fix it again unless the code no longer has the problem. Step 'Run Skylos Scan' (id: scan) writes `echo "diff_base=$BASE" >> "$GITHUB_OUTPUT"`. BASE is built from the inherited GITHUB_BASE_REF env var (github.base_ref, the PR target branch). The value is checked against an anchored allowlist regex (^[A-Za-z0-9._/-]+$) first, so in practice it cannot contain a newline. But the required `printf '%s' ... | tr -d '\n\r'` step is not run right before the write. Fix: safe=$(printf '%s' "$BASE" | tr -d '\n\r'); echo "diff_base=$safe" >> "$GITHUB_OUTPUT".

Locations:

- `action.yml:263`

### github-env-injection (severity: high)

Carried forward from this version's previous harden, which fixed it; fix it again unless the code no longer has the problem. Step 'Run Skylos Image Scan' (id: image_scan) writes `echo "report=$REPORT" >> "$GITHUB_OUTPUT"`. REPORT is derived from the inherited RUNNER_TEMP env var: it is the directory python's mkdtemp creates under $RUNNER_TEMP. The calling environment controls that variable, and the path is written without the required `printf '%s' ... | tr -d '\n\r'` step. Low practical risk, because the directory must already exist, but the check requires the step. Fix: safe=$(printf '%s' "$REPORT" | tr -d '\n\r') before the write.

Locations:

- `action.yml:157`

### script-injection (severity: high)

Carried forward from this version's previous harden, which fixed it; fix it again unless the code no longer has the problem. Rule (b) in step 'Upload to Skylos Dashboard': the input verify-model is added to a plain string (`FLAGS="$FLAGS --verify-model $SKYLOS_VERIFY_MODEL_INPUT"`), and that string is then expanded unquoted (`  $FLAGS \`) in the python -m skylos.cli command. The input is checked against ^[A-Za-z0-9._:/-]{1,100}$ first, which limits the damage. Still, this is an unquoted expansion of workflow-controlled data that is not an array assignment with a shellcheck directive. Fix: build FLAGS as a bash array (FLAGS=(); FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")) and expand it as "${FLAGS[@]}".

Locations:

- `action.yml:360`
- `action.yml:366`

### prior-fix (severity: high)

Carried forward from this version's previous harden, which fixed it; fix it again unless the code no longer has the problem. The previous harden changed action.yml without recording a finding for it, and this analysis reported nothing there. Re-apply its security changes unless the code no longer needs them. The previous patch:
```diff
diff --git a/action.yml b/action.yml
index a2596bf..3606878 100644
--- a/action.yml
+++ b/action.yml
@@ -154,7 +154,8 @@ runs:
           exit 2
         fi
         REPORT="$REPORT_DIR/report.json"
-        echo "report=$REPORT" >> "$GITHUB_OUTPUT"
+        safe_report=$(printf '%s' "$REPORT" | tr -d '\n\r')
+        echo "report=$safe_report" >> "$GITHUB_OUTPUT"
 
         if [[ "$SKYLOS_MODE" != "scan" && "$SKYLOS_MODE" != "gate" ]]; then
           echo "passed=false" >> "$GITHUB_OUTPUT"
@@ -260,35 +261,36 @@ runs:
           if MERGE_BASE="$(git merge-base "$BASE" HEAD 2>/dev/null)"; then
             export SKYLOS_POLICY_BASE="$MERGE_BASE"
             DIFF_ARGS=(--diff-base "$BASE" --diff "$BASE")
-            echo "diff_base=$BASE" >> "$GITHUB_OUTPUT"
+            safe_base=$(printf '%s' "$BASE" | tr -d '\n\r')
+            echo "diff_base=$safe_base" >> "$GITHUB_OUTPUT"
           else
             echo "::notice::Skylos scanned the whole repository: no common history with $BASE. Set fetch-depth: 0 on actions/checkout to check only this pull request's changes."
           fi
         fi
 
         # Build flags from analysis types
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
 
         # Run scan
         set +e
         python -I -m skylos.cli "$SKYLOS_PATH" \
           --confidence "$SKYLOS_CONFIDENCE" \
-          $FLAGS \
+          "${FLAGS[@]}" \
           "${SARIF_ARGS[@]}" \
           "${DIFF_ARGS[@]}" \
           --json > "$REPORT"
@@ -332,38 +334,38 @@ runs:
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
           --upload || echo "Upload failed (n
... (truncated)
```

Locations:

- `action.yml`

## Iteration Notes

### Iteration 1

**Fixes applied:** github-env-injection, script-injection, prior-fix

**Notes:**

I fixed all four findings in action.yml, re-applying what the previous harden had done. I only edited the file and ran nothing, so none of this is tested yet.

- **Output writes (github-env-injection):** in the image scan step, `report` is now cleaned with `printf '%s' | tr -d '\n\r'` right before it is written to GITHUB_OUTPUT. The same is done for `diff_base` in the source scan step.
- **Unquoted flags (script-injection and prior-fix):** in both the scan step and the dashboard upload step, the flag list is now a bash array expanded as `"${FLAGS[@]}"` instead of an unquoted string. The verify-model value is added as `FLAGS+=(--verify-model "$SKYLOS_VERIFY_MODEL_INPUT")`.

The tool receives the same flags in the same order as before. The value checks upstream already had are unchanged.

The request's copy of the previous patch was cut off, and the file it pointed to (`prior/action.yml.patch`) doesn't exist. I re-applied every change in the visible part. The visible changes match all three findings, but I can't confirm there was nothing else in the missing part.


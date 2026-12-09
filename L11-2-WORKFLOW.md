# L11-2 resubmission workflow

This guide is AI-assisted project documentation. It does not establish independent authorship of tests or supply review decisions or personal timings.

The previous attempt is `/Users/dmytrobasiuk/Projects/paypilot-l11-eval`, remote `https://github.com/dimaQA31/L11.git`. Only its mutant catalog, review criteria, and weak generation prompt are reused. Its generated tests, rewrites, review judgments, timings, costs, and results are not evidence for this attempt.

## 1. Baseline already completed by you

You confirmed that you independently wrote this attempt's manual baseline and recorded its actual times.

- Commit: `c9babbf48abc33c103354146bae65f1aaa1cce82`.
- Recorded session: 9 December 2026, 15:47–16:15, Europe/Vienna; 28 minutes.
- Commit time: 9 December 2026, 16:22:32 +01:00, after the session finished.
- Seven test functions expand to eleven pytest cases.
- Codex assisted with the baseline description and test inventory in the report. That report assistance is separate from your confirmation of independent test authorship.

Leave `tests/manual/` unchanged. Do not amend the baseline commit or backdate anything. Historical practice examples remain AI-assisted practice.

## 2. Mutants — handled by Codex

`mutants.toml` contains the same twelve mutations as the earlier project: three each in `значення тіру`, `межа EUR 1 000`, `арифметика`, and `форма результату`.

Codex checks unique IDs, exact class names and counts, one occurrence of each `find`, a nonempty change, and valid Python syntax after each replacement. Applicability is checked without running mutants:

```bash
cd /Users/dmytrobasiuk/Projects/L11-2
.venv/bin/python tools/run_mutants.py --check
git log -1 --format='%H %cI %s' -- mutants.toml
```

The catalog is committed after the baseline and before prompts, generation, or mutation runs. Freeze it after this checkpoint; do not tune mutants to the generated tests.

## 3. Criteria and prompt — handled by Codex

`prompts/review-criteria.md` contains the six criteria from the kit. `prompts/generation-prompt.md` preserves the old weak prompt verbatim. Both are committed before generation.

Codex also commits the generation permissions before generation. The guide, report, manual tests, rewrites, catalog, criteria, and tariff table are hidden from the generator. `Edit` deny rules also protect files from the Write tool.

```bash
git log --reverse --format='%h %cI %s' -- tests/manual mutants.toml prompts
git status --short -- tests/manual mutants.toml prompts .claude/settings.json
```

At this checkpoint, all four paths in the status command must be clean. The baseline, catalog, and prompt commits must be distinct and appear in that order. Existing kit `.gitkeep` files do not count as generated tests.

## 4. Fresh Sonnet generation — handled by Codex

Authentication is the only setup step that may require you. You authorized using `ANTHROPIC_API_KEY` from `paypilot-stand-shared-db/.env`. Codex passes that single value to the child process without copying it into this repository or displaying it. Never paste an API key in chat or commit it.

The existing local executable is:

```text
/private/tmp/paypilot-l11-claude-code/node_modules/@anthropic-ai/claude-code-darwin-arm64/claude
```

This temporary installation may disappear after cleanup. If it does, Codex must locate or install the CLI again before generation.

Codex first verifies the committed prerequisites and that no generated Python files exist. The effective invocation is below; authentication is supplied through the subprocess environment. Do not rerun it over existing outputs.

```bash
/private/tmp/paypilot-l11-claude-code/node_modules/@anthropic-ai/claude-code-darwin-arm64/claude \
  -p "$(cat prompts/generation-prompt.md)" \
  --model sonnet \
  --restricted --settings .claude/settings.json \
  --tools "Read,Write,Glob,Grep" \
  --allowedTools "Read,Write,Glob,Grep" \
  --strict-mcp-config --mcp-config '{"mcpServers":{}}' \
  --no-session-persistence \
  --output-format json > reports/generation.json 2> reports/generation.stderr.log
```

The host reads the prompt file and passes its text; Sonnet does not need permission to read `prompts/`. `--tools` limits the built-in tools; `--restricted` confines file access and avoids loading unrelated project/user instructions. The explicit settings retain the kit's file restrictions. No Bash or secondary agents are available to the generator.

Codex records the real start/end timestamps, CLI version, exact model from the JSON, prerequisite SHAs, exit status, and hashes of the prompt and protected files. Failed attempts must be preserved and their costs included if a retry is necessary. A failed attempt is not silently replaced by a successful one.

After generation, Codex commits the raw generated tests and logs before any deletions or rewrites, then runs the tests and records factual outcomes:

```bash
.venv/bin/python tools/generation_summary.py reports/generation.json
.venv/bin/python -m pytest tests/generated -q
.venv/bin/python -m pytest tests/manual --cov=app.engines.fx --cov-report=term-missing
.venv/bin/python -m pytest tests/generated --cov=app.engines.fx --cov-report=term-missing
```

The count for your review journal comes from the original generated functions, including any subsequently deleted red tests. Codex may create blank journal slots with IDs, file paths, and function names. Verdicts, reasons, actions, and minutes remain blank for you.

## 5. Your manual review — required personal work

Open these files in your editor:

- `prompts/review-criteria.md` — the criteria already frozen before generation.
- `tests/generated/test_fx_generated.py` — the raw generated tests.
- `tests/manual/test_fx_manual.py` — comparison for novelty; do not edit it.
- `app/engines/policy.py` — the requirements used to check numerical expectations.
- `reports/review-log.md` — your journal, with one entry per generated function.

For **each function**, including accepted tests and tests that fail on the original module:

1. Start a timer before reading and judging that function. Record the actual start timestamp with timezone. Pause for breaks; record active time rather than time spent away.
2. Read its name, input, main assertion, and any comments. Apply all relevant frozen criteria yourself. For novelty, compare with the baseline and previously accepted generated tests.
3. Decide `accepted` or `rejected`. State the criterion and explain in your own words what this test proves or fails to prove. Codex must not prefill or make this decision for you.
4. Stop the review timer. Record the actual end and active duration; decimal minutes are allowed. A parameterized function gets one entry and its full review time.
5. If you choose a rewrite, time that separately and write it yourself under `tests/rewritten/test_fx_rewritten.py`. Assign `R-01`, `R-02`, etc. Link the original G-ID to the R-ID. You may ask Codex to explain commands or errors, but not to supply the replacement test.
6. Record the real action taken and review/rewrite minutes. Keep the original verdict `rejected` when its replacement is useful.

Blank record format; angle brackets are instructions, not data to submit:

```text
id: G-<number>
test: <file>::<function>
verdict: <accepted or rejected — your decision>
criterion: <criterion name or —>
reason: <your explanation>
action: <accepted unchanged / rejected / personally rewritten as R-...>
review_started_at: <actual ISO timestamp with timezone>
review_finished_at: <actual ISO timestamp with timezone>
review_minutes: <actual active minutes>
rewrite_started_at: <actual timestamp, if rewritten>
rewrite_finished_at: <actual timestamp, if rewritten>
rewrite_minutes: <actual active minutes, if rewritten>
minutes: <review minutes> + <rewrite minutes, only if rewritten>
```

Do not copy the previous project's journal, estimate past timings, or copy a sample verdict. If you forgot to time a review, mark the missing measurement honestly and record a separately timed re-review as such.

Keep generated files unchanged. A test that is red on the original module must be marked rejected by you and removed in a **separate commit**, preserving the original in Git and its journal record. Codex can perform that removal after your recorded decision. Green rejected tests remain part of the kit's raw generated set; do not silently filter them or describe its score as an accepted-only score.

When done, tell Codex: “My review log and personal rewrites are ready for a completeness check.” Codex checks record coverage, required fields, timestamp consistency, sums, and G-to-R links without replacing your judgments.

## 6. Review checkpoint — checked and committed by Codex

Before proceeding, every originally generated function must have your record. Accepted + rejected must equal the original generated function count; rewritten must be a subset of rejected. Each rewrite must exist and have your measured rewrite time.

Codex runs the following when rewrites exist, then commits the personal review log, rewrites, and any separately documented red-test deletions:

```bash
.venv/bin/python -m pytest tests/rewritten -q
.venv/bin/python -m pytest tests/manual tests/generated -q
```

The report's log is copied from your own records. Codex may sum the minutes and format those records, but must not invent or alter their meaning.

## 7. Mutation runs — handled by Codex after your review

```bash
.venv/bin/python tools/run_mutants.py --set manual
.venv/bin/python tools/run_mutants.py --set generated
.venv/bin/python tools/run_mutants.py --set all
```

All three runs use the same frozen catalog. For each JSON report, verify `mutants_git.uncommitted` is `false`, the catalog SHA matches the frozen commit, and `started_at` is later than that commit. Commit the JSON evidence.

In this unchanged kit, `--set all` means **manual + generated**. It does not include `tests/rewritten/`. Personal rewrites are validated separately; do not claim the kit's combined score includes them. Any additional measurement involving rewrites must be explicitly named and kept separate from these three standard sets.

No tuning of manual/generated tests or mutants after seeing mutation scores. Survivors are results to report.

## 8. Report — factual parts handled by Codex

Codex fills sections 2–7 from committed artifacts, actual generation output, your review records, coverage logs, and mutation JSON. It can draft the evidence-based interpretation and generic template. You check that the final adoption decision and AI declaration accurately represent your work.

Calculations:

- Mutation score = killed / 12 × 100%; each class = killed / 3.
- Rejected share = rejected original generated functions / all original generated functions × 100%.
- Generated-set human minutes = your review minutes + your rewrite minutes. Baseline writing time is 28 minutes as recorded by you.
- Generation minutes = actual `duration_ms` / 60,000; sum all attempts when reporting total generation effort.
- Generation USD = sum of actual `total_cost_usd` across attempts; retain unrounded values until final formatting.
- Accepted + rejected = original generated function count; rewrite count ≤ rejected count.

Do not use the previous project's scores, model version, costs, or times as this attempt's measurements. Missing measurements stay visibly missing. Coverage percentages use the same Python environment for both sets.

The AI declaration must distinguish your independent baseline, AI-assisted report descriptions/catalog/prompt/setup, fresh Sonnet generation, your personal timed review and rewrites, and Codex's checks/calculations/report formatting.

## 9. Fresh-clone verification — handled by Codex

After the candidate submission is committed, Codex clones its committed contents into a new temporary directory and creates a new environment there. This checks committed files rather than the working tree:

```bash
fresh_dir="$(mktemp -d /private/tmp/l11-2-fresh.XXXXXX)"
git clone --no-hardlinks . "$fresh_dir/repo"
python3 -m venv "$fresh_dir/venv"
"$fresh_dir/venv/bin/python" -m pip install -r "$fresh_dir/repo/requirements.txt"
```

From that clone, run manual tests, generated tests, rewrites if any, and `tools/run_mutants.py --set all`. Record the exact tested commit, actual commands, exit codes, and logs in `reports/`. A local clone verifies committed contents; it does not prove that the remote repository contains the submission. A remote-clone check follows publication if requested.

Codex commits the verification evidence and final report. Documentation added after the tested candidate is identified as documentation-only; do not label an untested later SHA as the tested commit. Push the completed submission when publication is authorized.

## Current handoff

Preparation and fresh generation are complete. Required commits are baseline `c9babbf` → catalog `4f32838` → criteria/prompt `2e3baed` → raw Sonnet generation `45ad35a`.

- Sonnet produced 20 functions, expanding to 29 cases; all 29 pass on the original module.
- Manual coverage is 22/33 lines (66.67%); generated coverage is 33/33 (100%) on Python 3.14.5.
- Actual model: `claude-sonnet-5-5`; CLI: 2.1.336. Generation JSON reports 32,388 ms and $0.0742563 for one attempt.
- `reports/review-log.md` contains twenty blank records, G-01–G-20. These are inventory entries, not completed reviews.
- No mutation runs, personal reviews, or rewrites have been performed for this attempt.

**Your next action:** follow step 5. Open `reports/review-log.md` and the generated file, start your timer for G-01, and fill its decision, reason, action, and actual timestamps/minutes yourself. Continue through G-20 and personally write/time any rewrites you choose. Do not edit the generated file or manual baseline.

Then tell Codex: “My review log and personal rewrites are ready for a completeness check.” Codex will continue with checks, commits, mutation runs, report calculations, and the fresh-clone check.

CLI details were checked against the official [CLI reference](https://code.claude.com/docs/en/cli-reference) and [permission rules](https://code.claude.com/docs/en/permissions).

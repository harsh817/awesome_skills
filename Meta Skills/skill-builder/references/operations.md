# Operation and verification details

| Operation | Use when | Preserve | Check |
|---|---|---|---|
| Create | Notes or traces encode a repeatable job | Decision rules, required inputs, examples that teach judgment | A creator with only the intended inputs can finish and identify what remains unverified. |
| Merge | Two skills compete for the same requests and largely share a procedure and output | Distinct branches, output compatibility, existing callers | Exercise one case from each original skill and one neighboring task. Propose migration before retiring files or changing external callers. |
| Improve | A real draft, trace, or handoff shows a failure | Working behavior, intent, packet fields, and invocation settings | Reproduce the failure on the same input and check one previously working case. |

## Extract from a trace

Separate the successful decision from incidental details such as filenames, tool choices, or one user's preferences. Keep a specific example where it disambiguates a rule. When a trace contains errors or undocumented outcomes, label them instead of treating them as best practices.

Example: Notes say to record a test line and check playback. Keep the observable rule: play back one test line and fix unclear speech or unreadable proof before filming the rest. Do not require a specific microphone or camera unless the deliverable depends on it.

## Package usable source materials

Before drafting, inventory each reusable template, prompt, worksheet, checklist, and worked example in the supplied material. Record the source, package path or section, selection condition, and the output or decision it supports. Give each item a disposition such as included, adapted, missing from the supplied material, or out of scope with a reason. List individual items even when they share one file.

| Resource | What the agent needs in the package |
|---|---|
| Template | Fillable text, placeholder meanings, required order, and constraints. A description can help the agent select the template. |
| Prompt or worksheet | The required inputs, runnable prompt or questions, decision-relevant order, and expected response. |
| Checklist | Observable checks and what to do when a check fails. |
| Worked example | Enough of the supplied input, decision, and result to show why the choice works or fails. Identify reported results and distinguish real source cases from synthetic test fixtures. |

Place supporting materials in linked references or examples as appropriate. In SKILL.md, name when to choose the resource, where to open it, and how to apply it. Record missing assets without inventing source material. Label project adaptations and honor naming and lesson-label preferences in working guidance.

## Verify resource use

Run fresh, isolated cases with the packaged skill and realistic briefs. Keep the expected resource and its distinctive requirements with the evaluator. Check which resource and section the agent used and whether those requirements appear in the deliverable. Include a case where another resource should win, where alternatives exist, and a case with a missing required input or asset. Check that the affected result stays provisional when the missing material is consequential.

For chained skills, give the downstream skill the actual output and confirm it can continue using the inherited decision and evidence. Report resource coverage, output quality, and packet or handoff validation separately. Mark fresh behavior unverified when the runtime cannot exercise it.

## Clarification at any stage

Put this rule in the generated SKILL.md and adapt its examples to the task.

> Use the context and evidence already available. If missing, ambiguous, or conflicting information could materially degrade the output, ask a focused question as soon as you find it, at any stage. Keep the affected decision or deliverable provisional until the answer resolves it. Continue independent work where useful. Use a stated default only when it is low-impact and reversible.

Check a late-discovered gap as well as initial intake. For example, if two credible records disagree about the decisive number during review, ask which record is authoritative before finalizing the claim. When the brief already answers the question, proceed using that answer.

## Scaffold a handoff package

| Path | What to create |
|---|---|
| `SKILL.md` | YAML name and trigger (Level 1), action checklist (Level 2), and a Termination contract with the exact command, success criterion, and failure action. Link supporting files at the point of use. |
| `references/` | Level 3 worksheets and quality checks where they apply, plus the versioned handoff schema. Use the suite's shared registry when it owns the schema. |
| `examples/` | One complete valid output and a negative fixture that changes one required invariant. Add another negative fixture when it tests a distinct consequential rule. Document the command, expected exit result, and expected error for each. |
| `assets/handoff.json` | Blank template aligned with the schema. Give intended placeholders a draft status when the contract supports one. |
| `scripts/check_handoff.py` | The verifier called by SKILL.md. Reuse the suite verifier when available. Otherwise adapt the builder's helper for the intended contract and required cross-field checks. |
| `.short-form-suite.json` | For suite-managed packages, generate this from the final files with the suite installer. Verify it in a temporary install. Standalone skills outside a managed suite use their installer's metadata where applicable. |

For a narrow improvement, preserve the package topology and repair the affected contract or fixtures. For an editorial deliverable, use examples and observable acceptance criteria.

## Scaffold a verifier

For JSON packets outside an existing suite, adapt [the helper](../scripts/verify_output.py) as the target package verifier. Example using the helper from the builder directory:

    python scripts/verify_output.py path/to/handoff.json --require id=string --require ready=boolean

Exit codes: 0 passed declared checks, 1 artifact missing or invalid, 2 invalid invocation. The template checks top-level field presence and JSON types, not truth, permissions, nested schema, or editorial quality. Use a manual example or a separate domain check for those. Run both fixtures through the same command. The failing fixture must reach the intended contract check and return its expected diagnostic. An invalid invocation or missing file does not exercise that check.

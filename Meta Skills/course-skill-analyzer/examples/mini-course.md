# Worked course decomposition

This synthetic course teaches two jobs. The first produces a script that earns its payoff. The second audits an existing cut against the script. Raw footage is a production input outside the scope of these lessons.

| ID | Course resource |
|---|---|
| S01 | Script outline lesson with required beats |
| S01a | Narration and pacing lesson with a full walkthrough |
| S02 | Cut review lesson with timestamped notes |
| S02a | Before-and-after cut example |

## A. Recommended skill pipeline map

| Skill | Trigger | Output | Verification |
|---|---|---|---|
| write-script | A creator has a viewer, premise, and supportable payoff | Script package | Check that the packet includes narration, ordered beats, and a payoff field. Read the narration to test whether it earns the payoff. |
| review-cut | A creator has a playable version and an approved script | Cut review | Check ordered timestamp ranges against media duration and require an acceptance check per note. Watch and listen to verify each defect. |

Writing narration and outlining beats use the same script package and completion criterion. Keep them together.

## B. Level 3 reference offloading guide

| ID | Owning skill | Proposed file |
|---|---|---|
| S01 | write-script | references/outline.md |
| S01a | write-script | examples/narration-walkthrough.md |
| S02 | review-cut | references/review-method.md |
| S02a | review-cut | examples/cut-comparison.md |

## C. Execution pipeline and chaining sequence

Development produces a ready script package. Review receives its script path, approved opening, beats, and payoff. Run review once the intended cut is playable. Without playback, keep observations provisional and record the missing input.

## Verify the fixtures

From the analyzer skill directory, run these two commands with the same inventory.

    python scripts/check_handoff.py examples/valid-plan.json --inventory examples/source-inventory.json
    python scripts/check_handoff.py examples/invalid-unmapped-resource.json --inventory examples/source-inventory.json

The complete plan exits 0. The negative fixture removes only the S02a mapping. It exits 1 with the diagnostic `unmapped resource IDs: S02a`.

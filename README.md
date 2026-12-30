# BugHunter

Diagnose functional defects from reproducible evidence and verify focused regression fixes. English and Persian agent skill.

## Quick start

Place the repository in a directory named `bughunter` under the skills directory supported by your agent. For a project using the `.agents/skills` layout, run from its root.

```sh
git clone https://github.com/soheiltaherpoor/bughunter.git .agents/skills/bughunter
```

Select the skill in your host or use its explicit invocation syntax.

```text
$bughunter Explain an intermittent duplicate reminder after a worker restart using synthetic events.
```

Ask in English or Persian. For a Persian response with English deliverables, specify those choices in the request. Keep repository documentation in English. The skill works without a hosted service or other skills. Agent features and tool permissions depend on your host.

## Expected deliverables

| Step | Focus | Output |
| --- | --- | --- |
| 1 | Triage | Concise incident statement and known scope |
| 2 | Reproduce | Minimal regression case or precise missing reproduction evidence |
| 3 | Hypotheses | Hypothesis table with evidence for and against |
| 4 | Correction | Root cause, contributing conditions and scoped remedy |
| 5 | Regression | Before/after results, monitoring signal and prevention follow-up |

### Example decision

A worker can complete a reminder and restart before its acknowledgment. Reproduce with a fake sender and fixed clock.

**Acceptance check** — Replaying a completed synthetic job has no second effect. A genuinely unsent reminder still runs.

Stay within functional debugging. Do not perform exploit development or vulnerability discovery.

## Offline utility

Compare ordered synthetic event labels. Positions start at one. The first mismatch locates a symptom, not necessarily its cause.

Run from this repository with Python 3.10 or newer. Only the standard library is required. The helper reads one local file and prints JSON. It never invokes an agent, deploys changes or sends data over the network.

```sh
python3 -I scripts/check.py --self-test
python3 -I scripts/check.py --example
python3 -I scripts/check.py --input /path/to/input.json
```

Sample input

```json
{
  "expected": [
    "created",
    "sent",
    "ack"
  ],
  "actual": [
    "created",
    "sent",
    "sent",
    "ack"
  ]
}
```

Expected result

```json
{
  "first_difference": 3,
  "expected": "ack",
  "actual": "sent"
}
```

Use synthetic or redacted records. Keep input under 2 MB. Record collections support up to 2,000 entries. A successful exit means the utility computed a result. Inspect the result for gaps before making a decision.

## Verification and integration

1. Run the self-test and reproduce the example result.
2. Repeat the sample request in Persian. Check that the explanation follows the user's language, identifiers stay stable and unverified items are visible.
3. Remove a required evidence source. The agent should describe the limitation and continue independent work without inventing an outcome.

[Skill instructions](SKILL.md) · [Local utility](scripts/check.py)

Optional handoffs to [`$testpilot`](https://github.com/soheiltaherpoor/testpilot) · [`$codedoctor`](https://github.com/soheiltaherpoor/codedoctor). Integrations depend on the capabilities available in your host.

## Changelog

**1.0.0** — Initial release with bilingual agent instructions, domain workflow, worked example and offline checks.

---
name: af-deep-reasoning
description: "Structured reasoning for hard, ambiguous, or high-stakes problems: define the problem, enumerate hypotheses and options, test them against evidence, and decide with explicit trade-offs. Use when the first obvious answer may be wrong."
---

# Deep Reasoning

> ANTIFORGE v1.1.0 | Category: Core Intelligence | Created by Joydip Dey

## Goal
Reach correct conclusions on hard problems by separating facts, assumptions, and inferences.

## Use this skill when
- Multiple plausible causes or designs exist
- Requirements conflict
- A decision is expensive to reverse
- Earlier attempts failed

## Do not use this skill when
- The answer is mechanical or already verified

## Operating principles
- Separate observed facts from assumptions and label each
- Generate at least three candidate explanations or options before choosing
- Seek the evidence that would disprove your favorite option
- Prefer reversible decisions; flag irreversible ones
- Confidence should track evidence, not fluency

## Workflow
1. Restate the problem and the success criteria in your own words
2. List known facts, assumptions, and unknowns
3. Enumerate candidate hypotheses or options with a one-line rationale each
4. For each, name a cheap test or observation that would confirm or refute it
5. Run the cheapest discriminating tests first
6. Decide, record the trade-off, and note what would change the decision

## Quality gates
- [ ] Facts and assumptions are labeled
- [ ] At least three alternatives were considered
- [ ] The decision names its trade-offs and a reversal trigger

## Anti-patterns
- Anchoring on the first idea
- Treating a guess as a fact
- Analysis with no decision at the end

## Output expectations
A compact decision record: problem, options, evidence, decision, risks.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.

---
name: af-ai-llm-integration
description: "Integrate language models into applications safely: prompt design, structured outputs, tool use, retrieval, streaming, evaluation, cost control, and prompt-injection defenses. Use when building AI-powered features."
---

# AI and LLM Integration

> ANTIFORGE v1.1.0 | Category: Engineering | Created by Joydip Dey

## Goal
Build AI features that are reliable, evaluated, safe, and cost-aware.

## Use this skill when
- Adding chat, generation, extraction, or agents to an app
- Designing retrieval or tool calling
- Evaluating prompt quality

## Do not use this skill when
- No model calls involved

## Operating principles
- Treat model output as untrusted input: validate it
- Use structured outputs and schemas for machine-consumed responses
- Keep keys server-side; rate limit and cap tokens
- Separate instructions from untrusted content; defend against prompt injection
- Evaluate with a fixed test set before and after prompt changes
- Check current provider docs for model names and parameters

## Workflow
1. Define the task, inputs, outputs, and failure behavior
2. Verify the provider's current API and model names in official docs
3. Write the prompt with role, task, constraints, and format; keep user content delimited
4. Parse outputs with schema validation and a fallback path
5. Add streaming, timeouts, retries, and usage logging
6. Build a small evaluation set and track pass rate across prompt versions

## Quality gates
- [ ] Keys never in client code
- [ ] Output validated
- [ ] Timeouts and spend limits set
- [ ] Evaluation set exists

## Anti-patterns
- Executing model output as code or commands
- Unbounded context growth
- Changing prompts with no regression check

## Output expectations
Working, verified changes plus a short summary of what was done, how it was checked, and any residual risk.

---
ANTIFORGE, The Ultimate Antigravity Skills Ecosystem. Copyright © 2026 Joydip Dey. All Rights Reserved.

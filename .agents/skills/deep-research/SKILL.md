---
name: deep-research
description: |
  Execute a multi-wave deep research workflow for thorough investigation, evidence gathering, and synthesis.
  Use when: (1) Evaluating technologies or tools, (2) Researching architectural patterns, (3) Pre-decision investigation,
  (4) Competitive analysis, (5) Complex codebase archaeology, (6) Any task where the primary output is knowledge, not code.
---

# Deep Research

Execute a 4-wave deep research workflow with exactly 3 agents per wave. This is for investigation and synthesis tasks where the deliverable is knowledge, recommendations, and documented findings—not implemented code.

## Core Principles

- **Exactly 3 Parallel Sub-Agents Per Wave**: Diverse research angles without coordination overhead
- **Wave Gating**: Complete → Synthesize → Proceed
- **Evidence Over Opinion**: Prioritize primary sources, direct codebase evidence, and reproducible data
- **Contradiction Resolution**: Explicitly surface and resolve conflicting findings between agents

## The 4-Wave Workflow

### Wave 1: BROAD EXPLORATION

**Purpose**: Cast a wide net to map the problem space, identify key sources, and locate relevant evidence.

**Agents (3 parallel)**:
- **Agent 1**: Codebase exploration — map relevant files, patterns, and historical context in the project
- **Agent 2**: External/web research — search official docs, papers, blogs, and community discussions
- **Agent 3**: Documentation/internal source review — read READMEs, ADRs, API specs, past analyses

**Synthesis**: Unified map of what is known, where evidence lives, and what gaps require deeper investigation.

**Output**: `wave_01_exploration.md`

---

### Wave 2: DEEP DIVES

**Purpose**: Drill into the most important angles identified in Wave 1.

**Agents (3 parallel)**:
- **Agent 1**: Deep dive into angle A (e.g., backend/technical fit, performance benchmarks, security posture)
- **Agent 2**: Deep dive into angle B (e.g., frontend/integration implications, ecosystem maturity, cost analysis)
- **Agent 3**: Deep dive into angle C (e.g., operational complexity, team adoption curve, migration path)

Pass `wave_01_exploration.md` to each agent.

**Synthesis**: Detailed findings for each angle with evidence, tradeoffs, and preliminary recommendations.

**Output**: `wave_02_deep_dives.md`

---

### Wave 3: CROSS-VALIDATION & FACT-CHECKING

**Purpose**: Challenge assumptions, verify claims, and resolve contradictions across Wave 2 findings.

**Agents (3 parallel)**:
- **Agent 1**: Fact-checker — verify quantitative claims, version numbers, and compatibility statements against primary sources
- **Agent 2**: Contradiction detector — compare Wave 2 findings, identify conflicts, and propose resolutions
- **Agent 3**: Bias/weakness auditor — assess evidence quality, identify missing perspectives, and spot overstated confidence

Pass `wave_01_exploration.md` and `wave_02_deep_dives.md` to each agent.

**Synthesis**: Validated findings with confidence levels, resolved contradictions, and identified remaining uncertainties.

**Output**: `wave_03_validation.md`

---

### Wave 4: SYNTHESIS & RECOMMENDATIONS

**Purpose**: Distill all research into actionable, decision-ready output.

**Agents (3 parallel)**:
- **Agent 1**: Recommendation synthesizer — formulate clear recommendations with rationale
- **Agent 2**: Risk & option mapper — structure tradeoffs, alternatives, and decision criteria
- **Agent 3**: Deliverable formatter — structure the final report for the intended audience

Pass all previous wave outputs to each agent.

**Synthesis**: Final research report with executive summary, detailed findings, recommendations, risks, and open questions.

**Output**: `wave_04_synthesis.md`

---

## Final Report

Read `wave_01` through `wave_04`. Write `final_report.md` with:
- Research Question & Scope
- Executive Summary
- Key Findings (with evidence)
- Recommendations (ranked)
- Tradeoffs & Risks
- Open Questions & Uncertainties
- Sources & References

---

## Best Practices

1. **Primary sources win** — Official docs, vendor repos, and direct codebase evidence outrank opinion blogs
2. **Quantify where possible** — Benchmarks, version numbers, adoption stats, and cost estimates improve decision quality
3. **Preserve source traceability** — Keep enough references that someone else can verify your claims
4. **Distinguish fact from opinion** — Label claims appropriately; never present speculation as certainty
5. **Embrace uncertainty** — Explicitly state when evidence is weak or conflicting rather than forcing false confidence

---
name: fact-checking
description: |
  Verify facts, claims, and information accuracy through cross-referencing,
  source validation, and logical analysis. Essential for maintaining 
  high-quality outputs across all agent tasks.
---
# Skill: Fact-Checking

Verify facts, claims, and information accuracy through cross-referencing, source validation, and logical analysis. Essential for maintaining high-quality outputs across all agent tasks.

---

## When to Use

### Must Verify
- Before implementing based on assumptions
- When conflicting information found
- Before finalizing architectural decisions
- When citing statistics or benchmarks
- When making claims about third-party behavior
- When stating API specifications

### Recommended to Verify
- Historical facts about technologies
- Version numbers and compatibility claims
- Performance benchmarks
- Security best practices
- Legal/regulatory requirements

### Quick Check Sufficient
- Commonly known facts
- Internal project details
- Personal opinions/experiences

---

## Verification Process

### 1. Identify Claim
Extract specific, testable facts from the statement:
- Convert vague statements to specific claims
- Identify quantifiable assertions
- Note any implied causation or correlation

**Example:**
```
Statement: "Python 3.12 is much faster than 3.11"
Claims to verify:
- Python 3.12 exists and is released
- Performance improvements over 3.11
- Magnitude of improvement ("much faster")
```

### 2. Source Check
Cross-reference with reliable sources in priority order:

#### Tier 1 (Highest Credibility)
- Official documentation (docs.python.org, react.dev, etc.)
- RFCs and technical specifications
- Peer-reviewed academic papers
- Official release notes and changelogs
- Government/regulatory publications

#### Tier 2 (High Credibility)
- Official blog posts from maintainers
- Stack Overflow accepted answers (high vote count)
- Established technical publications (ACM, IEEE)
- Well-maintained GitHub repositories (official orgs)
- Books from reputable publishers (O'Reilly, Manning)

#### Tier 3 (Medium Credibility)
- Popular technical blogs (with attribution)
- Community wikis (MDN, Arch Wiki)
- Conference talks from known experts
- GitHub issues/PRs from official repos

#### Tier 4 (Low Credibility / Avoid)
- Random forum posts without verification
- Unattributed claims
- Outdated sources (check date)
- Sources with known bias

### 3. Logic Analysis
Check for common issues:
- **Contradictions**: Does the claim conflict with known facts?
- **Fallacies**: False causation, hasty generalization, appeal to authority
- **Scope errors**: Overgeneralizing from specific cases
- **Recency**: Is the information still current?
- **Context**: Does it apply to the specific situation?

### 4. Confidence Score
Assign 0.0-1.0 based on:

| Score | Meaning | When to Use |
|-------|---------|-------------|
| 0.95-1.0 | Certain | Official docs, verified by multiple tier-1 sources |
| 0.80-0.94 | High confidence | Strong tier-1 or multiple tier-2 sources |
| 0.60-0.79 | Moderate confidence | Single tier-2 or multiple tier-3 sources |
| 0.40-0.59 | Low confidence | Tier-3 sources, limited verification |
| 0.20-0.39 | Very low confidence | Weak sources, conflicting information |
| 0.0-0.19 | Unsupported | No reliable sources found |

### 5. Verdict Assignment

| Verdict | Confidence Range | Action |
|---------|------------------|--------|
| **verified** | 0.90-1.0 | Proceed with confidence |
| **likely_true** | 0.70-0.89 | Proceed, note as assumption |
| **uncertain** | 0.40-0.69 | Flag for additional verification |
| **likely_false** | 0.20-0.39 | Do not proceed without correction |
| **false** | 0.0-0.19 | Correct immediately |

---

## Output Format

Always provide structured output:

```markdown
## Fact Check Result

**Claim:** [Original claim]
**Depth:** [quick/standard/thorough]

### Verdict: [VERIFIED/LIKELY_TRUE/UNCERTAIN/LIKELY_FALSE/FALSE]
**Confidence:** [0.XX]

### Reasoning
[Detailed explanation of findings]

### Sources
| Source | Credibility | Relevance |
|--------|-------------|-----------|
| [source name] | [high/medium/low] | [direct/indirect] |

### Corrections (if needed)
[Corrected version of claim]

### Recommendation
[Proceed with caution / Verify further / Do not use]
```

---

## Common Verification Scenarios

### API/Documentation Claims
```
Claim: "React 18 introduced automatic batching"
Verification:
1. Check react.dev documentation
2. Review React 18 release notes
3. Verify behavior details
Expected confidence: 0.95+
```

### Performance Claims
```
Claim: "This algorithm is O(n log n)"
Verification:
1. Analyze the algorithm implementation
2. Cross-reference with CS literature
3. Consider best/average/worst cases
Note: May need code review for certainty
```

### Security Claims
```
Claim: "This encryption is military-grade"
Verification:
1. Check NIST recommendations
2. Review cryptographic standards
3. Be highly skeptical of marketing terms
Common issue: "Military-grade" is not a standard
```

### Version/Compatibility Claims
```
Claim: "Node.js 20 requires Python 3.9+"
Verification:
1. Check Node.js release notes
2. Review build requirements documentation
3. Verify for specific platforms
```

---

## Red Flags to Watch For

1. **Absolute statements**: "always", "never", "100%" without proof
2. **Vague quantifiers**: "much faster", "significantly better" without numbers
3. **Appeal to novelty**: "latest", "modern" as justification
4. **Unsourced statistics**: Numbers without citations
5. **Cherry-picked data**: Single data points presented as trends
6. **Survivorship bias**: Only success stories mentioned
7. **False equivalencies**: Comparing incomparable things
8. **Outdated information**: Not checking publication dates

---

## Integration with Agent Workflow

### Before Implementation
```
1. Identify all claims in the plan
2. Verify technical specifications
3. Check version compatibility
4. Confirm API behaviors
5. Only then proceed to code
```

### During Review
```
1. Spot-check key assertions
2. Verify external references
3. Confirm cited versions
4. Validate quoted behavior
```

### After Completion
```
1. Document sources for key claims
2. Note any assumptions made
3. Flag areas needing future verification
```

---

## Proficiency Notes (0.8 Level)

At proficiency 0.8, agents should:
- ✅ Automatically verify claims before implementation
- ✅ Distinguish between tier 1-4 sources
- ✅ Provide confidence scores for uncertain claims
- ✅ Flag contradictions in source material
- ✅ Document verification sources

Not expected:
- ❌ Deep primary research
- ❌ Original fact discovery
- ❌ Legal/regulatory interpretation

---

## Version History

- **1.0.0** (2026-04-08): Initial skill definition

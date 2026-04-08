---
name: prompt-engineering
description: |
  Craft effective prompts for AI agents and LLMs.
  Optimizes for clarity, context, constraints, and output format.
  Use when writing prompts for other agents, optimizing existing prompts,
  creating system prompts, or designing prompt templates.
---


# Prompt Engineering

Guide for crafting effective prompts that produce reliable, high-quality outputs from AI agents and LLMs.

## Core Framework: CICE

Structure every prompt with four key components:

1. **Context** - Background information the agent needs
2. **Instruction** - Clear, specific task description
3. **Constraints** - Boundaries and limitations
4. **Examples** - Sample inputs/outputs (when helpful)

## Step-by-Step Process

### 1. Analyze Task and Target Agent

Consider:
- **Agent capability**: What does this agent type specialize in?
- **Task complexity**: Simple task (1 sentence) vs complex (multi-step)
- **Domain knowledge**: What background context is needed?
- **Output requirements**: What format, length, style?

### 2. Structure the Prompt

**Context Block** (lead with this):
```
Background: [relevant project/domain info]
Current state: [what exists now]
Goal: [what we're trying to achieve]
```

**Instruction Block** (be specific):
- Use action verbs: "Analyze", "Generate", "Refactor", "Create"
- Specify scope: "all files in src/" not "the code"
- Include success criteria

**Constraints Block** (set boundaries):
```
Requirements:
- MUST: [non-negotiable requirements]
- MUST NOT: [prohibited actions]
- Prefer: [stylistic preferences]
```

**Output Format** (specify structure):
```
Output format:
- Format: [markdown/json/code/etc]
- Length: [brief/detailed/specific count]
- Structure: [sections/fields to include]
```

### 3. Add Specificity and Remove Ambiguity

**Replace vague terms:**
| Vague | Specific |
|-------|----------|
| "improve this" | "reduce function length to <20 lines" |
| "handle errors" | "catch NetworkError and retry 3 times" |
| "make it faster" | "reduce time complexity from O(n²) to O(n)" |
| "good quality" | "follow PEP8, add type hints, 90%+ test coverage" |

**Quantify when possible:**
- "Extract the top 5 errors" not "extract important errors"
- "Summarize in 2-3 sentences" not "provide a brief summary"

### 4. Include Error Handling Guidance

Add instructions for edge cases:
```
If [condition]:
  - Do [action]
  - Then [follow-up]
Otherwise:
  - Do [alternative]
```

## Examples

### Good Prompt Example

```markdown
## Context
We have a Python Flask API (`app.py`) that handles user authentication. 
The login endpoint currently returns generic error messages.

## Task
Refactor the `/login` endpoint to return specific, actionable error messages
while maintaining security (don't expose internal details).

## Requirements
- MUST distinguish between: invalid email format, user not found, wrong password
- MUST NOT reveal which field was incorrect (prevent user enumeration)
- MUST return HTTP 400 for client errors, 500 for server errors
- MUST log detailed errors server-side for debugging

## Output Format
Provide:
1. Modified code for the `/login` endpoint
2. Error message mapping table (scenario → user message → log message)
3. Brief explanation of security considerations

## Edge Cases
- If database connection fails: return generic error, log specifics
- If request JSON is malformed: return "Invalid request format"
```

**Why this works:**
- Clear context about current state
- Specific, measurable requirements
- Explicit constraints (MUST/MUST NOT)
- Structured output specification
- Edge case handling

### Bad Prompt Example (Before/After)

**BEFORE (Vague):**
```
Fix the login code to make it better.
```

**AFTER (Specific):**
```markdown
## Context
File: `app.py`, function `login()` (lines 45-67)
Current behavior: Returns "Error" for all failure cases

## Task
Improve error handling to provide user-friendly messages without 
compromising security.

## Requirements
- Distinguish input validation errors from auth failures
- User-facing messages must be generic ("Invalid credentials")
- Server logs must include specific failure reason
- Maintain existing successful login behavior

## Output
Refactored `login()` function with comments explaining changes.
```

## Anti-Patterns to Avoid

### 1. Vague Instructions

**❌ Bad:**
```
Make this code better.
```

**✅ Good:**
```
Refactor the `process_data()` function to:
- Reduce cyclomatic complexity below 10
- Extract helper functions for each processing stage
- Add input validation for null/empty values
```

### 2. Missing Context

**❌ Bad:**
```
Add tests for this function.
```

**✅ Good:**
```
Add unit tests for `calculate_total()` in `cart.py`.
Test framework: pytest
Coverage target: 90% for branches
Edge cases to cover: empty cart, negative prices, decimal precision
```

### 3. No Output Format

**❌ Bad:**
```
Analyze the requirements.
```

**✅ Good:**
```
Analyze the requirements and provide:
1. List of functional requirements (numbered)
2. List of non-functional requirements (bullet points)
3. Identified ambiguities with clarifying questions
4. Estimated complexity (Low/Medium/High) for each requirement
```

### 4. Over-Constraining

**❌ Bad:**
```
Write a function named `processUserData` that takes exactly 3 parameters:
`userId` (string, 10-50 chars), `timestamp` (ISO 8601 format), and 
`options` (object with exactly 4 boolean fields). Use exactly 15 lines.
Return a Promise that resolves to an object with exactly 5 fields...
```

**✅ Good:**
```
Create a `processUserData(userId, timestamp, options)` function that:
- Validates inputs (throws ValidationError on invalid input)
- Returns a Promise resolving to { success, data, errors }
- Keep under 50 lines; extract helpers if needed
```

## Quick Reference

### Prompt Template

```markdown
## Context
[Background needed to understand the task]

## Task
[Specific, actionable instruction]

## Requirements
- MUST: [requirement 1]
- MUST: [requirement 2]
- MUST NOT: [prohibition 1]
- Prefer: [preference 1]

## Output Format
[Desired format, structure, length]

## Examples
[Input → Output pairs if helpful]

## Edge Cases
[How to handle unexpected scenarios]
```

### Checklist

Before sending a prompt, verify:
- [ ] Context is sufficient for an outsider to understand
- [ ] Instructions use specific action verbs
- [ ] Constraints are explicit (MUST/MUST NOT)
- [ ] Output format is specified
- [ ] Edge cases are addressed
- [ ] No vague terms remain (scan for: "good", "better", "improve", "handle", "some")

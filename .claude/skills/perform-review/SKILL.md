---
name: perform-review
description: Reviews code changes for readability, logic correctness, potential bugs, and best practices. Use this skill whenever someone asks to review, check, critique, or give feedback on a code snippet, function, file, or pull request diff — regardless of language or framework.
triggers:
  - review this
  - what do you think of my code
  - any issues here
  - can you check this function
  - feedback on my PR
---

# Code Review Skill

When triggered, perform a thorough code review covering these dimensions:

## 1. Logic Correctness
- Off-by-one errors, inverted conditions, unreachable code
- Edge cases: empty inputs, null/None values, boundary values
- Correct use of return values and error propagation

## 2. Potential Bugs
- Unhandled exceptions or missing error handling
- Race conditions or shared mutable state issues
- Resource leaks (unclosed files, connections, etc.)
- Type mismatches or implicit coercions that may fail

## 3. Readability
- Clear naming for variables, functions, and classes
- Appropriate function length and single-responsibility adherence
- Consistent formatting and style within the file/project

## 4. Best Practices
- Security: injection risks, unsanitized input, hardcoded secrets
- Performance: unnecessary allocations, O(n^2) where O(n) is possible
- DRY: duplicated logic that should be extracted
- Language idioms: using language-specific patterns correctly

## Output Format

Structure findings as:

**Summary**: One-sentence overall assessment.

**Issues** (ordered by severity):
- [severity: critical/warning/nit] file:line — description of the issue and suggested fix

**What's done well**: Brief note on positive patterns observed (if any).

Keep feedback actionable and specific. Reference line numbers. Suggest fixes rather than just pointing out problems.

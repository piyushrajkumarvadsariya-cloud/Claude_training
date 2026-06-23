---
name: unit-test-writer
description: >
 Generates unit tests for functions, methods, or modules in my application.
 Covers happy path, edge cases, error conditions, and boundary values.
 Trigger phrases: 'write tests for', 'add unit tests', 'test this function',
 'generate test cases', 'how would you test this', 'write me some tests',
 'add coverage for'. Works with any testing framework or language.
---
 
## Test Structure
For each function, generate tests that cover:
- **Happy path**: expected inputs produce expected outputs
- **Edge cases**: empty input, null/undefined, zero, maximum values
- **Error cases**: invalid types, out-of-range values, network failures
- **Boundary values**: first/last item, min/max thresholds
 
## Output Format
Group tests logically (one describe/group per function).
Each test must follow Arrange → Act → Assert structure.
Name tests as: 'should [expected behavior] when [condition]'.
 
## Before Writing
Identify the function's: inputs, outputs, side effects, and failure modes.
State these briefly before writing the tests.
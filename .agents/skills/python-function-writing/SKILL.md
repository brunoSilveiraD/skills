---
name: python-function-writing
description: Write or refactor Python functions that are cohesive, readable, and safe to maintain. Use when Codex needs to create a new Python function, improve an existing one, add clear function descriptions or docstrings, introduce input validation, structure try/except blocks correctly, reduce complexity, or demonstrate Python best practices in application code, scripts, utilities, and backend logic.
---

# Python Function Writing

## Overview

Write Python functions that do one clear job, read top-to-bottom, and fail in understandable ways. Favor code that explains intent through naming, structure, and targeted error handling instead of clever shortcuts.

## Workflow

1. Identify the function's single responsibility before writing code.
2. Determine the function boundary:
   - inputs
   - return value
   - side effects
   - expected failure modes
3. Choose a function shape that matches the task:
   - pure transformation
   - validation plus transformation
   - orchestration of smaller helpers
   - I/O wrapper around external systems
4. Write the smallest cohesive implementation that handles the expected path clearly.
5. Add a concise docstring when it helps a future reader understand purpose, parameters, return value, or raised exceptions.
6. Use try/except only around operations that can actually fail and only when the function can add useful context or recovery behavior.
7. Review for cohesion, naming, duplication, and whether a helper function would make the code easier to understand.

## Function Rules

- Keep each function focused on one responsibility.
- Prefer explicit parameter names and predictable return shapes.
- Validate inputs near the top when invalid data is likely or costly to debug later.
- Return early for guard clauses instead of nesting deeply.
- Extract helper functions when one block handles a separate concern.
- Avoid mixing parsing, business rules, formatting, and I/O in one large function unless the task is truly tiny.
- Preserve existing project conventions when working in an established codebase.

## Docstrings And Descriptions

Add a docstring when the function is non-trivial, reused, part of a public module surface, or likely to be edited by others. Keep it short and useful.

Include:
- what the function does
- what the key parameters represent when not obvious
- what it returns when shape or meaning matters
- what exceptions it raises when callers need to react

Skip long docstrings for tiny internal helpers where the code is already obvious.

## Error Handling

Use try/except deliberately.

- Wrap the narrowest failing operation, not the whole function by default.
- Catch specific exceptions instead of broad `Exception` when practical.
- Re-raise with added context when that will help debugging or caller behavior.
- Avoid swallowing errors silently.
- Use `else` or `finally` only when they make control flow clearer.

Use broad exception handling only at boundaries such as CLI entrypoints, jobs, or request handlers where the code must convert failures into logs, messages, or standardized responses.

## Refactoring Guidance

When improving an existing function:

1. Preserve behavior unless the user asks for a semantic change.
2. Split mixed concerns into helpers before changing logic.
3. Replace vague names with intent-revealing ones.
4. Remove deeply nested branches with guard clauses or extracted steps.
5. Tighten exception handling so each catch block has a clear purpose.
6. Keep the final version boring in a good way: readable, unsurprising, and easy to test.

## Reference Files

- Read [references/function_patterns.md](references/function_patterns.md) for concrete examples of strong function structure, docstrings, validation, and exception handling.


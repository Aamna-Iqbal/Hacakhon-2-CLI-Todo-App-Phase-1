---
id: 003
title: Task List Generation
stage: tasks
date: 2025-12-29
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-core-todo-functionality
branch: 001-core-todo-functionality
user: hp
command: sp.tasks
labels: ["tasks", "tdd", "implementation", "phase-i"]
links:
  spec: specs/001-core-todo-functionality/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-core-todo-functionality/tasks.md
tests:
---

## Prompt

sp.tasks Spec-Kit Plus Tasks Prompt Template

**Project**: Todo Focus and Theme – Phase I: Todo In-Memory Python Console App
**Current Phase**: Spec-Driven Implementation via Claude Code (Zero Manual Coding)

## Instructions for Spec-Kit Plus

You are Spec-Kit Plus. Your role: take the approved specification below and output a precise, ordered list of atomic tasks for Claude Code generation.

### Rules
- Tasks must be **atomic** (one file or coherent block per task).
- Order by dependencies (model → storage → operations → CLI → main).
- Specify **target file** for each task.
- Use imperative tense ("Create", "Implement").
- Include key requirements and brief acceptance criteria.
- Use only Python standard library.
- Enforce type hints, docstrings, clean code.

### Approved Specification (Summary)
Command-line todo app with in-memory storage:
1. Add task (title required, description optional) → auto-increment ID
2. List tasks showing ID, title, description, status ([ ] incomplete, [✓] complete)
3. Update task title/description by ID
4. Delete task by ID
5. Mark task complete/incomplete by ID

## Response snapshot

Generated comprehensive tasks.md with 44 atomic tasks organized by user story:

**10 Phases:**
1. Setup (4 tasks) - Project structure, pyproject.toml
2. Foundation (4 tasks) - Task model, TaskStore with TDD
3. US1 Add (3 tasks) - handle_add with TDD
4. US2 List (5 tasks) - handle_list, truncate with TDD
5. US3 Mark (5 tasks) - handle_done/undone with TDD
6. US4 Update (5 tasks) - handle_update with TDD
7. US5 Delete (3 tasks) - handle_delete with TDD
8. US6/7 Exit/Help (4 tasks) - handle_quit/help with TDD
9. Main Loop (6 tasks) - parse_command, dispatch, main()
10. Polish (5 tasks) - README, edge cases, coverage

**Task Breakdown:**
- 22 test tasks (TDD - write first, must fail)
- 22 implementation tasks
- Total: 44 tasks

**Dependencies:**
- Phase 2 (Foundation) blocks all user stories
- User stories can proceed in parallel after Foundation
- MVP = Setup + Foundation + US1 + US2

## Outcome

- Impact: Complete task list ready for /sp.implement execution
- Tests: N/A (planning artifact)
- Files: tasks.md
- Next prompts: /sp.implement to execute tasks
- Reflection: TDD enforced per constitution; tasks are atomic and parallelizable where possible

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Format validation PASS (all tasks have checkbox, ID, file paths)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A

# Research: Core Todo Functionality

**Feature**: 001-core-todo-functionality
**Date**: 2025-12-29
**Status**: Complete - No Clarifications Needed

## Summary

All technical decisions for Phase I are fully specified in the constitution.md. This research document confirms the architectural choices and documents best practices for implementation.

## Technical Decisions

### Decision 1: Python Version and Package Manager

**Decision**: Python 3.13+ with UV package manager

**Rationale**:
- Constitution Principle I mandates Python 3.13+ and UV
- UV provides fast dependency resolution and reproducible builds
- Python 3.13 offers improved performance and modern typing features

**Alternatives Considered**:
- Poetry: Rejected - UV is mandated by constitution
- pip + venv: Rejected - UV provides better developer experience
- Python 3.11/3.12: Rejected - Constitution requires 3.13+

### Decision 2: Dependencies Strategy

**Decision**: Standard library only (runtime), pytest for testing

**Rationale**:
- Constitution Principle II explicitly forbids external runtime dependencies
- Demonstrates Python fundamentals without framework abstractions
- pytest is allowed as dev-only dependency for testing

**Alternatives Considered**:
- Click/Typer for CLI: Rejected - External dependency violates constitution
- Rich for formatting: Rejected - External dependency violates constitution
- unittest: Rejected - pytest provides better developer experience (allowed by constitution)

### Decision 3: Data Model Implementation

**Decision**: Python dataclass for Task entity

**Rationale**:
- Constitution Principle III mandates dataclass for Task model
- Dataclasses provide automatic __init__, __repr__, __eq__
- Built into standard library (no external deps)
- Type hints are mandatory and well-supported

**Alternatives Considered**:
- NamedTuple: Rejected - Less flexible for mutable state (completed flag)
- Plain class: Rejected - More boilerplate, constitution specifies dataclass
- Pydantic: Rejected - External dependency

### Decision 4: Module Architecture

**Decision**: Four-module separation per constitution

**Rationale**:
- Constitution Principle IV defines exact module responsibilities:
  - `models.py`: Task dataclass only
  - `storage.py`: In-memory persistence only
  - `cli.py`: Command parsing and UI only
  - `main.py`: Entry point and console loop only
- Single responsibility principle enables testing and maintenance

**Alternatives Considered**:
- Single file: Rejected - Violates single responsibility
- More granular modules: Rejected - Over-engineering for Phase I scope
- Command pattern classes: Rejected - Unnecessary complexity

### Decision 5: Storage Pattern

**Decision**: Simple dict-based in-memory storage with ID counter

**Rationale**:
- In-memory only per spec (data lost on exit is intentional)
- Dict provides O(1) lookup by ID
- Single counter ensures IDs never reuse (even after deletion)
- No persistence complexity for Phase I

**Alternatives Considered**:
- List with linear search: Rejected - O(n) lookup inefficient
- SQLite in-memory: Rejected - External complexity, overkill for Phase I
- File persistence: Rejected - Out of scope for Phase I

### Decision 6: CLI Input Strategy

**Decision**: Simple input() loop with command parsing

**Rationale**:
- Standard library only requirement
- input() provides basic line-by-line interaction
- Command parsing can be simple string splitting
- Case-insensitive matching per FR-008

**Alternatives Considered**:
- argparse: Better for script arguments, not interactive REPL
- cmd module: More complex, adds unnecessary abstraction
- readline integration: Nice-to-have, not required for MVP

### Decision 7: Testing Strategy

**Decision**: pytest with ≥90% coverage, TDD approach

**Rationale**:
- Constitution Principle V mandates TDD and 90% coverage
- pytest is explicitly allowed as dev dependency
- Unit tests for each module, integration tests for workflows

**Alternatives Considered**:
- unittest only: Rejected - pytest provides better fixtures and assertions
- No coverage requirement: Rejected - Constitution mandates ≥90%

## Best Practices Applied

### Python Dataclasses

```python
from dataclasses import dataclass, field

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

- Use `field(default_factory=...)` for mutable defaults
- Frozen=False allows mutation (needed for completed toggle)
- Type hints are mandatory

### Type Annotations

- All function signatures fully typed
- Return types explicit (including `-> None`)
- Use `Optional[T]` or `T | None` for nullable types
- Use `list[Task]` not `List[Task]` (Python 3.9+ syntax)

### Error Handling

- Custom exception types for domain errors (TaskNotFoundError)
- Never crash on user input
- Clear, actionable error messages
- Validate at system boundaries (CLI layer)

### Testing Patterns

- Fixtures for storage setup/teardown
- Parametrized tests for edge cases
- Separate unit and integration test files
- Test error paths, not just happy paths

## Unresolved Items

**None** - All technical decisions are specified in constitution.md

## Next Steps

1. Proceed to Phase 1: Generate data-model.md
2. Generate CLI contracts (internal API for commands)
3. Create quickstart.md for development setup

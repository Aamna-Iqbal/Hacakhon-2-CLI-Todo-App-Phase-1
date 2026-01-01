# Implementation Plan: Core Todo Functionality

**Branch**: `001-core-todo-functionality` | **Date**: 2025-12-29 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-core-todo-functionality/spec.md`

## Summary

Implement a fully functional in-memory Python console todo application supporting five core operations: Add, List, Update, Delete, and Mark complete/incomplete. The application follows a strict four-module architecture (models, storage, cli, main) with Test-Driven Development, 100% type annotations, and standard library only dependencies.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only, per constitution Principle II)
**Storage**: In-memory dict-based storage (data lost on exit - intentional for Phase I)
**Testing**: pytest with ≥90% coverage requirement
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project (CLI application)
**Performance Goals**: <1 second for list operation with up to 1000 tasks
**Constraints**: No external runtime dependencies, single-user operation
**Scale/Scope**: In-memory storage supporting up to 1000 tasks per session

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status | Notes |
|-----------|-------------|--------|-------|
| I. Python 3.13+ with UV | Python 3.13+, UV package manager | ✅ PASS | pyproject.toml configured for UV |
| II. Standard Library Only | No external runtime deps | ✅ PASS | Only pytest as dev dependency |
| III. Type Safety First | 100% type annotations, dataclass | ✅ PASS | Task uses @dataclass, all signatures typed |
| IV. Single Responsibility | 4-module separation | ✅ PASS | models/storage/cli/main structure |
| V. Test-First Development | TDD, ≥90% coverage | ✅ PASS | pytest configured, coverage target set |
| VI. Spec-Driven Process | spec → plan → tasks → implement | ✅ PASS | Following process now |

**Gate Result**: ✅ ALL PRINCIPLES SATISFIED - Proceed to implementation

## Project Structure

### Documentation (this feature)

```text
specs/001-core-todo-functionality/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output (decisions confirmed)
├── data-model.md        # Phase 1 output (Task entity)
├── quickstart.md        # Phase 1 output (dev setup)
├── contracts/           # Phase 1 output
│   └── cli-commands.md  # CLI command contracts
├── checklists/
│   └── requirements.md  # Spec quality checklist
└── tasks.md             # Phase 2 output (created by /sp.tasks)
```

### Source Code (repository root)

```text
src/
└── todo/
    ├── __init__.py      # Package init, version export
    ├── main.py          # Entry point, console loop
    ├── models.py        # Task dataclass
    ├── storage.py       # TaskStore class
    └── cli.py           # Command handlers, UI formatting

tests/
├── __init__.py
├── test_models.py       # Unit tests for Task dataclass
├── test_storage.py      # Unit tests for TaskStore
├── test_cli.py          # Unit tests for command handlers
└── test_integration.py  # End-to-end workflow tests

pyproject.toml           # UV project configuration
README.md                # User documentation
```

**Structure Decision**: Single project layout selected. The application is a simple CLI tool with no frontend/backend separation or multi-platform targets. Four source modules (models, storage, cli, main) follow constitution Principle IV for single responsibility.

## Complexity Tracking

> No complexity violations detected. Design follows constitution with minimal necessary structure.

| Aspect | Decision | Justification |
|--------|----------|---------------|
| Module count | 4 modules | Matches constitution requirement exactly |
| Patterns | None (no Repository, no Command pattern) | Simple dict storage, direct function calls |
| Abstractions | TaskStore class only | Minimal abstraction for testability |

## Implementation Phases

### Phase 1: Foundation (models.py, storage.py)

**Dependencies**: None
**Deliverables**:
- Task dataclass with full type hints
- TaskStore class with CRUD operations
- Unit tests for both (test_models.py, test_storage.py)

**Key Design Decisions**:
- Task is a mutable dataclass (completed flag toggles)
- TaskStore uses dict[int, Task] for O(1) lookup
- ID counter never resets, even after deletions

### Phase 2: CLI Layer (cli.py)

**Dependencies**: Phase 1 (models, storage)
**Deliverables**:
- Command parsing (case-insensitive)
- Command handlers for all 8 commands
- Output formatting (list view, messages)
- Input validation and error handling
- Unit tests (test_cli.py)

**Key Design Decisions**:
- Commands are simple functions, not classes
- CommandResult dataclass for handler returns
- Validation at CLI boundary, not in storage

### Phase 3: Application Shell (main.py)

**Dependencies**: Phase 2 (cli)
**Deliverables**:
- Welcome message and prompt loop
- Command dispatch
- Graceful exit handling
- Integration tests (test_integration.py)

**Key Design Decisions**:
- Single main() function as entry point
- While loop for REPL
- Clean separation from command handling

### Phase 4: Polish & Documentation

**Dependencies**: Phases 1-3
**Deliverables**:
- README.md with usage instructions
- ≥90% test coverage achieved
- All edge cases tested
- pyproject.toml finalized

## Testing Strategy

### Unit Tests

| Module | Test File | Focus Areas |
|--------|-----------|-------------|
| models.py | test_models.py | Task creation, defaults, field validation |
| storage.py | test_storage.py | CRUD operations, ID generation, not-found errors |
| cli.py | test_cli.py | Command parsing, output formatting, error messages |

### Integration Tests

| Test | Description |
|------|-------------|
| Full add-list cycle | Add task, verify in list |
| Complete workflow | Add → Update → Mark done → Delete |
| Error recovery | Invalid input followed by valid input |
| Empty state handling | List when empty, delete non-existent |

### Coverage Requirements

- Target: ≥90% line coverage
- All public functions must have tests
- All error paths must be tested
- Edge cases from spec must be covered

## Extensibility Considerations

Design decisions enabling future phases:

| Future Phase | Current Design Choice | Why It Helps |
|--------------|----------------------|--------------|
| Persistence (II) | Task is a simple dataclass | Easy to serialize to JSON/SQLite |
| Persistence (II) | TaskStore is a single class | Can be replaced with persistent implementation |
| Categories (III) | Task fields are expandable | Add category field without breaking changes |
| API (IV) | CLI handlers return CommandResult | Logic decoupled from I/O, reusable for API |
| Multi-user (V) | Storage is injected into handlers | Can be replaced with shared/distributed store |

## Risk Assessment

| Risk | Impact | Mitigation |
|------|--------|------------|
| Input encoding issues | Medium | Use UTF-8, test with unicode characters |
| Large task lists slow | Low | Dict provides O(1) lookup; list is O(n) but acceptable for 1000 items |
| Console compatibility | Low | Use only standard print/input, avoid ANSI codes |

## Success Metrics

From spec SC-001 through SC-006:

- [ ] All 5 core operations work reliably
- [ ] Operations complete in under 3 interactions
- [ ] 100% invalid inputs produce helpful errors (no crashes)
- [ ] List displays in under 1 second (up to 1000 tasks)
- [ ] Help command shows all commands within 10 seconds
- [ ] Application starts in under 2 seconds

## Next Steps

Run `/sp.tasks` to generate the detailed task list for implementation.

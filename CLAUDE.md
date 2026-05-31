# asciimia — CLI ASCII Converter

## Overview
Command-line ASCII converter transforming images to ASCII art with security-first design.

## Workflow Framework

All work follows engineering principles:

### 1. Plan
- Define requirements and constraints
- Research existing implementations
- Design architecture and data flows
- Identify security considerations

### 2. Create
- Implement features with clean, focused code
- Follow security best practices (input validation, sanitization)
- Reuse existing patterns and utilities
- Default to minimal abstractions (avoid premature optimization)

### 3. Test
- Write comprehensive unit tests (pytest)
- Test edge cases and error conditions
- Validate security boundaries
- Run integration tests with real images

### 4. Deploy
- Update documentation (README, USAGE, EXAMPLES)
- Version management (CHANGELOG, setup.py)
- CI/CD validation (GitHub Actions: test, lint, release)
- PyPI publication workflow

### 5. Iterate
- Review feedback and issues
- Refine based on real-world usage
- Optimize performance where needed
- Add features incrementally

## Architecture
- **CLI**: Click-based command interface for cross-platform usage
- **Converter**: Core image-to-ASCII logic with input validation
- **Security**: File type validation, size limits, path resolution

## Key Files
- `asciimia/cli.py` — Command-line interface
- `asciimia/converter.py` — Conversion logic with security measures
- `setup.py` — Package configuration
- `.claude/decisions.md` — Executed plans and architectural decisions
- `.claude/notes/development.md` — Project progress tracking
- `.claude/plans/` — Approved implementation plans

## Security Practices
- Input file validation (type, size, path)
- Sanitized file paths using Path.resolve()
- Configurable character sets and output dimensions
- Exception handling with user-friendly errors

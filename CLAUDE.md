# asciimia — CLI ASCII Converter

## Overview
Command-line ASCII converter that transforms images and text into ASCII art. Mirrors filestack converter features with security-first design.

## Architecture
- **CLI**: Click-based command interface for cross-platform usage
- **Converter**: Core image-to-ASCII logic with input validation
- **Security**: File type validation, size limits, path resolution

## Key Files
- `asciimia/cli.py` — Command-line interface
- `asciimia/converter.py` — Conversion logic with security measures
- `setup.py` — Package configuration

## Security Practices
- Input file validation (type, size, path)
- Sanitized file paths using Path.resolve()
- Configurable character sets and output dimensions
- Exception handling with user-friendly errors

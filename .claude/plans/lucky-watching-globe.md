# Plan: Improve asciimia Help, Documentation, and System Integration

## Context

The asciimia CLI project needs several enhancements to improve user experience and align with engineering best practices:

1. **Help Message**: Current help uses Click defaults with inconsistent short flags. User wants standardized format with specific short flags (-C for --chars, -D for --color-depth, -V for --version, -h for --help)
2. **Color Palette Display**: Help should show the default character set visually so users understand what they're customizing
3. **CLAUDE.md Methodology**: Current CLAUDE.md lacks workflow documentation. Should follow engineering principles: Plan → Create → Test → Deploy → Iterate
4. **System Integration**: User wants to integrate asciimia with fastfetch/MOTD for displaying ASCII art on shell startup
5. **Notes**: Need to establish note-taking for tracking project progress

## Critical Files

- `asciimia/cli.py` - CLI command definitions and help formatting (170 lines)
- `asciimia/__init__.py` - Version constant (__version__ = "0.1.0")
- `CLAUDE.md` - Project methodology documentation (21 lines)
- `docs/EXAMPLES.md` - Integration examples section (existing)
- Notes directory (to be created/updated)

## Implementation Plan

### 1. Enhance CLI Help Message

**File:** `asciimia/cli.py`

**Changes:**

a) **Add version flag** to main CLI group:
   - Import `__version__` from `asciimia` package
   - Add `@click.version_option(version=__version__, prog_name='asciimia', message='%(prog)s version %(version)s')` decorator
   - Customize to use `-V` and `--version` flags

b) **Standardize short flags** on convert command:
   - Change `--chars` from `-c` to `-C` (capital C)
   - Add `-D` short flag to `--color-depth` (currently has none)
   - Keep existing: `-o` (output), `-w` (width), `--color` (no short flag - it's a boolean)

c) **Customize help option**:
   - Add `context_settings={'help_option_names': ['-h', '--help']}` to `@click.group()` decorator
   - This enables both `-h` and `--help` (Click default is only `--help`)

d) **Add color palette display**:
   - Create helper function `display_color_palette()` that:
     - Prints "Default color palette (dark to light):"
     - Shows each character in the default set with visual spacing
     - Optionally shows ANSI color samples for each depth mode
   - Call this function in the CLI group's epilog or as custom help formatter

**Pattern to reuse:**
- Existing Click option patterns (lines 113-123)
- Version constant from `asciimia/__init__.py:__version__`

### 2. Display Color Palette in Help

**Implementation approach:**

Add a custom help epilog that displays the default character set:

```python
HELP_EPILOG = """
Default color palette (dark to light):
  @  %  #  *  +  =  -  :  .  (space)

Color depth modes:
  • xterm256:  256 colors (default, widely supported)
  • 16:        16 ANSI colors (maximum compatibility)  
  • truecolor: 24-bit RGB (modern terminals)
"""
```

Attach to CLI group via `@click.group(epilog=HELP_EPILOG)`

### 3. Update CLAUDE.md with Engineering Principles

**File:** `CLAUDE.md`

**New structure:**

```markdown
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
[existing content...]

## Key Files
[existing content...]

## Security Practices
[existing content...]
```

### 4. Add System Integration Documentation

**File:** `docs/EXAMPLES.md`

**New section to add** (after existing Integration Examples section):

```markdown
## System Integration

### fastfetch Integration

Add ASCII art to fastfetch output by creating a custom logo:

1. Generate ASCII art:
   ```bash
   asciimia convert ~/Pictures/logo.png --width 40 --color > ~/.config/fastfetch/logo.txt
   ```

2. Configure fastfetch (`~/.config/fastfetch/config.jsonc`):
   ```json
   {
     "logo": {
       "type": "file",
       "source": "~/.config/fastfetch/logo.txt",
       "color": "none"
     }
   }
   ```

### MOTD (Message of the Day) Integration

**Option 1: Static MOTD**

```bash
# Generate ASCII art banner
asciimia convert ~/logo.png --width 60 --color | sudo tee /etc/motd

# Or add to /etc/update-motd.d/20-asciimia (Ubuntu/Debian):
#!/bin/bash
asciimia convert /usr/share/pixmaps/logo.png --width 60 --color
```

**Option 2: Dynamic MOTD (random images)**

Create `/etc/update-motd.d/20-asciimia`:
```bash
#!/bin/bash
IMAGE=$(find ~/Pictures/motd -name "*.png" | shuf -n 1)
asciimia convert "$IMAGE" --width 60 --color --chars " .:-=+*#%@"
```

Make executable: `sudo chmod +x /etc/update-motd.d/20-asciimia`

### Shell Startup Integration

**Add to ~/.bashrc or ~/.zshrc:**

```bash
# Display random ASCII art on shell startup
if [ -d ~/Pictures/ascii-collection ]; then
    IMAGE=$(find ~/Pictures/ascii-collection -type f | shuf -n 1)
    asciimia convert "$IMAGE" --width 60 --color 2>/dev/null || true
fi
```

**Performance tip:** Pre-generate ASCII art for faster shell startup:
```bash
# Generate once
mkdir ~/.ascii-cache
for img in ~/Pictures/*.png; do
    asciimia convert "$img" --width 60 --color > ~/.ascii-cache/$(basename "$img").txt
done

# Display from cache in ~/.bashrc
cat $(find ~/.ascii-cache -name "*.txt" | shuf -n 1)
```
```

### 5. Create Notes Infrastructure

**File:** `notes/development.md` (new)

**Content:**

```markdown
# asciimia Development Notes

## 2026-05-30 - Project Initialization Complete

### Completed
- ✅ Initial CLI implementation with Click framework
- ✅ Color feature (xterm256, 16-color, truecolor modes)
- ✅ Shell completion (bash/zsh/fish)
- ✅ 32 comprehensive pytest tests (all passing)
- ✅ GitHub Actions CI/CD (test, lint, release)
- ✅ Complete documentation suite (USAGE, EXAMPLES, RELEASE, QUICKSTART)
- ✅ PyPI-ready setup.py

### Current Tasks
- [ ] Standardize help message format (-C, -D, -V, -h flags)
- [ ] Add color palette display to help
- [ ] Update CLAUDE.md with engineering workflow
- [ ] Add fastfetch/MOTD integration examples

### Technical Decisions
- **Color conversion**: RGB to ANSI with 3 modes for compatibility
- **Security**: 10MB file limit, format whitelist, path sanitization
- **Testing**: Fixtures with cleanup, coverage for all color modes
- **Model**: Haiku for cost-effective development agents

### Known Issues
- Pillow deprecation warnings (Image.getdata() - non-urgent, fix in v0.2.0)

### Next Steps
- Complete help improvements (this plan)
- Tag v0.1.0 release
- Monitor PyPI publication via GitHub Actions
```

## Verification Steps

After implementation:

1. **Test help message**:
   ```bash
   source venv/bin/activate
   asciimia -h              # Should show customized help with palette
   asciimia --help          # Should work identically
   asciimia -V              # Should show version
   asciimia convert -h      # Should show updated short flags
   ```

2. **Verify short flags work**:
   ```bash
   asciimia convert sample.jpg -C " .:-=+*#%@"  # Custom chars with -C
   asciimia convert sample.jpg -D truecolor     # Color depth with -D
   asciimia convert sample.jpg -o out.txt       # Output (existing -o)
   asciimia convert sample.jpg -w 50            # Width (existing -w)
   ```

3. **Test system integration**:
   ```bash
   # fastfetch test
   asciimia convert sandbox/sample.jpg --width 40 --color > /tmp/test-logo.txt
   cat /tmp/test-logo.txt  # Verify colored output

   # MOTD test (safe test without sudo)
   asciimia convert sandbox/pattern.png --width 60 --color
   ```

4. **Validate CLAUDE.md**:
   - Read CLAUDE.md and verify engineering workflow is documented
   - Ensure it's concise and actionable for future development

5. **Check notes**:
   - Verify notes/development.md exists and is current
   - Update with completion of this plan

## Summary

This plan improves asciimia's usability through standardized help formatting, visual color palette display, documented engineering workflow, and practical system integration examples. All changes maintain backward compatibility while enhancing discoverability and user experience.

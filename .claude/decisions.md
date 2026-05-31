# asciimia Project Decisions

This document tracks all executed plans and architectural decisions for the asciimia project.

---

## 2026-05-30 - Help Message and Documentation Improvements

**Plan:** `lucky-watching-globe.md`

**Context:**
Initial version (0.1.0) needed improvements to help formatting, documentation, and system integration examples.

**Decisions Made:**

### 1. Standardized Help Flags
- Changed `--chars` short flag from `-c` to `-C` (capital C to distinguish from color)
- Added `-c` as short flag for `--color` (common convention)
- Added `-D` as short flag for `--color-depth`
- Added `-V` for `--version` (in addition to `--version`)
- Enabled `-h` for help (in addition to `--help`)

**Rationale:** Consistency and discoverability. Common CLI conventions.

### 2. Color Palette Display in Help
Added `HELP_EPILOG` to display:
- Default character set visually: `@  %  #  *  +  =  -  :  .  (space)`
- Color depth mode descriptions (xterm256, 16, truecolor)

**Rationale:** Users need to understand what they're customizing when using `--chars`.

### 3. Engineering Workflow in CLAUDE.md
Documented Plan → Create → Test → Deploy → Iterate methodology.

**Rationale:** Establishes consistent engineering practices for all project work.

### 4. System Integration Examples
Added docs/EXAMPLES.md section covering:
- fastfetch integration (custom logo configuration)
- MOTD integration (static and dynamic options)
- Shell startup integration (bashrc/zshrc examples with performance tips)

**Rationale:** Common use cases for ASCII art in system environments.

### 5. Color Output Fix
**Bug:** click.echo() strips ANSI escape codes by default.
**Fix:** Use `print()` for colored output, keep `click.echo()` for monochrome.
**File:** asciimia/cli.py line ~178

**Rationale:** Preserve ANSI codes in colored output while maintaining click's benefits for monochrome.

### 6. Notes Infrastructure
Created `.claude/notes/development.md` to track:
- Completed features
- Current tasks
- Technical decisions
- Known issues
- Next steps

**Rationale:** Persistent project knowledge across conversations.

**Test Coverage:**
- Added `test_colored_output_contains_ansi_codes()` to verify ANSI escape sequences
- All 33 tests passing

**Verification:**
```bash
asciimia -h              # Shows help with palette
asciimia -V              # Shows version
asciimia convert img.jpg -C " .:-=+*#%@" -D truecolor -c  # All short flags work
```

**Status:** ✅ Completed and verified

---

## 2026-05-30 - Project Organization Structure

**Decision:** Reorganize project documentation and planning artifacts under `.claude/` folder.

**Structure:**
```
.claude/
├── decisions.md         # Executed plans and architectural decisions
├── notes/
│   └── development.md   # Project progress tracking
├── plans/               # Approved implementation plans
└── settings.json        # Project-specific settings (model: haiku)
```

**Rationale:**
- Centralized location for all project meta-documentation
- Clear separation between project code and project management
- Persistent knowledge base across conversations
- Plans are documented as decisions when executed

**Migration:**
- Moved `notes/` → `.claude/notes/`
- Copied session plan `lucky-watching-globe.md` → `.claude/plans/`
- Created `.claude/decisions.md` to track all plan executions

**Status:** ✅ Completed

---

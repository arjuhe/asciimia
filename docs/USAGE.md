# asciimia CLI Usage Guide

## Overview

`asciimia` is a command-line tool for converting images into ASCII art with advanced customization and security features.

## Commands

### convert

Convert an image file to ASCII art.

#### Syntax
```bash
asciimia convert <input_file> [OPTIONS]
```

#### Arguments
- **input_file** (required): Path to the image file to convert
  - Must exist and be readable
  - Supported formats: JPG, JPEG, PNG, GIF, BMP, WEBP
  - Maximum file size: 10 MB

#### Options

| Option | Short | Type | Default | Description |
|--------|-------|------|---------|-------------|
| `--output` | `-o` | PATH | - | Save ASCII art to file instead of printing to terminal |
| `--width` | `-w` | INTEGER | 100 | Output width in characters (range: 20-200) |
| `--chars` | `-c` | STRING | `@%#*+=-:. ` | Character set for ASCII art, ordered from dark to light |
| `--color` | - | FLAG | false | Enable colored ASCII output using ANSI escape codes |
| `--color-depth` | - | CHOICE | xterm256 | Color depth for colored output: `xterm256`, `16`, or `truecolor` |

#### Examples

**Basic conversion - print to terminal:**
```bash
asciimia convert photo.jpg
```

**Save to file:**
```bash
asciimia convert photo.png -o result.txt
```

**Custom width:**
```bash
asciimia convert image.gif --width 80
```

**Custom character set:**
```bash
asciimia convert photo.jpg --chars " .:-=+*#%@"
```

**Colored output with xterm256:**
```bash
asciimia convert photo.jpg --color --color-depth xterm256
```

**Colored output with true color:**
```bash
asciimia convert image.png --color --color-depth truecolor --output colored.txt
```

**Colored ASCII art with 16-color palette:**
```bash
asciimia convert photo.jpg --color --color-depth 16
```

---

### completion

Install shell completion for `asciimia` (bash, zsh, or fish).

#### Syntax
```bash
asciimia completion [OPTIONS]
```

#### Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `--shell` | CHOICE | bash | Shell type: `bash`, `zsh`, or `fish` |

#### Examples

**Install bash completion:**
```bash
asciimia completion
```

**Install zsh completion:**
```bash
asciimia completion --shell zsh
```

**Install fish completion:**
```bash
asciimia completion --shell fish
```

#### What it does

The completion command:
1. Generates a completion script for your shell
2. Installs it to the appropriate location:
   - **bash**: `~/.bash_completion.d/asciimia`
   - **zsh**: `~/.zsh/completion/_asciimia`
   - **fish**: `~/.config/fish/completions/asciimia.fish`
3. Updates your shell configuration file (`.bashrc` or `.zshrc`)
4. Guides you through enabling the completion

After installation, restart your shell or source your shell configuration file to enable completion.

---

## Common Options

### Width (`-w`, `--width`)

Controls the output width in characters. Affects the detail level and overall appearance:
- **20-50**: Coarse, blocky ASCII art
- **50-100**: Standard, balanced output
- **100-200**: Detailed, finer representation

Default: `100`

### Character Set (`-c`, `--chars`)

Define the characters used for the ASCII art, ordered from darkest to lightest:
- Default: `@%#*+=-:. ` (space as lightest)
- Alternative: `" .:-=+*#%@"` (reverse order)
- Custom: Use any string of characters

The brightness of the character depends on its position in the string and the pixel brightness value.

### Color Output

Enable colored ASCII art using ANSI escape codes:
- `--color`: Enable colored output
- `--color-depth`: Choose the color palette:
  - `xterm256`: 256-color palette (good balance, works on most terminals)
  - `16`: Limited to 16 ANSI colors (maximum compatibility)
  - `truecolor`: Full RGB color support (requires modern terminal)

### Output (`-o`, `--output`)

Save the ASCII art to a file instead of printing to stdout:
```bash
asciimia convert input.jpg -o output.txt
```

If not specified, the ASCII art is printed to the terminal.

---

## Error Handling

The tool provides clear error messages for common issues:

| Error | Cause | Solution |
|-------|-------|----------|
| "File not found" | Input file doesn't exist | Check the file path |
| "Unsupported format" | File format not supported | Use JPG, PNG, GIF, BMP, or WEBP |
| "File too large" | File exceeds 10 MB limit | Use a smaller or compressed image |
| "Cannot identify image format" | Invalid or corrupted image | Verify the image file integrity |

---

## Tips & Tricks

1. **Experiment with character sets**: Different character sets create different visual effects
2. **Combine width with character count**: Longer character sets work better with higher widths
3. **Color depth choice**: Use `xterm256` for SSH/remote terminals, `truecolor` for modern local terminals
4. **Preview before saving**: Always preview output in terminal before saving to file
5. **GIF support**: GIF files are converted using the first frame

---

## Performance

- **Small images** (< 1 MB): < 1 second
- **Medium images** (1-5 MB): 1-3 seconds
- **Large images** (5-10 MB): 3-10 seconds

File size and output width affect conversion time.

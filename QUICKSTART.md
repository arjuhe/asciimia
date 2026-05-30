# asciimia Quick Start

## Installation

1. Clone the repository:
```bash
git clone git@github.com:arjuhe/asciimia.git
cd asciimia
```

2. Create and activate a virtual environment:
```bash
python3.11 -m venv venv --copies --prompt asciimia-dev
source venv/bin/activate
```

3. Install asciimia:
```bash
pip install -e .
```

## Basic Usage

### Convert an image to ASCII art

```bash
asciimia convert path/to/image.jpg
```

### Save output to a file

```bash
asciimia convert path/to/image.jpg --output result.txt
```

### Customize width

```bash
asciimia convert path/to/image.jpg --width 80
```

### Use custom character set

```bash
asciimia convert path/to/image.jpg --chars " .:-=+*#%@"
```

## Options

- `--output, -o` — Save output to file instead of printing to terminal
- `--width, -w` — Output width in characters (default: 100, range: 20-200)
- `--chars, -c` — Character set for ASCII art (default: '@%#*+=-:. ')
- `--color` — Enable colored ASCII output using ANSI escape codes
- `--color-depth` — Color depth: `xterm256` (default), `16`, or `truecolor`
- `--help` — Show help message

## Examples

```bash
# Basic conversion
asciimia convert photo.png

# High-detail conversion
asciimia convert photo.png --width 200 --output ascii-art.txt

# Custom characters (light to dark)
asciimia convert photo.png --chars " .,;:clodxkO0KXNWM"

# Colored ASCII art (256 colors)
asciimia convert photo.jpg --color

# Colored with truecolor (24-bit RGB)
asciimia convert photo.jpg --color --color-depth truecolor

# Colored output to file
asciimia convert photo.png --color --color-depth xterm256 --output colored.txt
```

## Supported Formats

- JPG/JPEG
- PNG
- GIF
- BMP
- WEBP

## Troubleshooting

If you get a "module not found" error, make sure:
1. Your virtual environment is activated
2. You've run `pip install -e .` from the project directory

For help, run:
```bash
asciimia --help
asciimia convert --help
```

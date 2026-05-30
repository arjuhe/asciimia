# asciimia

A secure, feature-rich command-line ASCII converter that transforms images into beautiful ASCII art with support for colors, custom character sets, and flexible output options.

## ✨ Features

- **Image Conversion**: Convert JPG, PNG, GIF, BMP, and WebP images to ASCII art
- **Colored Output**: Generate colored ASCII art using ANSI escape codes with multiple color depth options (16-color, xterm256, or truecolor)
- **Customizable Output**: 
  - Adjustable width (20-200 characters) for fine-tuning detail level
  - Custom character sets for unique visual effects
  - Save to file or print to terminal
- **Secure Design**: 
  - Input file validation (type, size, and path resolution)
  - 10 MB file size limit
  - Safe path handling with Path.resolve()
- **Cross-Platform**: Works on Linux, macOS, and Windows
- **Shell Completion**: Built-in shell completion for bash, zsh, and fish
- **User-Friendly**: Clear error messages and helpful CLI feedback

## 📦 Installation

```bash
pip install -e .
```

Or from the repository:

```bash
git clone https://github.com/yourusername/asciimia.git
cd asciimia
pip install -e .
```

## 🚀 Quick Start

### Basic Usage

Convert an image to ASCII art and display in terminal:

```bash
asciimia convert photo.jpg
```

### Save to File

```bash
asciimia convert photo.jpg -o output.txt
```

### Customize Output Width

```bash
asciimia convert photo.jpg --width 80
```

### Generate Colored ASCII Art

```bash
asciimia convert photo.jpg --color --color-depth xterm256
```

### Custom Character Set

```bash
asciimia convert photo.jpg --chars " .:-=+*#%@"
```

## 📖 Documentation

For detailed information, see our documentation:

- **[USAGE.md](docs/USAGE.md)** - Complete CLI reference with all options and commands
- **[EXAMPLES.md](docs/EXAMPLES.md)** - Practical examples for common use cases

## 🛠️ Supported Formats

- **JPG/JPEG** - Standard image format
- **PNG** - Raster graphics format
- **GIF** - Animated format (first frame only)
- **BMP** - Windows bitmap format
- **WebP** - Modern compressed format

## ⚙️ Options

| Option | Short | Type | Default | Description |
|--------|-------|------|---------|-------------|
| `--output` | `-o` | PATH | - | Save to file instead of printing |
| `--width` | `-w` | INT | 100 | Output width in characters (20-200) |
| `--chars` | `-c` | STR | @%#*+=-:. | Character set for ASCII art |
| `--color` | - | FLAG | false | Enable colored output |
| `--color-depth` | - | CHOICE | xterm256 | Color depth: xterm256, 16, or truecolor |

## 🎯 Use Cases

- Create ASCII art for documentation and README files
- Convert screenshots for quick sharing
- Generate ASCII art for terminal applications
- Process images for terminal-based art galleries
- Create ASCII wallpapers for terminal emulators

## 🔒 Security

Built with security as a core principle:

- Validates file types before processing
- Enforces file size limits (max 10 MB)
- Sanitizes file paths using `Path.resolve()`
- Comprehensive exception handling
- Input validation for all parameters

## 🧪 Development

Built with Python and the following dependencies:

- **Click** - Command-line interface
- **Pillow** - Image processing

Development setup:

```bash
# Clone and install with dev dependencies
git clone https://github.com/yourusername/asciimia.git
cd asciimia
pip install -e .
```

## 📝 Examples

### Simple conversion:
```bash
asciimia convert input.jpg
```

### High-detail output:
```bash
asciimia convert input.jpg --width 150
```

### Colored ASCII art:
```bash
asciimia convert input.jpg --color --color-depth truecolor
```

### Save with custom parameters:
```bash
asciimia convert photo.png --width 100 --chars " .::-=+*#%@" -o output.txt
```

## 📄 License

See LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

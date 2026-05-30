# Changelog

All notable changes to asciimia will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-05-30

### Added
- Initial release of asciimia CLI tool
- Image-to-ASCII conversion with support for JPG, PNG, GIF, BMP, and WEBP formats
- Configurable output width (20-200 characters)
- Custom character set support for ASCII art generation
- Colored ASCII output with multiple color depths (xterm256, 16-color, truecolor)
- Shell completion support for bash, zsh, and fish shells
- Cross-platform CLI interface using Click framework
- Security-first design with file validation and size limits
- Configurable input and output handling
- Comprehensive error handling with user-friendly messages

### Security
- Input file type validation
- File size limit enforcement
- Sanitized file path resolution using Path.resolve()
- Protected against path traversal attacks

## Unreleased

### Planned Features
- Batch image conversion support
- Video frame extraction and conversion
- GIF animation to ASCII animation
- Web UI interface
- Configuration file support
- Performance optimization for large images

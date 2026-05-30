# asciimia Test Sandbox

This directory contains sample images and test scripts for testing asciimia features.

## Quick Tests

```bash
# Test basic conversion
asciimia convert sample.jpg

# Test colored output
asciimia convert sample.jpg --color

# Test different widths
asciimia convert sample.jpg --width 50
asciimia convert sample.jpg --width 150

# Test color depths
asciimia convert sample.jpg --color --color-depth 16
asciimia convert sample.jpg --color --color-depth xterm256
asciimia convert sample.jpg --color --color-depth truecolor
```

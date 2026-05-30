#!/bin/bash
# Test script for asciimia features

set -e

echo "=== Testing asciimia features ==="
echo

echo "1. Basic conversion (monochrome)"
asciimia convert sample.jpg --width 60
echo

echo "2. Colored conversion (xterm256)"
asciimia convert sample.jpg --width 60 --color
echo

echo "3. Colored conversion (truecolor)"
asciimia convert sample.jpg --width 60 --color --color-depth truecolor
echo

echo "4. Pattern with custom characters"
asciimia convert pattern.png --width 40 --chars " .:-=+*#%@"
echo

echo "5. Colored pattern"
asciimia convert pattern.png --width 40 --color
echo

echo "6. Save to file"
asciimia convert sample.jpg --width 80 --color --output /tmp/ascii-output.txt
echo "✓ Saved to /tmp/ascii-output.txt"
cat /tmp/ascii-output.txt | head -20
echo "..."
echo

echo "=== All tests complete ==="

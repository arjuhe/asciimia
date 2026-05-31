# asciimia Usage Examples

This guide provides practical examples for common use cases of the `asciimia` ASCII converter.

## Basic Conversions

### Simple Image to ASCII

Convert a JPG image and display the result in the terminal:

```bash
asciimia convert photo.jpg
```

### Convert PNG to ASCII

```bash
asciimia convert screenshot.png
```

---

## Saving Output

### Save to Text File

Convert an image and save the ASCII art to a file:

```bash
asciimia convert photo.jpg -o output.txt
```

### Save with Custom Width

```bash
asciimia convert photo.png --width 120 -o large_output.txt
```

### Batch Processing Multiple Images

Create ASCII versions of all JPG files in a directory:

```bash
for img in *.jpg; do
  asciimia convert "$img" -o "${img%.jpg}.txt"
done
```

---

## Width Adjustments

### Narrow Output (Low Detail)

For small terminals or reduced file size:

```bash
asciimia convert photo.jpg --width 40
```

Output: Coarse, blocky ASCII art suitable for 40-character terminal width

### Standard Width (Balanced)

```bash
asciimia convert photo.jpg --width 100
```

Output: Clear, balanced representation of the image

### Wide Output (High Detail)

For high-detail output or large displays:

```bash
asciimia convert photo.jpg --width 160
```

Output: Fine, detailed ASCII art with nuanced shading

---

## Character Set Customization

### Default Character Set

```bash
asciimia convert photo.jpg --chars "@%#*+=-:. "
```

Output: Classic ASCII art with strong contrast

### Reverse Character Set

```bash
asciimia convert photo.jpg --chars " .:-=+*#%@"
```

Output: Inverted appearance (light areas darker, dark areas lighter)

### Minimal Character Set

For simpler, cleaner output:

```bash
asciimia convert photo.jpg --chars " .:-@"
```

Output: Fewer characters = fewer shades = simpler appearance

### Extended Character Set

For more tonal gradations:

```bash
asciimia convert photo.jpg --chars " .:!|=+*#%@"
```

Output: More detailed shading with additional character variations

### Symbolic Character Set

Create unique visual effects:

```bash
asciimia convert photo.jpg --chars "░▒▓█"
```

Output: Unicode block characters instead of ASCII

---

## Color Output

### Basic Colored ASCII Art (xterm256)

Display colored ASCII art in the terminal:

```bash
asciimia convert photo.jpg --color
```

Output: Colored ASCII art using 256-color palette (default)

### High Compatibility (16 Colors)

For older terminals or better compatibility:

```bash
asciimia convert photo.jpg --color --color-depth 16
```

Output: ASCII art limited to 16 ANSI colors

### Modern Terminal (Truecolor)

For terminals supporting RGB color output:

```bash
asciimia convert photo.jpg --color --color-depth truecolor
```

Output: Full color ASCII art with true RGB colors

### Save Colored Output

Save colored ASCII art with ANSI codes to a file:

```bash
asciimia convert photo.jpg --color --color-depth xterm256 -o colored_art.txt
```

Note: The output file will contain ANSI escape codes and is best viewed with `cat`, `less`, or a text editor that supports ANSI colors.

### View Colored Output

```bash
cat colored_art.txt
less -R colored_art.txt
```

---

## Combined Options

### High-Detail Colored Output

Create detailed, vibrant ASCII art:

```bash
asciimia convert photo.jpg --width 150 --color --color-depth truecolor
```

### Save High-Detail Colored Output

```bash
asciimia convert photo.jpg --width 150 --color --color-depth truecolor -o detailed_colored.txt
```

### Custom Characters with Color

Use a custom character set with color:

```bash
asciimia convert photo.jpg --chars " .:-=+*#%@" --color --color-depth xterm256
```

### Narrow Width with Colors

Create a compact colored representation:

```bash
asciimia convert photo.jpg --width 50 --color
```

---

## Real-World Workflows

### Generate ASCII Art for Documentation

Create ASCII art for README or documentation:

```bash
asciimia convert logo.png --width 80 -o docs/logo_ascii.txt
```

Then include it in your markdown:

```markdown
## Logo

\`\`\`
[Contents of docs/logo_ascii.txt]
\`\`\`
```

### Create ASCII Art Wallpaper

For terminal emulator background or ASCII art collection:

```bash
asciimia convert wallpaper.jpg --width 200 --color --color-depth truecolor -o wallpaper_ascii.txt
```

### Process Screenshots

Convert screenshots to ASCII for quick sharing:

```bash
asciimia convert screenshot.png --width 100 -o screenshot_ascii.txt
cat screenshot_ascii.txt | pbcopy  # Copy to clipboard on macOS
```

### Create ASCII Art from Webcam Snapshots

Combine with other tools:

```bash
# First capture an image, then convert it
ffmpeg -f avfoundation -i ":0" -vframes 1 -s 640x480 capture.jpg
asciimia convert capture.jpg --width 80 --color
```

### Batch Convert with Metadata

Process multiple images and create an index:

```bash
#!/bin/bash
echo "ASCII Art Gallery" > index.txt
echo "================" >> index.txt

for img in images/*.jpg; do
  filename=$(basename "$img")
  echo "" >> index.txt
  echo "## $filename" >> index.txt
  asciimia convert "$img" --width 80 >> index.txt
done
```

---

## Format Support

### JPG/JPEG

```bash
asciimia convert photo.jpg
asciimia convert image.jpeg
```

### PNG

```bash
asciimia convert screenshot.png
```

### GIF

Converts the first frame:

```bash
asciimia convert animation.gif
```

### BMP

```bash
asciimia convert bitmap_image.bmp
```

### WebP

```bash
asciimia convert modern_image.webp
```

---

## Tips for Best Results

### 1. Image Quality

- **High contrast images** produce better ASCII art
- **Photos** work well; detailed artwork may be too complex
- **Line drawings** often look excellent in ASCII

### 2. Width Selection

- Start with `--width 100` (default)
- Adjust based on terminal width and preference
- Wider = more detail, narrower = simpler appearance

### 3. Character Set

- **Default** (`@%#*+=-:. `): Good for most images
- **Minimal** (` .-#`): Better for low-contrast images
- **Extended**: Better for high-contrast, detailed images

### 4. Color Depth

- **xterm256** (default): Works on most terminals, good color representation
- **16**: Maximum compatibility, limited colors
- **truecolor**: Best visual quality, requires modern terminal

### 5. File Size

- Images up to 10 MB are supported
- Larger images take longer to convert
- Consider resizing very large images first

### 6. Testing

Always preview output before saving:

```bash
# Preview in terminal
asciimia convert input.jpg --width 100

# If satisfied, save
asciimia convert input.jpg --width 100 -o output.txt
```

---

## Troubleshooting Examples

### Image Not Found

```bash
$ asciimia convert nonexistent.jpg
Error: Input file 'nonexistent.jpg' not found
```

**Solution:** Check the file path and ensure the file exists

### Unsupported Format

```bash
$ asciimia convert image.svg
Error: Unsupported format: .svg
```

**Solution:** Convert to a supported format (JPG, PNG, GIF, BMP, WEBP) first

### File Too Large

```bash
$ asciimia convert huge_image.jpg
Error: File too large: 15000000 bytes
```

**Solution:** Reduce image file size (maximum 10 MB)

### Width Out of Range

```bash
$ asciimia convert photo.jpg --width 500
```

**Note:** Width is automatically clamped to 20-200 range

---

## Integration Examples

### Integration with Other Tools

Display ASCII art in a pipeline:

```bash
asciimia convert photo.jpg --width 80 | lolcat  # Colorize with lolcat
```

### Convert and Email

```bash
asciimia convert photo.jpg -o ascii.txt
mail -s "ASCII Art" user@example.com < ascii.txt
```

### Web Service Integration

Create ASCII art from URLs:

```bash
# Download image then convert
curl -s "https://example.com/image.jpg" -o temp.jpg
asciimia convert temp.jpg -o result.txt
rm temp.jpg
```

---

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

---

## Performance Notes

Conversion time varies with:
- **Image size**: Larger images take longer
- **Output width**: Wider output requires more processing
- **Color mode**: Colored output is slightly slower
- **File format**: Some formats are faster to decode

Typical performance:
- Small images (< 1 MB): < 1 second
- Medium images (1-5 MB): 1-3 seconds
- Large images (5-10 MB): 3-10 seconds

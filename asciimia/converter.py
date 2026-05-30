"""Core ASCII conversion logic with security measures."""
from pathlib import Path
from PIL import Image

class ASCIIConverter:
    """Convert images to ASCII art with input validation."""

    ALLOWED_FORMATS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}
    MAX_FILE_SIZE = 10 * 1024 * 1024
    VALID_COLOR_DEPTHS = {'xterm256', '16', 'truecolor'}

    def __init__(self, width=100, chars='@%#*+=-:. ', color=False, color_depth='xterm256'):
        """Initialize converter with parameters."""
        self.width = max(20, min(width, 200))
        self.chars = chars if chars else '@%#*+=-:. '
        self.color = color
        self.color_depth = color_depth if color_depth in self.VALID_COLOR_DEPTHS else 'xterm256'

    def _validate_file(self, filepath):
        """Validate input file for security."""
        path = Path(filepath).resolve()

        if not path.exists():
            raise FileNotFoundError(f"File not found: {filepath}")

        if path.suffix.lower() not in self.ALLOWED_FORMATS:
            raise ValueError(f"Unsupported format: {path.suffix}")

        if path.stat().st_size > self.MAX_FILE_SIZE:
            raise ValueError(f"File too large: {path.stat().st_size} bytes")

        return path

    def _rgb_to_ansi_256(self, r, g, b):
        """Convert RGB to xterm256 color code."""
        if r == g == b:
            if r < 8:
                return 16
            if r > 248:
                return 231
            return round(((r - 8) / 247) * 24) + 232
        return 16 + (36 * round(r / 255 * 5)) + (6 * round(g / 255 * 5)) + round(b / 255 * 5)

    def _rgb_to_ansi_16(self, r, g, b):
        """Convert RGB to 16-color ANSI code."""
        colors = [
            (0, 0, 0), (128, 0, 0), (0, 128, 0), (128, 128, 0),
            (0, 0, 128), (128, 0, 128), (0, 128, 128), (192, 192, 192),
            (128, 128, 128), (255, 0, 0), (0, 255, 0), (255, 255, 0),
            (0, 0, 255), (255, 0, 255), (0, 255, 255), (255, 255, 255)
        ]
        min_dist = float('inf')
        closest = 0
        for i, (cr, cg, cb) in enumerate(colors):
            dist = (r - cr) ** 2 + (g - cg) ** 2 + (b - cb) ** 2
            if dist < min_dist:
                min_dist = dist
                closest = i
        return closest

    def _colorize_char(self, char, r, g, b):
        """Apply ANSI color codes to character."""
        if self.color_depth == 'truecolor':
            return f"\033[38;2;{r};{g};{b}m{char}\033[0m"
        elif self.color_depth == 'xterm256':
            color_code = self._rgb_to_ansi_256(r, g, b)
            return f"\033[38;5;{color_code}m{char}\033[0m"
        else:  # 16-color
            color_code = self._rgb_to_ansi_16(r, g, b)
            return f"\033[{30 + color_code}m{char}\033[0m"

    def convert(self, input_file):
        """Convert image to ASCII art."""
        filepath = self._validate_file(input_file)

        try:
            img = Image.open(filepath)

            aspect_ratio = img.height / img.width
            height = int(self.width * aspect_ratio * 0.55)
            img = img.resize((self.width, max(1, height)))

            if self.color:
                img_rgb = img.convert('RGB')
                img_gray = img.convert('L')
                pixels_rgb = list(img_rgb.getdata())
                pixels_gray = list(img_gray.getdata())

                ascii_art = ''
                char_count = len(self.chars)

                for i in range(len(pixels_gray)):
                    if i % self.width == 0:
                        ascii_art += '\n'

                    gray_value = pixels_gray[i]
                    char_index = int((gray_value / 255) * (char_count - 1))
                    char = self.chars[char_index]

                    r, g, b = pixels_rgb[i]
                    ascii_art += self._colorize_char(char, r, g, b)
            else:
                img = img.convert('L')
                pixels = img.getdata()
                ascii_art = ''
                char_count = len(self.chars)

                for i, pixel in enumerate(pixels):
                    if i % self.width == 0:
                        ascii_art += '\n'
                    char_index = int((pixel / 255) * (char_count - 1))
                    ascii_art += self.chars[char_index]

            return ascii_art.lstrip('\n')

        except Image.UnidentifiedImageError:
            raise ValueError("Cannot identify image format")
        except Exception as e:
            raise RuntimeError(f"Conversion failed: {str(e)}")

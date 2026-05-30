"""Core ASCII conversion logic with security measures."""
from pathlib import Path
from PIL import Image

class ASCIIConverter:
    """Convert images to ASCII art with input validation."""

    ALLOWED_FORMATS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}
    MAX_FILE_SIZE = 10 * 1024 * 1024

    def __init__(self, width=100, chars='@%#*+=-:. '):
        """Initialize converter with parameters."""
        self.width = max(20, min(width, 200))
        self.chars = chars if chars else '@%#*+=-:. '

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

    def convert(self, input_file):
        """Convert image to ASCII art."""
        filepath = self._validate_file(input_file)

        try:
            img = Image.open(filepath)
            img = img.convert('L')

            aspect_ratio = img.height / img.width
            height = int(self.width * aspect_ratio * 0.55)

            img = img.resize((self.width, max(1, height)))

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

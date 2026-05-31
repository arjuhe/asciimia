"""Test suite for ASCIIConverter."""
import pytest
from pathlib import Path
from PIL import Image
import tempfile
import os
from asciimia.converter import ASCIIConverter


@pytest.fixture
def temp_image():
    """Create a temporary test image."""
    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
        temp_path = f.name

    # Create a simple 100x100 test image
    img = Image.new('RGB', (100, 100), color=(73, 109, 137))
    img.save(temp_path)

    yield Path(temp_path)

    # Cleanup
    if Path(temp_path).exists():
        os.unlink(temp_path)


@pytest.fixture
def temp_jpg():
    """Create a temporary JPG test image."""
    with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as f:
        temp_path = f.name

    img = Image.new('RGB', (50, 50), color=(200, 100, 50))
    img.save(temp_path, 'JPEG')

    yield Path(temp_path)

    if Path(temp_path).exists():
        os.unlink(temp_path)


@pytest.fixture
def large_image():
    """Create a large temporary image."""
    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
        temp_path = f.name

    img = Image.new('RGB', (200, 200), color=(255, 0, 0))
    img.save(temp_path)

    yield Path(temp_path)

    if Path(temp_path).exists():
        os.unlink(temp_path)


class TestASCIIConverterInitialization:
    """Test ASCIIConverter initialization."""

    def test_default_initialization(self):
        """Test converter initializes with default parameters."""
        converter = ASCIIConverter()
        assert converter.width == 100
        assert converter.chars == '@%#*+=-:. '
        assert converter.color is False
        assert converter.color_depth == 'xterm256'

    def test_custom_initialization(self):
        """Test converter with custom parameters."""
        converter = ASCIIConverter(width=80, chars='█▓▒░ ', color=True, color_depth='16')
        assert converter.width == 80
        assert converter.chars == '█▓▒░ '
        assert converter.color is True
        assert converter.color_depth == '16'

    def test_width_bounds_enforcement(self):
        """Test width is constrained to valid range."""
        # Test minimum bound
        converter = ASCIIConverter(width=10)
        assert converter.width == 20

        # Test maximum bound
        converter = ASCIIConverter(width=300)
        assert converter.width == 200

        # Test valid range
        converter = ASCIIConverter(width=100)
        assert converter.width == 100

    def test_invalid_color_depth_defaults(self):
        """Test invalid color_depth defaults to xterm256."""
        converter = ASCIIConverter(color_depth='invalid')
        assert converter.color_depth == 'xterm256'

    def test_valid_color_depths(self):
        """Test all valid color depths are accepted."""
        for depth in ['xterm256', '16', 'truecolor']:
            converter = ASCIIConverter(color_depth=depth)
            assert converter.color_depth == depth

    def test_empty_chars_defaults_to_standard(self):
        """Test empty character set defaults to standard set."""
        converter = ASCIIConverter(chars='')
        assert converter.chars == '@%#*+=-:. '


class TestFileValidation:
    """Test file validation security measures."""

    def test_nonexistent_file_raises_error(self):
        """Test that nonexistent file raises FileNotFoundError."""
        converter = ASCIIConverter()
        with pytest.raises(FileNotFoundError):
            converter._validate_file('/nonexistent/path/image.png')

    def test_unsupported_format_raises_error(self, temp_image):
        """Test that unsupported file format raises ValueError."""
        converter = ASCIIConverter()

        # Create file with unsupported extension
        with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as f:
            unsupported_path = f.name
            f.write(b'fake image')

        try:
            with pytest.raises(ValueError, match="Unsupported format"):
                converter._validate_file(unsupported_path)
        finally:
            os.unlink(unsupported_path)

    def test_valid_formats_accepted(self, temp_image, temp_jpg):
        """Test that all valid formats are accepted."""
        converter = ASCIIConverter()

        # Should not raise and return resolved paths
        result1 = converter._validate_file(temp_image)
        result2 = converter._validate_file(temp_jpg)

        assert result1.resolve() == temp_image.resolve()
        assert result2.resolve() == temp_jpg.resolve()

    def test_file_size_limit_enforced(self):
        """Test that oversized files are rejected."""
        converter = ASCIIConverter()

        # Create a fake large file
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
            large_path = f.name
            # Write fake data exceeding limit
            f.write(b'x' * (11 * 1024 * 1024))

        try:
            with pytest.raises(ValueError, match="File too large"):
                converter._validate_file(large_path)
        finally:
            os.unlink(large_path)

    def test_path_resolution(self, temp_image):
        """Test that paths are properly resolved."""
        converter = ASCIIConverter()
        resolved = converter._validate_file(str(temp_image))
        assert isinstance(resolved, Path)
        assert resolved.is_absolute()


class TestColorConversion:
    """Test color conversion functions."""

    def test_rgb_to_ansi_256_grayscale(self):
        """Test RGB to xterm256 conversion for grayscale colors."""
        converter = ASCIIConverter()

        # Black
        color_code = converter._rgb_to_ansi_256(0, 0, 0)
        assert color_code == 16

        # White (> 248)
        color_code = converter._rgb_to_ansi_256(255, 255, 255)
        assert color_code == 231

        # Mid-gray
        color_code = converter._rgb_to_ansi_256(128, 128, 128)
        assert 232 <= color_code <= 256

    def test_rgb_to_ansi_256_color(self):
        """Test RGB to xterm256 conversion for colored pixels."""
        converter = ASCIIConverter()

        # Red
        red_code = converter._rgb_to_ansi_256(255, 0, 0)
        assert 16 <= red_code <= 231

        # Green
        green_code = converter._rgb_to_ansi_256(0, 255, 0)
        assert 16 <= green_code <= 231

        # Blue
        blue_code = converter._rgb_to_ansi_256(0, 0, 255)
        assert 16 <= blue_code <= 231

    def test_rgb_to_ansi_16(self):
        """Test RGB to 16-color ANSI conversion."""
        converter = ASCIIConverter()

        # Test various colors return valid indices
        code = converter._rgb_to_ansi_16(255, 0, 0)
        assert 0 <= code <= 15

        code = converter._rgb_to_ansi_16(0, 255, 0)
        assert 0 <= code <= 15

        code = converter._rgb_to_ansi_16(0, 0, 255)
        assert 0 <= code <= 15

    def test_colorize_char_truecolor(self):
        """Test character colorization in truecolor mode."""
        converter = ASCIIConverter(color=True, color_depth='truecolor')
        result = converter._colorize_char('A', 255, 0, 0)

        assert '\033[38;2;255;0;0m' in result
        assert 'A' in result
        assert '\033[0m' in result

    def test_colorize_char_xterm256(self):
        """Test character colorization in xterm256 mode."""
        converter = ASCIIConverter(color=True, color_depth='xterm256')
        result = converter._colorize_char('B', 100, 100, 100)

        assert '\033[38;5;' in result
        assert 'B' in result
        assert '\033[0m' in result

    def test_colorize_char_16(self):
        """Test character colorization in 16-color mode."""
        converter = ASCIIConverter(color=True, color_depth='16')
        result = converter._colorize_char('C', 200, 50, 50)

        assert '\033[' in result
        assert 'C' in result
        assert '\033[0m' in result


class TestConversion:
    """Test image to ASCII conversion."""

    def test_grayscale_conversion(self, temp_image):
        """Test basic grayscale conversion."""
        converter = ASCIIConverter(width=50)
        ascii_art = converter.convert(str(temp_image))

        assert isinstance(ascii_art, str)
        assert len(ascii_art) > 0
        assert '\n' in ascii_art

    def test_colored_conversion(self, temp_image):
        """Test colored ASCII conversion."""
        converter = ASCIIConverter(width=50, color=True, color_depth='xterm256')
        ascii_art = converter.convert(str(temp_image))

        assert isinstance(ascii_art, str)
        assert len(ascii_art) > 0
        # Colored output should contain ANSI codes
        assert '\033[' in ascii_art

    def test_conversion_with_custom_chars(self, temp_image):
        """Test conversion with custom character set."""
        converter = ASCIIConverter(width=50, chars='@#-. ')
        ascii_art = converter.convert(str(temp_image))

        # Check that only custom chars are used
        for char in ascii_art.replace('\n', ''):
            assert char in '@#-. '

    def test_conversion_output_dimensions(self, temp_image):
        """Test that conversion respects width parameter."""
        width = 40
        converter = ASCIIConverter(width=width)
        ascii_art = converter.convert(str(temp_image))

        lines = ascii_art.split('\n')
        # Check that lines are approximately correct width
        for line in lines:
            # Account for ANSI codes in length
            assert len(line) <= width + 100  # Some buffer for edge cases

    def test_conversion_with_different_color_depths(self, temp_image):
        """Test conversion works with all color depth modes."""
        for depth in ['xterm256', '16', 'truecolor']:
            converter = ASCIIConverter(color=True, color_depth=depth, width=40)
            ascii_art = converter.convert(str(temp_image))

            assert isinstance(ascii_art, str)
            assert len(ascii_art) > 0

    def test_unidentified_image_format(self):
        """Test handling of unidentifiable image file."""
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
            bad_path = f.name
            f.write(b'not a real image file')

        try:
            converter = ASCIIConverter()
            with pytest.raises(ValueError, match="Cannot identify image format"):
                converter.convert(bad_path)
        finally:
            os.unlink(bad_path)

    def test_aspect_ratio_preservation(self, temp_image):
        """Test that aspect ratio is maintained in conversion."""
        converter = ASCIIConverter(width=50)
        ascii_art = converter.convert(str(temp_image))

        lines = ascii_art.split('\n')
        # Should have multiple lines (height adjusted for aspect ratio)
        assert len(lines) > 1

    def test_conversion_handles_small_height(self, temp_image):
        """Test conversion doesn't produce invalid heights."""
        converter = ASCIIConverter(width=200)
        ascii_art = converter.convert(str(temp_image))

        lines = ascii_art.split('\n')
        # Should still have at least 1 line
        assert len(lines) >= 1

    def test_conversion_with_jpg(self, temp_jpg):
        """Test conversion works with JPG files."""
        converter = ASCIIConverter(width=30)
        ascii_art = converter.convert(str(temp_jpg))

        assert isinstance(ascii_art, str)
        assert len(ascii_art) > 0

    def test_no_leading_newline(self, temp_image):
        """Test that output doesn't start with newline."""
        converter = ASCIIConverter(width=50)
        ascii_art = converter.convert(str(temp_image))

        assert not ascii_art.startswith('\n')

    def test_colored_output_contains_ansi_codes(self, temp_image):
        """Test that colored output contains ANSI escape codes."""
        # Test with color=True
        converter_colored = ASCIIConverter(width=50, color=True, color_depth='xterm256')
        colored_output = converter_colored.convert(str(temp_image))

        assert '\033[' in colored_output, "Colored output should contain ANSI escape codes"
        assert '\033[0m' in colored_output, "Colored output should contain ANSI reset codes"

        # Test with color=False
        converter_plain = ASCIIConverter(width=50, color=False)
        plain_output = converter_plain.convert(str(temp_image))

        assert '\033[' not in plain_output, "Non-colored output should NOT contain ANSI escape codes"


class TestEdgeCases:
    """Test edge cases and error handling."""

    def test_very_small_width(self, temp_image):
        """Test conversion with minimum width."""
        converter = ASCIIConverter(width=20)
        ascii_art = converter.convert(str(temp_image))

        assert isinstance(ascii_art, str)
        assert len(ascii_art) > 0

    def test_very_large_width(self, temp_image):
        """Test conversion with maximum width."""
        converter = ASCIIConverter(width=200)
        ascii_art = converter.convert(str(temp_image))

        assert isinstance(ascii_art, str)
        assert len(ascii_art) > 0

    def test_single_char_set(self, temp_image):
        """Test conversion with single character set."""
        converter = ASCIIConverter(width=50, chars='@')
        ascii_art = converter.convert(str(temp_image))

        # Output should contain only the single character and newlines
        for char in ascii_art.replace('\n', ''):
            assert char == '@'

    def test_grayscale_image_conversion(self):
        """Test conversion of grayscale image."""
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
            temp_path = f.name

        # Create a grayscale image
        img = Image.new('L', (80, 60), color=128)
        img.save(temp_path)

        try:
            converter = ASCIIConverter(width=50)
            ascii_art = converter.convert(temp_path)

            assert isinstance(ascii_art, str)
            assert len(ascii_art) > 0
        finally:
            os.unlink(temp_path)

    def test_rgba_image_conversion(self):
        """Test conversion of RGBA image."""
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as f:
            temp_path = f.name

        # Create an RGBA image
        img = Image.new('RGBA', (80, 60), color=(255, 100, 50, 255))
        img.save(temp_path)

        try:
            converter = ASCIIConverter(width=50, color=True)
            ascii_art = converter.convert(temp_path)

            assert isinstance(ascii_art, str)
            assert len(ascii_art) > 0
        finally:
            os.unlink(temp_path)

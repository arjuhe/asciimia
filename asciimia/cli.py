"""Command-line interface for ASCII converter."""
import sys
import click
from pathlib import Path
from .converter import ASCIIConverter

@click.group()
def cli():
    """asciimia: CLI-based ASCII converter."""
    pass

@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output', '-o', type=click.Path(), help='Output file path')
@click.option('--width', '-w', type=int, default=100, help='Output width in characters')
@click.option('--chars', '-c', default='@%#*+=-:. ', help='Character set for ASCII art')
def convert(input_file, output, width, chars):
    """Convert an image to ASCII art."""
    try:
        input_path = Path(input_file).resolve()

        if not input_path.exists():
            click.echo(f"Error: Input file '{input_file}' not found", err=True)
            sys.exit(1)

        converter = ASCIIConverter(width=width, chars=chars)
        ascii_art = converter.convert(input_path)

        if output:
            output_path = Path(output).resolve()
            output_path.write_text(ascii_art)
            click.echo(f"Converted to: {output_path}")
        else:
            click.echo(ascii_art)

    except Exception as e:
        click.echo(f"Error: {str(e)}", err=True)
        sys.exit(1)

def main():
    """Entry point for CLI."""
    cli()

if __name__ == '__main__':
    main()

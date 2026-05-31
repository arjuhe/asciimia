"""Command-line interface for ASCII converter."""
import sys
import os
import click
from pathlib import Path
from .converter import ASCIIConverter
from . import __version__

HELP_EPILOG = """
Default color palette (dark to light):
  @  %  #  *  +  =  -  :  .  (space)

Color depth modes:
  • xterm256:  256 colors (default, widely supported)
  • 16:        16 ANSI colors (maximum compatibility)
  • truecolor: 24-bit RGB (modern terminals)
"""

@click.group(
    context_settings={'help_option_names': ['-h', '--help']},
    epilog=HELP_EPILOG
)
@click.version_option(
    version=__version__,
    prog_name='asciimia',
    message='%(prog)s version %(version)s',
    help='Show version number and exit'
)
def cli():
    """asciimia: CLI-based ASCII converter."""
    pass

@cli.command()
@click.option('--shell', type=click.Choice(['bash', 'zsh', 'fish'], case_sensitive=False),
              default='bash',
              help='Shell type for completion script (default: bash)')
def completion(shell):
    """Install shell completion for asciimia.

    \b
    This generates and installs the completion script to the appropriate location:
    - bash: ~/.bash_completion.d/asciimia
    - zsh: ~/.zsh/completion/_asciimia
    - fish: ~/.config/fish/completions/asciimia.fish

    \b
    Examples:
      asciimia completion              # Install bash completion
      asciimia completion --shell zsh  # Install zsh completion
    """
    shell = shell.lower()

    # Generate completion script
    if shell == 'bash':
        completion_dir = Path.home() / '.bash_completion.d'
        completion_file = completion_dir / 'asciimia'
        completion_script = '''# asciimia bash completion
_asciimia_completion() {
    local IFS=$'\\n'
    COMPREPLY=( $( env COMP_WORDS="${COMP_WORDS[*]}" \\
                   COMP_CWORD=$COMP_CWORD \\
                   _ASCIIMIA_COMPLETE=complete $1 ) )
    return 0
}

complete -F _asciimia_completion -o default asciimia
'''
        source_line = '\n# asciimia completion\n[ -f ~/.bash_completion.d/asciimia ] && source ~/.bash_completion.d/asciimia\n'
        bashrc = Path.home() / '.bashrc'

    elif shell == 'zsh':
        completion_dir = Path.home() / '.zsh' / 'completion'
        completion_file = completion_dir / '_asciimia'
        completion_script = '''#compdef asciimia

_asciimia_completion() {
    eval $(env COMMANDLINE="${words[1,$CURRENT]}" _ASCIIMIA_COMPLETE=complete-zsh asciimia)
}

if [[ "$(basename -- ${(%):-%x})" != "_asciimia" ]]; then
    compdef _asciimia_completion asciimia
fi
'''
        source_line = '\n# asciimia completion\nfpath=(~/.zsh/completion $fpath)\nautoload -Uz compinit && compinit\n'
        bashrc = Path.home() / '.zshrc'

    elif shell == 'fish':
        completion_dir = Path.home() / '.config' / 'fish' / 'completions'
        completion_file = completion_dir / 'asciimia.fish'
        completion_script = '''function __fish_asciimia_complete
    set -lx COMP_WORDS (commandline -opc) (commandline -ct)
    set -lx COMP_CWORD (math (count $COMP_WORDS) - 1)
    set -lx _ASCIIMIA_COMPLETE complete-fish
    asciimia
end

complete -f -c asciimia -a "(__fish_asciimia_complete)"
'''
        source_line = ''
        bashrc = None

    try:
        # Create completion directory
        completion_dir.mkdir(parents=True, exist_ok=True)

        # Write completion file
        completion_file.write_text(completion_script)
        click.echo(f"✓ Installed {shell} completion to: {completion_file}")

        # Add source line to shell rc file (bash/zsh only)
        if bashrc and bashrc.exists():
            bashrc_content = bashrc.read_text()
            if 'asciimia completion' not in bashrc_content:
                with bashrc.open('a') as f:
                    f.write(source_line)
                click.echo(f"✓ Added source line to: {bashrc}")
                click.echo(f"\nRun 'source {bashrc}' or restart your shell to enable completion.")
            else:
                click.echo(f"✓ Source line already in {bashrc}")
                click.echo(f"\nCompletion is ready. Restart your shell if needed.")
        elif bashrc and not bashrc.exists():
            click.echo(f"\n⚠ {bashrc} not found. Add this to your shell config:")
            click.echo(source_line)
        else:
            click.echo(f"\nCompletion installed. Restart your shell to enable it.")

    except Exception as e:
        click.echo(f"Error installing completion: {str(e)}", err=True)
        sys.exit(1)

@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output', '-o', type=click.Path(),
              help='Save ASCII art to file instead of printing to terminal')
@click.option('--width', '-w', type=int, default=100,
              help='Output width in characters (range: 20-200, default: 100)')
@click.option('--chars', '-C', default='@%#*+=-:. ',
              help='Character set for ASCII art, from dark to light (default: "@%#*+=-:. ")')
@click.option('--color', '-c', is_flag=True,
              help='Enable colored ASCII output using ANSI escape codes')
@click.option('--color-depth', '-D', type=click.Choice(['xterm256', '16', 'truecolor'], case_sensitive=False),
              default='xterm256',
              help='Color depth for colored output (default: xterm256)')
def convert(input_file, output, width, chars, color, color_depth):
    """Convert an image to ASCII art.

    \b
    Supported formats:
      - JPG/JPEG
      - PNG
      - GIF
      - BMP
      - WEBP

    \b
    Examples:
      asciimia convert photo.jpg
      asciimia convert photo.png --width 80 --output result.txt
      asciimia convert image.gif --chars " .:-=+*#%@"
      asciimia convert photo.jpg --color --color-depth xterm256
      asciimia convert image.png --color --color-depth truecolor --output colored.txt
    """
    try:
        input_path = Path(input_file).resolve()

        if not input_path.exists():
            click.echo(f"Error: Input file '{input_file}' not found", err=True)
            sys.exit(1)

        converter = ASCIIConverter(width=width, chars=chars, color=color, color_depth=color_depth)
        ascii_art = converter.convert(input_path)

        if output:
            output_path = Path(output).resolve()
            output_path.write_text(ascii_art)
            click.echo(f"Converted to: {output_path}")
        else:
            # Use print() for colored output to preserve ANSI codes
            if color:
                print(ascii_art)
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

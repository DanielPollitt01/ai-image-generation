import click
import logging
import sys
from pathlib import Path
from typing import Optional

# Ensure src is in path
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.cli.commands import generate, validate, list_resources

@click.group()
@click.option('--debug/--no-debug', default=False, help='Enable debug logging')
def cli(debug):
    """AI Image Generation System - Consistent Visual Styles"""
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(level=level, format='%(levelname)s: %(message)s')

cli.add_command(generate.generate)
cli.add_command(validate.validate_cmd, name='validate')
cli.add_command(list_resources.list_cmd, name='list')

if __name__ == '__main__':
    cli()

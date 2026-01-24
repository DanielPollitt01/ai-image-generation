import click
from pathlib import Path

@click.command()
@click.option('--styles', is_flag=True, help='List available style guides')
@click.option('--characters', is_flag=True, help='List available character profiles')
@click.option('--scenes', is_flag=True, help='List available scene templates')
def list_cmd(styles, characters, scenes):
    """List available resources in the system"""
    # If no flags provided, show all
    show_all = not (styles or characters or scenes)
    
    base_path = Path('ai_image_system')
    
    if styles or show_all:
        _list_dir(base_path / 'style_guides', "Style Guides")
        
    if characters or show_all:
        _list_dir(base_path / 'character_profiles', "Character Profiles")
        
    if scenes or show_all:
        _list_dir(base_path / 'scene_templates', "Scene Templates")

def _list_dir(path: Path, title: str):
    click.secho(f"\n{title}:", bold=True, underline=True)
    if not path.exists():
        click.echo("  Directory not found.")
        return
        
    files = list(path.glob('*.json'))
    if not files:
        click.echo("  No templates found.")
    else:
        for f in sorted(files):
            if 'template' not in f.name:
                click.echo(f"  - {f.stem}")
            else:
                click.secho(f"  - {f.stem} (Template)", dim=True)

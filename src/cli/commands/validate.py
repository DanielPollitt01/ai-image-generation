import click
from pathlib import Path
from src.core.validation import create_validator

@click.command()
@click.option('--type', 'resource_type', type=click.Choice(['style_guide', 'character', 'all']), default='all', help='Type of resource to validate')
@click.option('--file', 'file_path', type=click.Path(exists=True), help='Specific file to validate')
def validate_cmd(resource_type, file_path):
    """Validate style guides and character profiles"""
    validator = create_validator()
    
    if file_path:
        # Validate single file
        path = Path(file_path)
        schema_name = "style_guide_schema" if "style" in path.name.lower() else "character_profile_schema"
        click.echo(f"Validating {path.name} against {schema_name}...")
        is_valid, errors = validator.validate_file(path, schema_name)
        
        if is_valid:
            click.secho(f"✅ {path.name} is valid!", fg='green')
        else:
            click.secho(f"❌ {path.name} is invalid:", fg='red')
            for error in errors:
                click.echo(f"  - {error}")
    else:
        # Validate directory
        results = {}
        if resource_type in ['style_guide', 'all']:
            click.echo("Validating style guides...")
            results.update(validator.validate_directory('ai_image_system/style_guides', schema_mapping={'*': 'style_guide_schema'}))
        
        if resource_type in ['character', 'all']:
            click.echo("Validating character profiles...")
            results.update(validator.validate_directory('ai_image_system/character_profiles', schema_mapping={'*': 'character_profile_schema'}))
            
        success_count = sum(1 for v, e in results.values() if v)
        fail_count = len(results) - success_count
        
        for path_str, (is_valid, errors) in results.items():
            name = Path(path_str).name
            if is_valid:
                click.secho(f"  ✅ {name}", fg='green')
            else:
                click.secho(f"  ❌ {name}", fg='red')
                for error in errors:
                    click.echo(f"    - {error}")
                    
        click.echo("-" * 20)
        click.echo(f"Summary: {success_count} passed, {fail_count} failed")

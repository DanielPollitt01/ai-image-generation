import click
import json
import logging
from pathlib import Path
from src.api.openai_client import create_generator
from src.core.validation import create_validator

logger = logging.getLogger(__name__)

@click.command()
@click.option('--style', required=True, help='Name of the style guide (e.g. tech_professional)')
@click.option('--character', help='Name of the character profile (e.g. alex_chen)')
@click.option('--scene', help='Custom scene description or template name')
@click.option('--output', default='ai_image_system/generated_examples', help='Output directory for generated images')
@click.option('--name', default='generated', help='Filename prefix for saved images')
@click.option('--seed', type=int, help='Random seed for reproducible results')
def generate(style, character, scene, output, name, seed):
    """Generate an image using a style guide and character profile"""
    
    # 1. Resolve paths
    base_path = Path('ai_image_system')
    style_path = base_path / 'style_guides' / f"{style}.json"
    char_path = base_path / 'character_profiles' / f"{character}.json" if character else None
    
    # 2. Validate existence
    if not style_path.exists():
        click.secho(f"Error: Style guide '{style}' not found at {style_path}", fg='red')
        return
        
    # 3. Load and validate data
    validator = create_validator()
    
    with open(style_path, 'r') as f:
        style_data = json.load(f)
    is_valid, errors = validator.validate_data(style_data, "style_guide_schema")
    if not is_valid:
        click.secho(f"Error: Style guide '{style}' is invalid:", fg='red')
        for e in errors: click.echo(f"  - {e}")
        return

    char_data = None
    if char_path:
        if not char_path.exists():
            click.secho(f"Error: Character profile '{character}' not found at {char_path}", fg='red')
            return
        with open(char_path, 'r') as f:
            char_data = json.load(f)
        is_valid, errors = validator.validate_data(char_data, "character_profile_schema")
        if not is_valid:
            click.secho(f"Error: Character profile '{character}' is invalid:", fg='red')
            for e in errors: click.echo(f"  - {e}")
            return

    # 4. Initialize Generator
    try:
        generator = create_generator()
    except ValueError as e:
        click.secho(f"Error: {e}", fg='red')
        return

    # 5. Generate
    click.echo(f"Generating image with style '{style}'" + (f" and character '{character}'" if character else "") + "...")
    
    try:
        response = generator.generate_from_style_guide(
            style_guide=style_data,
            character=char_data,
            custom_prompt=scene,
            seed=seed
        )
        
        click.secho(f"✅ Generation successful!", fg='green')
        if response.revised_prompt:
            click.echo(f"Revised prompt: {response.revised_prompt}")
            
        # 6. Save images
        saved_files = generator.save_images(response, output, name)
        for f in saved_files:
            click.echo(f"Saved: {f}")
            
    except Exception as e:
        click.secho(f"Error during generation: {e}", fg='red')

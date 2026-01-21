# AI Image Generation - Consistent Visual Style System

A Python-based system for generating AI images with consistent visual styles using structured JSON prompting and GPT-Image-1.5.

## Features

- **Style Management**: JSON-based style guides for consistent visual identity
- **Character Consistency**: Maintain character appearance across multiple scenes
- **Template System**: Reusable scene and composition templates
- **JSON Validation**: Schema validation for all style guides and profiles
- **CLI Interface**: Command-line tools for easy interaction
- **GPT-Image-1.5 Integration**: Uses OpenAI's latest image generation model

## Project Structure

```
ai_image_system/
├── style_guides/          # Style guide definitions
├── character_profiles/    # Character consistency profiles
├── scene_templates/       # Scene composition templates
├── generated_examples/    # Generated image examples
├── testing/              # Test files and validation
└── schemas/              # JSON schemas for validation

src/
├── cli/                  # Command-line interface
├── core/                 # Core functionality
├── models/               # Data models
├── api/                  # API integrations
└── utils/                # Utility functions
```

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

1. Set up your OpenAI API key:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

2. Generate an image using a style guide:
```bash
python -m ai_image_system.cli.main generate --style tech_professional --character alex_chen --scene "office meeting"
```

## Usage

### CLI Commands

- `generate` - Generate images with specific styles and characters
- `validate` - Validate JSON style guides against schemas
- `list` - List available styles, characters, and templates
- `create` - Create new style guides or character profiles

### Example Commands

```bash
# Generate a professional headshot
ai-image generate --style tech_professional --character alex_chen --template professional_headshot

# Generate multiple variations
ai-image batch --style tech_professional --character alex_chen --scene "cafe meeting" --variations 5

# Validate a style guide
ai-image validate --type style_guide --file my_style.json

# List all available resources
ai-image list --all
```

## Configuration

The system uses JSON files for configuration:

- Style guides define visual identity, colors, lighting, etc.
- Character profiles ensure consistent character appearance
- Scene templates provide reusable composition setups

## Development

This project follows Daniel Miessler's PAI (Personal AI Infrastructure) principles:

- **System Over Intelligence** - Structured approaches over creative randomness
- **Solve Once, Reuse Forever** - Templates become permanent knowledge
- **Context Management** - Move knowledge to the right place at the right time
- **Deterministic Output** - Structured approaches beat random creativity

## License

MIT License
# AGENTS.md - AI Image Generation System

This file provides guidance for agentic coding agents working with this AI image generation codebase.

## Development Commands

### Installation and Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Set up OpenAI API key (required for image generation)
export OPENAI_API_KEY="your-api-key-here"
```

### Testing and Validation
```bash
# Run validation tests for style guides
python -c "
from src.core.validation import create_validator
validator = create_validator()
valid, errors = validator.validate_style_guide('ai_image_system/style_guides/tech_professional.json')
print(f'Style guide validation: {\"✅ PASS\" if valid else \"❌ FAIL\"}')
if errors:
    for error in errors: print(f'  Error: {error}')
"

# Validate character profiles
python -c "
from src.core.validation import create_validator
validator = create_validator()
valid, errors = validator.validate_character_profile('ai_image_system/character_profiles/alex_chen.json')
print(f'Character validation: {\"✅ PASS\" if valid else \"❌ FAIL\"}')
if errors:
    for error in errors: print(f'  Error: {error}')
"

# Test API integration (requires API key)
python -c "
from src.api.openai_client import create_generator, ImageGenerationRequest
generator = create_generator()
request = ImageGenerationRequest(prompt='Professional headshot', model='gpt-image-1.5')
response = generator.generate_image(request)
print(f'Generated {len(response.images)} images')
"
```

### Running Single Components
```bash
# Validate specific file
python -c "from src.core.validation import validate_style_guide_file; print(validate_style_guide_file('path/to/file.json'))"

# Test style guide integration
python -c "
import json
from src.api.openai_client import create_generator
with open('ai_image_system/style_guides/tech_professional.json') as f:
    style = json.load(f)
generator = create_generator()
response = generator.generate_from_style_guide(style_guide=style)
print(f'Generated images: {len(response.images)}')
"
```

## Code Style Guidelines

### Python Code Standards

#### Imports and Dependencies
- Import standard library modules first: `import os`, `import json`
- Import third-party libraries next: `import openai`, `from jsonschema import validate`
- Import local modules last: `from src.models import StyleGuide`, `from src.core.validation import SchemaValidator`
- Use absolute imports for all local modules: `from src.api.openai_client import create_generator`
- Group imports by type with blank lines between sections

#### Type Hints and Data Validation
- Use Pydantic models for all data structures: `class StyleGuide(BaseModel)`
- Define strict enums for constrained values: `class GenderEnum(str, Enum): MALE = "male"`
- Use proper type annotations: `def validate_file(self, file_path: str, schema_name: str) -> tuple[bool, List[str]]`
- Leverage Pydantic Field validators: `reference_strength: float = Field(ge=0.0, le=1.0)`

#### Naming Conventions
- **Classes**: PascalCase (e.g., `SchemaValidator`, `StyleGuide`, `OpenAIImageGenerator`)
- **Functions/Methods**: snake_case (e.g., `validate_file`, `generate_from_style_guide`)
- **Variables**: snake_case (e.g., `style_guide`, `character_profile`, `error_messages`)
- **Constants**: UPPER_SNAKE_CASE (e.g., `DEFAULT_MODEL`, `MAX_RETRIES`)
- **Private methods**: prefix with underscore (e.g., `_load_schemas`, `_build_structured_prompt`)

#### Error Handling Patterns
- Use specific exception types: `except ValidationError as e`, `except json.JSONDecodeError as e`
- Log errors with context: `logger.error(f"Validation failed for {file_path}: {error_msg}")`
- Return error tuples from validation: `return False, [error_msg]`
- Raise descriptive exceptions for API errors: `raise Exception(f"Failed to generate image: {e}")`

#### JSON Schema and Validation
- Use jsonschema Draft7 for validation: `validate(instance=data, schema=schema)`
- Structure schemas with required fields clearly marked: `"required": ["visual_identity", "technical_settings", "metadata"]`
- Use proper enum constraints: `"enum": ["male", "female", "non_binary"]`
- Include descriptive schema descriptions for clarity

#### API Integration Patterns
- Use dataclasses for request/response objects: `@dataclass class ImageGenerationRequest`
- Handle API keys securely via environment variables: `os.getenv('OPENAI_API_KEY')`
- Implement factory functions for complex objects: `def create_generator() -> OpenAIImageGenerator`
- Log API calls without exposing sensitive data: `logger.info(f"Generating image with prompt: {request.prompt[:100]}...")`

### File Organization Standards

#### Directory Structure
```
src/
├── cli/                  # Command-line interface modules
├── core/                 # Core business logic and validation
├── models/               # Pydantic data models
├── api/                  # External API integrations
└── utils/                # Utility functions and helpers

ai_image_system/
├── style_guides/         # JSON style guide definitions
├── character_profiles/    # Character consistency profiles
├── scene_templates/      # Scene composition templates
├── schemas/              # JSON schemas for validation
└── generated_examples/   # Output examples
```

#### JSON File Standards
- Use 2-space indentation for JSON files
- Include required metadata fields: `created_date`, `version`, `author`
- Follow schema validation strictly - all files must validate
- Use descriptive hex color codes with validation pattern: `"^#[0-9A-Fa-f]{6}$"`

### Development Patterns

#### Logging Standards
- Use module-level loggers: `logger = logging.getLogger(__name__)`
- Log at appropriate levels: `logger.info()`, `logger.error()`, `logger.warning()`
- Include context in log messages but avoid sensitive data
- Log successful operations for audit trails

#### Configuration Management
- Store configuration in JSON files under `ai_image_system/`
- Use environment variables for secrets: `OPENAI_API_KEY`
- Validate all configuration files against schemas on startup
- Use factory functions for creating configured objects

#### Testing Approach
- Focus on integration tests for API functionality
- Validate all JSON files against schemas
- Test error paths and edge cases thoroughly
- Use descriptive test assertions with clear error messages

## Important Notes

- **API Key Required**: OpenAI API key must be set in environment for image generation
- **Schema Validation**: All JSON files must validate against their respective schemas
- **Python Version**: Use modern Python features (3.8+) - type hints, f-strings, dataclasses
- **Security**: Never commit API keys or sensitive configuration to repository
- **Dependencies**: All external dependencies are listed in requirements.txt

## Common Workflows

### Adding New Style Guides
1. Copy template: `cp ai_image_system/style_guides/style_guide_template.json my_style.json`
2. Edit with specific visual identity, colors, lighting, etc.
3. Validate: `from src.core.validation import validate_style_guide_file`
4. Test generation: Use `generate_from_style_guide()` method

### Adding New Character Profiles
1. Copy template: `cp ai_image_system/character_profiles/character_template.json my_character.json`
2. Define physical traits, clothing style, personality
3. Validate: `from src.core.validation import validate_character_file`
4. Test with style guide integration

### Debugging API Issues
1. Check API key: `echo $OPENAI_API_KEY`
2. Validate network connectivity
3. Check OpenAI account balance and limits
4. Review logs for detailed error messages
5. Test with simple prompts first
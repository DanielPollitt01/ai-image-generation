# AGENTS.md - AI Image Generation System

This file provides critical guidance for agentic coding agents working with this codebase. Adhere to these standards to ensure consistency and quality across the AI image generation ecosystem.

## Development Commands

### Installation and Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Set up OpenAI API key (required for image generation)
export OPENAI_API_KEY="your-api-key-here"
```

### Build and Linting
This project is a pure Python application without an explicit build step.
- **Linting**: No linter is currently configured in `requirements.txt`, but **Ruff** is the recommended standard.
- **Formatting**: Adhere to PEP 8 standards. Use 4 spaces for Python indentation and 2 spaces for JSON.

### Testing and Validation
Testing is primarily driven by validation scripts and component-level checks.

**Run All Validations (Styles & Characters):**
```bash
python -c "from src.core.validation import create_validator; v = create_validator(); \
print('Styles:', v.validate_directory('ai_image_system/style_guides', schema_mapping={'*': 'style_guide_schema'})); \
print('Characters:', v.validate_directory('ai_image_system/character_profiles', schema_mapping={'*': 'character_profile_schema'}))"
```

**Validate a Single Component:**
```bash
# Test a specific style guide
python -c "from src.core.validation import validate_style_guide_file; \
print(validate_style_guide_file('ai_image_system/style_guides/tech_professional.json'))"
```

**Test API Integration:**
```bash
# Requires active API key. Generates a basic headshot and saves it.
python -c "from src.api.openai_client import create_generator; \
g = create_generator(); r = g.generate_image_from_prompt('Professional headshot'); \
print(f'Generated: {len(r.images)} images')"
```

## Code Style Guidelines

### Python Standards

#### Imports
- **Grouping**: Group imports in this order: Standard Library, Third-party, Local `src` modules.
- **Separation**: Use a single blank line between import groups.
- **Style**: Use absolute imports (e.g., `from src.core.validation import ...`) instead of relative imports.

#### Type Hints and Models
- **Mandatory Typing**: All function signatures and class attributes must have explicit type hints.
- **Pydantic Models**: Use Pydantic v2 `BaseModel` for data structures that require validation or serialization.
- **Dataclasses**: Use `@dataclass` for simple data containers like `ImageGenerationRequest`.

#### Naming Conventions
- **Classes**: `PascalCase` (e.g., `StyleGuide`, `ImageGenerator`).
- **Functions/Methods**: `snake_case` (e.g., `generate_from_style_guide`).
- **Variables**: `snake_case` (e.g., `style_guide_path`, `character_data`).
- **Constants**: `UPPER_SNAKE_CASE` (e.g., `DEFAULT_MODEL_VERSION`).
- **Private Members**: Prefix with an underscore (e.g., `_build_prompt`).

#### Error Handling and Logging
- **Specificity**: Catch specific exceptions (e.g., `ValidationError`, `OpenAIError`) rather than generic `Exception`.
- **Logging**: Use module-level loggers: `logger = logging.getLogger(__name__)`.
- **Validation**: Methods that validate state should return `(bool, List[str])` to provide detailed error reports.

### JSON and Schema Standards
- **Formatting**: 2-space indentation, no trailing commas.
- **Validation**: All JSON files in `ai_image_system/` MUST validate against the schemas in `ai_image_system/schemas/`.
- **Colors**: Define colors as 6-digit hex codes (e.g., `#003366`).
- **Metadata**: Every config file should include `version`, `author`, and `created_date`.

## File Organization

- `src/api/`: OpenAI client implementation and prompt construction logic.
- `src/core/`: Validation engine, directory walkers, and business logic.
- `src/models/`: Pydantic and Dataclass definitions for type safety.
- `ai_image_system/`: Configuration, assets, and metadata.
  - `schemas/`: JSON Schema definitions (The source of truth for all data).
  - `style_guides/`: Visual brand and identity definitions.
  - `character_profiles/`: Consistent character trait definitions.
  - `scene_templates/`: Reusable composition and lighting setups.

## Cursor and Copilot Rules

- **Cursor Rules**: No project-specific `.cursorrules` or `.cursor/rules/` are currently defined.
- **Copilot Rules**: No project-specific `.github/copilot-instructions.md` is defined.
- **Proactive Maintenance**: If you find recurring patterns that should be automated, suggest adding them to a `.cursorrules` file.

## Common Workflows

### Creating a New Visual Identity
1. Copy the `style_guide_template.json` to a new file in `ai_image_system/style_guides/`.
2. Populate the `visual_identity` and `technical_settings` fields.
3. Verify that all hex codes and enum values match the `style_guide_schema.json`.
4. Run the validation script before attempting generation.

### Modifying Core Schemas
1. Update the `.json` file in `ai_image_system/schemas/`.
2. Sync the corresponding Pydantic model in `src/models/`.
3. Run a full validation pass on all existing JSON assets to ensure no breaking changes were introduced.

## Maintenance and Technical Debt
- **Type Safety**: Some modules reassign variables to different types (e.g., `str` to `Path`). When modifying these, prioritize introducing new variables with correct type hints to satisfy LSP checks.
- **Testing**: A full `pytest` suite is planned but not yet implemented. Prefer adding new tests to a `tests/` directory at the root.

## Security
- **API Keys**: Never hardcode or log the `OPENAI_API_KEY`. Always use environment variables or secure secret managers.
- **PII**: Avoid using personally identifiable information in character profiles or scene descriptions.

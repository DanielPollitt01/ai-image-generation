# Quick Start Guide - AI Image Generation System

## Setup Instructions

### 1. Install Dependencies
```bash
cd /path/to/image_generation
pip install -r requirements.txt
```

### 2. Configure API Access
```bash
export OPENAI_API_KEY="your-openai-api-key-here"
```

### 3. Validate Your Setup
```bash
python -c "
from src.core.validation import create_validator
validator = create_validator()

# Test style guide validation
valid, errors = validator.validate_style_guide('ai_image_system/style_guides/tech_professional.json')
print(f'Style guide validation: {\"✅ PASS\" if valid else \"❌ FAIL\"}')
if errors:
    for error in errors:
        print(f'  Error: {error}')

# Test character validation  
valid, errors = validator.validate_character_profile('ai_image_system/character_profiles/alex_chen.json')
print(f'Character validation: {\"✅ PASS\" if valid else \"❌ FAIL\"}')
if errors:
    for error in errors:
        print(f'  Error: {error}')
"
```

## Available Templates

### Style Guides
- **tech_professional.json**: Professional technology brand style
  - Colors: Navy, blue, green, orange, red palette
  - Style: Minimalist, professional, modern
  - Lighting: Mixed, dramatic, golden hour

### Character Profiles
- **alex_chen.json**: Tech professional character
  - Age: 28-35, non-binary, mixed heritage
  - Style: Business casual, modern tailoring
  - Features: Glasses, confident posture

### Scene Templates
- **professional_headshot.json**: Corporate portrait
  - Setting: Office, studio, modern workspace
  - Lighting: Professional portrait lighting
  - Composition: Medium close-up, eye level

- **lifestyle_casual.json**: Natural casual scenes
  - Settings: Cafe, park, home, urban
  - Lighting: Natural window, ambient
  - Atmosphere: Authentic, relaxed

## Testing API Integration (After CLI Complete)

```python
from src.api.openai_client import create_generator, ImageGenerationRequest

# Create generator
generator = create_generator()

# Simple test request
request = ImageGenerationRequest(
    prompt="Professional headshot of tech professional, cinematic lighting, high quality",
    model="gpt-image-1.5",
    quality="hd",
    style="natural"
)

# Generate image
response = generator.generate_image(request)
print(f"Generated {len(response.images)} images")

# Save images
saved_files = generator.save_images(response, "ai_image_system/generated_examples", "test_image")
print(f"Saved images: {saved_files}")
```

## Using Structured Style Generation (After CLI Complete)

```python
import json
from src.api.openai_client import create_generator

# Load style guide and character
with open('ai_image_system/style_guides/tech_professional.json') as f:
    style_guide = json.load(f)
    
with open('ai_image_system/character_profiles/alex_chen.json') as f:
    character = json.load(f)

# Generate with structured style
generator = create_generator()
response = generator.generate_from_style_guide(
    style_guide=style_guide,
    character=character,
    custom_prompt="Alex Chen in modern tech office setting"
)

# Save results
saved_files = generator.save_images(response, "ai_image_system/generated_examples", "alex_chen_tech")
print(f"Generated images saved: {saved_files}")
```

## CLI Commands (When Implemented)

```bash
# Generate single image
ai-image generate --style tech_professional --character alex_chen --scene "office meeting"

# Generate multiple variations
ai-image batch --style tech_professional --character alex_chen --scene "cafe meeting" --variations 5

# List available resources
ai-image list --styles
ai-image list --characters  
ai-image list --scenes

# Validate files
ai-image validate --type style_guide --file my_style.json
ai-image validate --type character --file my_character.json

# Create new resources
ai-image create --type style_guide --name my_brand --interactive
ai-image create --type character --name new_character --interactive
```

## File Structure for Custom Assets

### Creating New Style Guides
```bash
cp ai_image_system/style_guides/style_guide_template.json my_style.json
# Edit my_style.json with your brand guidelines
# Validate: ai-image validate --type style_guide --file my_style.json
```

### Creating New Character Profiles  
```bash
cp ai_image_system/character_profiles/character_template.json my_character.json
# Edit my_character.json with character details
# Validate: ai-image validate --type character --file my_character.json
```

### Creating New Scene Templates
```bash
cp ai_image_system/scene_templates/professional_headshot.json my_scene.json
# Edit my_scene.json with scene specifications
```

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed with `pip install -r requirements.txt`

2. **API Key Issues**: 
   ```bash
   echo $OPENAI_API_KEY  # Should show your key
   export OPENAI_API_KEY="your-key-here"  # If not set
   ```

3. **Validation Failures**:
   - Check JSON syntax with online JSON validator
   - Ensure all required fields are present
   - Verify enum values match schema definitions

4. **Image Generation Fails**:
   - Check API key permissions for image generation
   - Verify network connectivity
   - Check OpenAI account balance and usage limits

### Getting Help

1. Check logs for detailed error messages
2. Validate JSON files before use
3. Test with simple prompts first
4. Refer to schema files for required structure

---

**Note**: CLI commands are planned but not yet implemented. Use the Python API examples for testing until CLI is complete.
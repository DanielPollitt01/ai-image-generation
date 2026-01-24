"""
OpenAI API integration for GPT-Image-1.5
"""

import os
import json
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
import openai
from dotenv import load_dotenv
from pathlib import Path
import logging

# Load environment variables from .env file
load_dotenv()

logger = logging.getLogger(__name__)


@dataclass
class ImageGenerationRequest:
    """Request data for image generation"""
    prompt: str
    model: str = "gpt-image-1.5"
    n: int = 1
    size: str = "1024x1024"
    quality: str = "hd"
    style: str = "natural"
    seed: Optional[int] = None


@dataclass
class ImageGenerationResponse:
    """Response data from image generation"""
    images: List[str]  # Base64 encoded images
    revised_prompt: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


class OpenAIImageGenerator:
    """Handles image generation using OpenAI's GPT-Image-1.5 and DALL-E models"""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the OpenAI client
        
        Args:
            api_key: OpenAI API key. If None, will try to get from environment
        """
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        if not self.api_key:
            raise ValueError("OpenAI API key is required. Set OPENAI_API_KEY environment variable or pass api_key parameter")
        
        openai.api_key = self.api_key
        self.client = openai.OpenAI(api_key=self.api_key)
    
    def generate_image(self, request: ImageGenerationRequest) -> ImageGenerationResponse:
        """Generate an image using OpenAI image models (GPT-Image-1.5 or DALL-E)
        
        Args:
            request: Image generation request data
            
        Returns:
            ImageGenerationResponse containing generated images
            
        Raises:
            Exception: If API call fails
        """
        try:
            logger.info(f"Generating image with prompt: {request.prompt[:100]}...")
            
            # Prepare parameters for the API call
            params = {
                "model": request.model,
                "prompt": request.prompt,
                "n": request.n,
                "size": request.size
            }
            
            # Add optional parameters based on model support
            # gpt-image-1.5 may not support quality/style parameters
            if request.model.startswith("dall-e"):
                params["quality"] = request.quality
                params["style"] = request.style
            
            # Add seed if provided for reproducibility (if supported by model)
            if request.seed is not None:
                params["seed"] = request.seed
            
            # Make the API call
            response = self.client.images.generate(**params)
            
            # Extract images from response (URLs or base64)
            images = []
            for item in response.data:
                if hasattr(item, 'url') and item.url:
                    images.append(item.url)
                elif hasattr(item, 'b64_json') and item.b64_json:
                    images.append(item.b64_json)
            
            # Get revised prompt if available
            revised_prompt = None
            if hasattr(response.data[0], 'revised_prompt'):
                revised_prompt = response.data[0].revised_prompt
            
            metadata = {
                "model": request.model,
                "prompt": request.prompt,
                "size": request.size,
                "quality": request.quality,
                "style": request.style,
                "seed": request.seed,
                "images_generated": len(images)
            }
            
            return ImageGenerationResponse(
                images=images,
                revised_prompt=revised_prompt,
                metadata=metadata
            )
            
        except openai.OpenAIError as e:
            logger.error(f"OpenAI API error: {e}")
            raise Exception(f"Failed to generate image: {e}")
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise Exception(f"Unexpected error during image generation: {e}")
    
    def generate_from_style_guide(self, 
                                 style_guide: Dict[str, Any], 
                                 character: Optional[Dict[str, Any]] = None,
                                 scene_template: Optional[Dict[str, Any]] = None,
                                 custom_prompt: Optional[str] = None,
                                 seed: Optional[int] = None) -> ImageGenerationResponse:
        """Generate image using structured JSON style guide
        
        Args:
            style_guide: JSON style guide data
            character: Optional character profile for consistency
            scene_template: Optional scene template
            custom_prompt: Optional custom prompt override
            seed: Optional seed for reproducibility
            
        Returns:
            ImageGenerationResponse
        """
        # Build prompt from style guide components
        prompt = self._build_structured_prompt(style_guide, character, scene_template, custom_prompt)
        
        # Extract technical settings
        tech_settings = style_guide.get('technical_settings', {})
        
        # Create request
        request = ImageGenerationRequest(
            prompt=prompt,
            model=tech_settings.get('model', 'gpt-image-1.5'),
            n=1,
            size=tech_settings.get('size', '1024x1024'),
            quality=tech_settings.get('quality_preset', 'hd').lower(),
            style=tech_settings.get('style', 'natural'),
            seed=seed
        )
        
        return self.generate_image(request)
    
    def _build_structured_prompt(self, 
                                style_guide: Dict[str, Any],
                                character: Optional[Dict[str, Any]] = None,
                                scene_template: Optional[Dict[str, Any]] = None,
                                custom_prompt: Optional[str] = None) -> str:
        """Build a structured prompt from style guide components
        
        Args:
            style_guide: Style guide data
            character: Character profile data
            scene_template: Scene template data
            custom_prompt: Custom prompt override
            
        Returns:
            Structured prompt string
        """
        if custom_prompt:
            return custom_prompt
        
        prompt_parts = []
        
        # Add base style information
        visual_identity = style_guide.get('visual_identity', {})
        
        # Color palette
        color_palette = visual_identity.get('color_palette', [])
        if color_palette:
            prompt_parts.append(f"color palette: {', '.join(color_palette[:3])}")
        
        # Lighting style
        lighting = visual_identity.get('lighting_style', {})
        if lighting:
            lighting_desc = []
            if lighting.get('type'):
                lighting_desc.append(lighting['type'])
            if lighting.get('intensity'):
                lighting_desc.append(lighting['intensity'])
            if lighting.get('time_of_day'):
                lighting_desc.append(lighting['time_of_day'])
            if lighting_desc:
                prompt_parts.append(f"lighting: {' '.join(lighting_desc)}")
        
        # Aesthetic principles
        aesthetics = visual_identity.get('aesthetic_principles', [])
        if aesthetics:
            prompt_parts.append(f"style: {', '.join(aesthetics[:3])}")
        
        # Add character information
        if character:
            char_name = character.get('character_name', 'character')
            prompt_parts.append(f"subject: {char_name}")
            
            # Add key character traits
            visual_consistency = character.get('visual_consistency', {})
            if visual_consistency:
                traits = []
                
                # Facial features
                facial = visual_consistency.get('facial_features', {})
                if facial.get('age_range'):
                    traits.append(f"age {facial['age_range']}")
                
                # Hair
                hair = visual_consistency.get('hair', {})
                if hair.get('color') and hair.get('style'):
                    traits.append(f"{hair['color']} {hair['style']} hair")
                
                if traits:
                    prompt_parts.append(f"characteristics: {', '.join(traits)}")
        
        # Add scene information
        if scene_template:
            environment = scene_template.get('environment', {})
            if environment:
                scene_desc = []
                if environment.get('location_type'):
                    scene_desc.append(environment['location_type'])
                if environment.get('atmosphere'):
                    scene_desc.append(environment['atmosphere'])
                if scene_desc:
                    prompt_parts.append(f"setting: {' '.join(scene_desc)}")
            
            composition = scene_template.get('composition', {})
            if composition:
                comp_desc = []
                if composition.get('shot_type'):
                    comp_desc.append(composition['shot_type'])
                if composition.get('angle'):
                    comp_desc.append(composition['angle'])
                if comp_desc:
                    prompt_parts.append(f"composition: {' '.join(comp_desc)}")
        
        # Add prompt engineering keywords
        prompt_eng = style_guide.get('prompt_engineering', {})
        if prompt_eng:
            enhancement_keywords = prompt_eng.get('enhancement_keywords', [])
            if enhancement_keywords:
                prompt_parts.append(f"quality: {', '.join(enhancement_keywords)}")
        
        # Build final prompt
        if prompt_parts:
            base_prompt = ". ".join(prompt_parts) + "."
        else:
            base_prompt = "Professional photograph"
        
        # Add any negative prompts as exclusions
        negative_prompts = prompt_eng.get('negative_prompts', []) if prompt_eng else []
        if negative_prompts:
            base_prompt += f" Avoid: {', '.join(negative_prompts[:3])}"
        
        return base_prompt
    
    def save_images(self, response: ImageGenerationResponse, output_dir: str, filename_prefix: str = "generated_image") -> List[str]:
        """Save generated images to disk
        
        Args:
            response: Image generation response
            output_dir: Directory to save images
            filename_prefix: Prefix for saved image files
            
        Returns:
            List of saved image file paths
        """
        import base64
        from datetime import datetime
        
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        saved_files = []
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        for i, image_data in enumerate(response.images):
            try:
                if image_data.startswith(('http://', 'https://')):
                    # Handle URL images - download them
                    import requests
                    response_download = requests.get(image_data)
                    response_download.raise_for_status()
                    image_bytes = response_download.content
                    extension = 'png'
                else:
                    # Handle base64 encoded images
                    image_bytes = base64.b64decode(image_data)
                    extension = 'png'
                
                # Save to file
                filename = f"{filename_prefix}_{timestamp}_{i+1:03d}.{extension}"
                filepath = output_path / filename
                
                with open(filepath, 'wb') as f:
                    f.write(image_bytes)
                
                saved_files.append(str(filepath))
                logger.info(f"Saved image: {filepath}")
                
            except Exception as e:
                logger.error(f"Failed to save image {i}: {e}")
                continue
        
        return saved_files


def create_generator(api_key: Optional[str] = None) -> OpenAIImageGenerator:
    """Factory function to create an OpenAI image generator
    
    Args:
        api_key: OpenAI API key
        
    Returns:
        OpenAIImageGenerator instance
    """
    return OpenAIImageGenerator(api_key=api_key)
"""Core models for AI image generation system."""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import date
from enum import Enum


class GenderEnum(str, Enum):
    MALE = "male"
    FEMALE = "female"
    NON_BINARY = "non_binary"


class FaceShapeEnum(str, Enum):
    OVAL = "oval"
    ROUND = "round"
    SQUARE = "square"
    HEART = "heart"


class LightingTypeEnum(str, Enum):
    NATURAL = "natural"
    ARTIFICIAL = "artificial"
    MIXED = "mixed"


class QualityPresetEnum(str, Enum):
    STANDARD = "standard"
    HIGH = "high"
    ULTRA_DETAILED = "ultra_detailed"


class Typography(BaseModel):
    font_family: str
    weight: str
    style: Optional[str] = None


class CompositionRules(BaseModel):
    rule_of_thirds: bool = True
    balance: Optional[str] = None
    focus_point: Optional[str] = None
    negative_space: Optional[str] = None


class LightingStyle(BaseModel):
    type: Optional[LightingTypeEnum] = None
    direction: Optional[str] = None
    intensity: Optional[str] = None
    time_of_day: Optional[str] = None


class VisualIdentity(BaseModel):
    color_palette: List[str]
    typography: Typography
    composition_rules: CompositionRules
    lighting_style: LightingStyle
    aesthetic_principles: Optional[List[str]] = []
    artistic_influences: Optional[List[str]] = []


class PhysicalTraits(BaseModel):
    age_range: str
    gender: GenderEnum
    ethnicity: str
    distinctive_features: List[str] = []
    body_type: str
    height: str
    build: str


class ClothingStyle(BaseModel):
    primary_colors: List[str] = []
    style: str
    accessories: List[str] = []
    consistency_rules: List[str] = []


class Personality(BaseModel):
    expression_style: str
    posture: str
    gaze_direction: str


class CharacterProfile(BaseModel):
    name: str
    physical_traits: PhysicalTraits
    clothing_style: ClothingStyle
    personality: Personality


class Environment(BaseModel):
    setting: str
    location_type: str
    atmosphere: str


class Composition(BaseModel):
    shot_type: str
    angle: str
    background: str


class SceneTemplate(BaseModel):
    name: str
    environment: Environment
    composition: Composition
    props: List[str] = []
    lighting_setup: Optional[Dict[str, Any]] = {}


class Resolution(BaseModel):
    width: int
    height: int


class StyleConsistency(BaseModel):
    seed_management: bool = True
    reference_strength: float = Field(ge=0.0, le=1.0)
    variation_tolerance: float = Field(ge=0.0, le=1.0)


class TechnicalSettings(BaseModel):
    model: str
    aspect_ratio: str
    quality_preset: QualityPresetEnum
    output_format: Optional[str] = "png"
    resolution: Optional[Resolution] = None
    style_consistency: Optional[StyleConsistency] = None


class PromptEngineering(BaseModel):
    structure_template: str
    negative_prompts: List[str] = []
    enhancement_keywords: List[str] = []
    consistency_modifiers: List[str] = []


class Metadata(BaseModel):
    created_date: date
    last_updated: Optional[date] = None
    version: str
    author: str
    tags: List[str] = []
    description: Optional[str] = None


class StyleGuide(BaseModel):
    visual_identity: VisualIdentity
    character_profiles: List[CharacterProfile] = []
    scene_templates: List[SceneTemplate] = []
    technical_settings: TechnicalSettings
    prompt_engineering: Optional[PromptEngineering] = None
    metadata: Metadata


class CharacterProfileFull(BaseModel):
    character_name: str
    character_id: str
    visual_consistency: Dict[str, Any]
    clothing_consistency: Optional[Dict[str, Any]] = {}
    personality_expressions: Optional[Dict[str, Any]] = {}
    scene_integration: Optional[Dict[str, Any]] = {}
    technical_specifications: Optional[Dict[str, Any]] = {}
    metadata: Metadata


class GenerationRequest(BaseModel):
    style_guide: str
    character: Optional[str] = None
    scene_template: Optional[str] = None
    prompt: Optional[str] = None
    variations: int = 1
    seed: Optional[int] = None


class GenerationResponse(BaseModel):
    images: List[str]  # Paths to generated images
    prompts_used: List[str]
    metadata: Dict[str, Any]
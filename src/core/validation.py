"""
JSON Schema validation for style guides and character profiles
"""

import json
import os
from typing import Dict, Any, List, Optional
from pathlib import Path
import logging
from jsonschema import validate, ValidationError, Draft7Validator
import yaml

logger = logging.getLogger(__name__)


class SchemaValidator:
    """Validates JSON files against schemas"""
    
    def __init__(self, schemas_dir: Optional[str] = None):
        """Initialize schema validator
        
        Args:
            schemas_dir: Directory containing schema files. If None, uses default
        """
        if schemas_dir is None:
            current_dir = Path(__file__).parent.parent.parent
            schemas_dir = current_dir / "ai_image_system" / "schemas"
        
        self.schemas_dir = Path(schemas_dir)
        self.schemas = {}
        self._load_schemas()
    
    def _load_schemas(self):
        """Load all schema files from schemas directory"""
        if not self.schemas_dir.exists():
            logger.warning(f"Schemas directory not found: {self.schemas_dir}")
            return
        
        for schema_file in self.schemas_dir.glob("*.json"):
            try:
                with open(schema_file, 'r') as f:
                    schema = json.load(f)
                    schema_name = schema_file.stem
                    self.schemas[schema_name] = schema
                    logger.info(f"Loaded schema: {schema_name}")
            except Exception as e:
                logger.error(f"Failed to load schema {schema_file}: {e}")
    
    def get_schema(self, schema_name: str) -> Optional[Dict[str, Any]]:
        """Get a schema by name
        
        Args:
            schema_name: Name of the schema
            
        Returns:
            Schema dictionary or None if not found
        """
        return self.schemas.get(schema_name)
    
    def validate_file(self, file_path: str, schema_name: str) -> tuple[bool, List[str]]:
        """Validate a JSON file against a schema
        
        Args:
            file_path: Path to JSON file to validate
            schema_name: Name of schema to validate against
            
        Returns:
            Tuple of (is_valid, error_messages)
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            return False, [f"File not found: {file_path}"]
        
        if schema_name not in self.schemas:
            return False, [f"Schema not found: {schema_name}"]
        
        schema = self.schemas[schema_name]
        
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
            
            validate(instance=data, schema=schema)
            logger.info(f"Validation successful: {file_path} against {schema_name}")
            return True, []
            
        except ValidationError as e:
            error_msg = f"Validation error at {e.absolute_path}: {e.message}"
            logger.error(f"Validation failed for {file_path}: {error_msg}")
            return False, [error_msg]
        except json.JSONDecodeError as e:
            error_msg = f"JSON decode error: {e}"
            logger.error(f"Invalid JSON in {file_path}: {error_msg}")
            return False, [error_msg]
        except Exception as e:
            error_msg = f"Unexpected error: {e}"
            logger.error(f"Error validating {file_path}: {error_msg}")
            return False, [error_msg]
    
    def validate_data(self, data: Dict[str, Any], schema_name: str) -> tuple[bool, List[str]]:
        """Validate data against a schema
        
        Args:
            data: Data to validate
            schema_name: Name of schema to validate against
            
        Returns:
            Tuple of (is_valid, error_messages)
        """
        if schema_name not in self.schemas:
            return False, [f"Schema not found: {schema_name}"]
        
        schema = self.schemas[schema_name]
        
        try:
            validate(instance=data, schema=schema)
            return True, []
        except ValidationError as e:
            error_msg = f"Validation error at {e.absolute_path}: {e.message}"
            return False, [error_msg]
        except Exception as e:
            error_msg = f"Unexpected error: {e}"
            return False, [error_msg]
    
    def get_validation_errors(self, data: Dict[str, Any], schema_name: str) -> List[str]:
        """Get detailed validation errors for data
        
        Args:
            data: Data to validate
            schema_name: Name of schema to validate against
            
        Returns:
            List of error messages
        """
        if schema_name not in self.schemas:
            return [f"Schema not found: {schema_name}"]
        
        schema = self.schemas[schema_name]
        validator = Draft7Validator(schema)
        errors = []
        
        for error in validator.iter_errors(data):
            error_path = " -> ".join(str(p) for p in error.absolute_path)
            errors.append(f"Error at {error_path}: {error.message}")
        
        return errors
    
    def validate_style_guide(self, style_guide_path: str) -> tuple[bool, List[str]]:
        """Validate style guide against style guide schema
        
        Args:
            style_guide_path: Path to style guide JSON file
            
        Returns:
            Tuple of (is_valid, error_messages)
        """
        return self.validate_file(style_guide_path, "style_guide_schema")
    
    def validate_character_profile(self, character_path: str) -> tuple[bool, List[str]]:
        """Validate character profile against character schema
        
        Args:
            character_path: Path to character profile JSON file
            
        Returns:
            Tuple of (is_valid, error_messages)
        """
        return self.validate_file(character_path, "character_profile_schema")
    
    def validate_directory(self, directory_path: str, file_pattern: str = "*.json", schema_mapping: Optional[Dict[str, str]] = None) -> Dict[str, tuple[bool, List[str]]]:
        """Validate multiple files in a directory
        
        Args:
            directory_path: Directory containing JSON files to validate
            file_pattern: Glob pattern for files to validate
            schema_mapping: Mapping of file patterns to schema names
            
        Returns:
            Dictionary mapping file paths to validation results
        """
        directory_path = Path(directory_path)
        results = {}
        
        if not directory_path.exists():
            logger.error(f"Directory not found: {directory_path}")
            return results
        
        # Default schema mapping if not provided
        if schema_mapping is None:
            schema_mapping = {
                "*style*": "style_guide_schema",
                "*character*": "character_profile_schema",
                "*scene*": "scene_template_schema"
            }
        
        for file_path in directory_path.glob(file_pattern):
            # Determine which schema to use based on filename
            schema_name = None
            for pattern, schema in schema_mapping.items():
                if pattern.replace("*", "") in file_path.name.lower():
                    schema_name = schema
                    break
            
            if schema_name:
                results[str(file_path)] = self.validate_file(str(file_path), schema_name)
            else:
                logger.warning(f"No schema mapping found for file: {file_path}")
                results[str(file_path)] = (False, ["No schema mapping found"])
        
        return results


def create_validator(schemas_dir: Optional[str] = None) -> SchemaValidator:
    """Factory function to create a schema validator
    
    Args:
        schemas_dir: Directory containing schema files
        
    Returns:
        SchemaValidator instance
    """
    return SchemaValidator(schemas_dir)


def validate_style_guide_file(file_path: str, schemas_dir: Optional[str] = None) -> tuple[bool, List[str]]:
    """Convenience function to validate a single style guide file
    
    Args:
        file_path: Path to style guide JSON file
        schemas_dir: Directory containing schema files
        
    Returns:
        Tuple of (is_valid, error_messages)
    """
    validator = create_validator(schemas_dir)
    return validator.validate_style_guide(file_path)


def validate_character_file(file_path: str, schemas_dir: Optional[str] = None) -> tuple[bool, List[str]]:
    """Convenience function to validate a single character profile file
    
    Args:
        file_path: Path to character profile JSON file
        schemas_dir: Directory containing schema files
        
    Returns:
        Tuple of (is_valid, error_messages)
    """
    validator = create_validator(schemas_dir)
    return validator.validate_character_profile(file_path)
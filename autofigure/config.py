from dataclasses import dataclass, field
from typing import Optional, List, Dict

@dataclass
class Config:
    # Generation Settings
    generation_api_key: str
    generation_provider: str = 'openrouter'  # 'openrouter', 'bianxie', 'gemini'
    generation_base_url: Optional[str] = None
    generation_model: Optional[str] = 'google/gemini-2.0-pro'
    
    # Methodology Extraction Settings
    methodology_api_key: Optional[str] = None
    methodology_provider: Optional[str] = None
    methodology_model: Optional[str] = None
    
    # Enhancement Settings
    enhancement_api_key: Optional[str] = None
    enhancement_provider: str = 'openrouter'
    enhancement_model: Optional[str] = None
    enhancement_input_type: str = 'code2prompt' # 'none', 'code', 'code2prompt'
    enhancement_count: int = 1
    art_style: str = ''
    
    # Pipeline Settings
    max_iterations: int = 5
    quality_threshold: float = 9.0
    output_dir: str = './autofigure_output'
    custom_references: Optional[List[str]] = None

    def __post_init__(self):
        if not self.methodology_api_key:
            self.methodology_api_key = self.generation_api_key
        if not self.methodology_provider:
            self.methodology_provider = self.generation_provider
        if not self.methodology_model:
            self.methodology_model = self.generation_model
        
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

@dataclass
class GenerationResult:
    success: bool
    svg_path: Optional[str] = None
    mxgraph_path: Optional[str] = None
    preview_path: Optional[str] = None
    enhanced_paths: List[str] = field(default_factory=list)
    final_score: float = 0.0
    methodology_text: Optional[str] = None
    error: Optional[str] = None
import os

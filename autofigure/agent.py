from typing import Optional
from .config import Config, GenerationResult
from .generator import GenerationPipeline
from .extractor import MethodologyExtractor
from .enhancer import ImageEnhancer
import os

class AutoFigureAgent:
    def __init__(self, config: Config):
        self.config = config
        self.pipeline = GenerationPipeline(config)
        self.extractor = MethodologyExtractor(config)
        self.enhancer = ImageEnhancer(config)

    def generate(
        self, 
        description: str,
        max_iterations: Optional[int] = None,
        output_format: str = "svg",
        quality_threshold: Optional[float] = None,
        enable_enhancement: bool = False,
        art_style: Optional[str] = None,
        enhancement_input_type: Optional[str] = None,
        enhancement_count: Optional[int] = None,
        topic: str = "paper",
        custom_references: Optional[list] = None
    ) -> GenerationResult:
        
        # Override config if provided in call
        iters = max_iterations or self.config.max_iterations
        threshold = quality_threshold or self.config.quality_threshold
        style = art_style or self.config.art_style
        enh_mode = enhancement_input_type or self.config.enhancement_input_type
        enh_count = enhancement_count or self.config.enhancement_count

        try:
            svg_code, final_score = self.pipeline.run_loop(description, iters, threshold)
            
            # Save file
            filename = f"figure_{int(os.path.getmtime('.'))}.svg"
            svg_path = os.path.join(self.config.output_dir, filename)
            with open(svg_path, "w") as f:
                f.write(svg_code)
            
            enhanced_paths = []
            if enable_enhancement:
                enhanced_paths = self.enhancer.enhance(svg_code, style, enh_count, enh_mode)

            return GenerationResult(
                success=True,
                svg_path=svg_path,
                final_score=final_score,
                enhanced_paths=enhanced_paths,
                preview_path=svg_path # Mock preview
            )
        except Exception as e:
            return GenerationResult(success=False, error=str(e))

    def generate_from_paper(
        self,
        paper_path: str,
        max_iterations: Optional[int] = None,
        methodology_api_key: Optional[str] = None,
        methodology_provider: Optional[str] = None,
        **kwargs
    ) -> GenerationResult:
        
        # Methodology extraction
        methodology_text = self.extractor.extract(paper_path)
        
        # Use methodology text to generate figure
        description = f"Create a schematic for the methodology described here for a {kwargs.get('topic', 'paper')}: {methodology_text[:2000]}"
        
        result = self.generate(description=description, max_iterations=max_iterations, **kwargs)
        result.methodology_text = methodology_text
        return result


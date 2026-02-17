import openai
import os
import json
from typing import Dict, Optional, Tuple
from .config import Config

class FigureGenerator:
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4o"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.client = openai.OpenAI(api_key=self.api_key)
        self.model = model

    def generate(self, description: str, feedback: Optional[str] = None, previous_svg: Optional[str] = None) -> str:
        prompt = f"Create a scientific figure in SVG format based on the following description: {description}\n"
        if feedback:
            prompt += f"\nPrevious attempt received this feedback: {feedback}\n"
            prompt += f"Previous SVG code:\n{previous_svg}\n"
            prompt += "Please refine the SVG code to address the feedback. Provide ONLY the SVG code."
        else:
            prompt += "Provide ONLY the SVG code without any markdown formatting."

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a professional scientific illustrator and SVG expert."},
                {"role": "user", "content": prompt}
            ]
        )
        
        svg_code = response.choices[0].message.content.strip()
        if svg_code.startswith("```"):
            svg_code = "\n".join(svg_code.split("\n")[1:-1])
        return svg_code

class FigureCritic:
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4o"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.client = openai.OpenAI(api_key=self.api_key)
        self.model = model

    def evaluate(self, svg_code: str, description: str) -> Dict:
        prompt = f"""
        Evaluate the following SVG scientific figure against its description.
        Description: {description}
        SVG Code:
        {svg_code}
        Provide a score from 0 to 10 and specific feedback for improvement.
        Return the result as a JSON object with 'score' (int) and 'feedback' (string).
        """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a critical reviewer for scientific publication figures."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)

class GenerationPipeline:
    def __init__(self, config: Config):
        self.config = config
        self.generator = FigureGenerator(api_key=config.generation_api_key, model=config.generation_model)
        self.critic = FigureCritic(api_key=config.generation_api_key, model=config.generation_model)

    def run_loop(self, description: str, max_iterations: int, quality_threshold: float) -> Tuple[str, float]:
        current_svg = self.generator.generate(description)
        retries = 0
        score = 0
        
        while retries < max_iterations:
            evaluation = self.critic.evaluate(current_svg, description)
            score = float(evaluation.get("score", 0))
            feedback = evaluation.get("feedback", "")
            
            if score >= quality_threshold:
                break
                
            current_svg = self.generator.generate(description, feedback=feedback, previous_svg=current_svg)
            retries += 1
            
        return current_svg, score

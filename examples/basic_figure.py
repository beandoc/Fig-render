from autofigure import AutoFigure
from autofigure.renderer import render_svg
import dotenv
import os

# Load environment variables (OPENAI_API_KEY)
dotenv.load_dotenv()

def run_example():
    description = "A diagram showing the Review-Refine loop of AutoFigure. It should have three blocks: Generate (SVG/XML), Evaluate (Critic Score), and Refine (Loop). Use arrows to connect them in a cycle."
    
    af = AutoFigure()
    svg_code = af.create_figure(description)
    
    with open("example_figure.svg", "w") as f:
        f.write(svg_code)
    
    print("Example figure generated as example_figure.svg")
    
    # Optional: Render to PNG
    try:
        render_svg(svg_code, "example_figure.png")
        print("Example figure rendered as example_figure.png")
    except Exception as e:
        print(f"Rendering failed: {e}. Make sure playwright is installed.")

if __name__ == "__main__":
    run_example()

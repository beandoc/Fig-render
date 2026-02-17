import argparse
from .orchestrator import AutoFigure
from .renderer import render_svg
import os

def main():
    parser = argparse.ArgumentParser(description="AutoFigure: AI-powered scientific figure generation.")
    parser.add_argument("description", help="Description of the figure to generate")
    parser.add_argument("--output", "-o", default="figure.svg", help="Output SVG filename")
    parser.add_argument("--render", "-r", action="store_true", help="Render SVG to PNG")
    parser.add_argument("--key", "-k", help="OpenAI API Key")
    
    args = parser.parse_args()
    
    af = AutoFigure(api_key=args.key)
    svg_code = af.create_figure(args.description)
    
    with open(args.output, "w") as f:
        f.write(svg_code)
    
    print(f"Figure saved to {args.output}")
    
    if args.render:
        png_output = args.output.replace(".svg", ".png")
        render_svg(svg_code, png_output)
        print(f"Rendered PNG saved to {png_output}")

if __name__ == "__main__":
    main()

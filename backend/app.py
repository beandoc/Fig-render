from flask import Flask, request, jsonify, render_template
from autofigure import AutoFigureAgent, Config
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate():
    # Support both JSON and Form data for flexibility
    if request.is_json:
        data = request.json
    else:
        data = request.form
        
    api_key = data.get('api_key')
    description = data.get('description')
    
    if not api_key:
        return jsonify({"success": False, "error": "API Key is required"}), 400
        
    config = Config(generation_api_key=api_key)
    agent = AutoFigureAgent(config)
    
    result = agent.generate(
        description=description,
        max_iterations=int(data.get('max_iterations', 5)),
        topic=data.get('topic', 'paper'),
        enable_enhancement=data.get('enable_enhancement') in [True, 'true', '1']
    )
    
    return jsonify({
        "success": result.success,
        "svg_path": result.svg_path,
        "score": result.final_score,
        "enhanced_paths": result.enhanced_paths,
        "error": result.error
    })

if __name__ == '__main__':
    app.run(port=6002, debug=True)

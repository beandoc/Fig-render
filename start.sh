#!/bin/bash
echo "🚀 Starting AutoFigure System..."

# Install local package
pip3 install -e .

# Create necessary directories
mkdir -p autofigure_output

# Start Backend (Flask)
echo "Starting Flask API on http://localhost:6002..."
python3 backend/app.py

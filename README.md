# AutoFigure

Paper-to-figure generation using AI. AutoFigure employs a Review-Refine loop to ensure high accuracy and aesthetic quality.

## Features

- **Review-Refine loop**: Iterative improvement based on internal critic scoring.
- **Methodology Extraction**: Automatically extract methodology from papers (PDF/Markdown).
- **Aesthetic Enhancement**: Generate multiple enhanced variants with specific art styles.
- **Multi-Provider Support**: Compatible with OpenRouter, Gemini, and Bianxie.

## Installation

```bash
git clone https://github.com/ResearAI/AutoFigure.git
cd AutoFigure
pip install -e .
playwright install chromium
```

## Dataset

```python
from datasets import load_dataset
dataset = load_dataset("WestlakeNLP/FigureBench")
```

## ⚙️ Configuration

AutoFigure is highly configurable. You can set these in `Config()` or via environment variables.

### Supported LLM Providers
| Provider | Base URL | Recommended Models |
| :--- | :--- | :--- |
| OpenRouter | openrouter.ai/api/v1 | gemini-2.0-pro |
| Bianxie | api.bianxie.ai/v1 | gemini-2.0-pro |
| Google | generativelanguage... | gemini-2.0-pro |

### Settings

#### Generation Settings
| Option | Description | Default |
| :--- | :--- | :--- |
| generation_api_key | API key for figure generation | Required |
| generation_base_url | Base URL for API | Provider default |
| generation_model | Model name | Provider default |
| generation_provider | Provider: 'openrouter', 'bianxie', 'gemini' | 'openrouter' |

#### Methodology Extraction Settings
| Option | Description | Default |
| :--- | :--- | :--- |
| methodology_api_key | API key for methodology extraction | Same as generation |
| methodology_model | Model for methodology extraction | Same as generation |
| methodology_provider | Provider for methodology extraction | Same as generation |

#### Enhancement Settings
| Option | Description | Default |
| :--- | :--- | :--- |
| enhancement_api_key | API key for image enhancement | None |
| enhancement_provider | Enhancement provider | 'openrouter' |
| enhancement_model | Model for image enhancement | Provider default |
| enhancement_input_type | Input type: 'none', 'code', 'code2prompt' | 'code2prompt' |
| enhancement_count | Number of enhanced variants to generate | 1 |
| art_style | Art style description for enhancement | '' |

#### Pipeline Settings
| Option | Description | Default |
| :--- | :--- | :--- |
| max_iterations | Maximum refinement iterations | 5 |
| quality_threshold | Quality threshold (0-10) | 9.0 |
| output_dir | Output directory | './autofigure_output' |
| custom_references | Custom reference figure paths | None |

## 📚 API Reference

### `generate()` Parameters
- `description`: Text description of the figure to generate
- `max_iterations`: Maximum iterations (overrides config)
- `output_format`: 'svg' or 'mxgraphxml'
- `quality_threshold`: Quality threshold (overrides config)
- `enable_enhancement`: Whether to enhance the final image
- `art_style`: Art style for enhancement (overrides config)
- `enhancement_input_type`: 'none', 'code', or 'code2prompt' (overrides config)
- `enhancement_count`: Number of enhanced variants (overrides config)
- `topic`: Content type: 'paper', 'survey', 'blog', 'textbook'
- `custom_references`: Custom reference figure paths

### `generate_from_paper()` Parameters
Accepts all parameters from `generate()` plus:
- `paper_path`: Path to paper file (PDF or Markdown)
- `methodology_api_key`: API key for extraction (overrides config)
- `methodology_provider`: Provider for extraction (overrides config)

## 📁 Project Structure

```text
AutoFigure/
├── autofigure/              # 📦 Python SDK
│   ├── agent.py             # Main Agent
│   ├── generator.py         # Generation Pipeline
│   ├── enhancer.py          # Image Enhancement
│   └── extractor.py         # PDF Method Extraction
├── frontend/                # 🖥️ Next.js Web UI
├── backend/                 # 🔌 Flask API Server
├── scripts/                 # 🛠️ Utility Scripts
└── pyproject.toml           # Config
```

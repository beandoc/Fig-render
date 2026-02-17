from fastapi import FastAPI, Request, Form, File, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn
import os
import shutil
from autofigure import AutoFigureAgent, Config

app = FastAPI()

# Setup templates and static files (though we're doing a quick single file approach)
templates = Jinja2Templates(directory="web/templates")

# Mock agent for demo if no key provided
@app.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate")
async def generate_figure(
    description: str = Form(...),
    api_key: str = Form(...),
    topic: str = Form("paper")
):
    config = Config(generation_api_key=api_key)
    agent = AutoFigureAgent(config)
    result = agent.generate(description=description, topic=topic)
    return {"success": True, "svg_path": result.svg_path, "score": result.final_score}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=6002)

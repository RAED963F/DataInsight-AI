from pathlib import Path
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
ROOT=Path(__file__).resolve().parents[1]
app=FastAPI(title='DataInsight AI',version="0.1.0")
app.mount("/static",StaticFiles(directory=ROOT/"static"),name="static")
@app.get("/",include_in_schema=False)
def home(): return FileResponse(ROOT/"static"/"index.html")
@app.get("/health")
def health(): return {"status":"ok"}

from .core import load,profile
@app.post("/api/profile")
def run(file:UploadFile=File(...),group:str=Form(""),measure:str=Form("")):
    try:return profile(load(file.file.read(8*1024*1024+1)),group,measure)
    except Exception as exc:raise HTTPException(400,str(exc)[:300])
    finally:file.file.close()
@app.get("/api/demo")
def demo():return profile(load((ROOT/"demo/sales.csv").read_bytes()),"channel","revenue")

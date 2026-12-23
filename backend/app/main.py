import os
import json
from typing import Literal
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from pydantic import BaseModel, Field
from .worker import submit_job, get_job, WorkerNotConfigured

app = FastAPI(title="Arch3D Studio API", version="0.1.0")
ALLOWED = {"image/jpeg", "image/png", "image/webp"}
MAX_BYTES = 20 * 1024 * 1024

class JobMetadata(BaseModel):
    object_type: Literal["auto", "building", "vehicle", "person", "animal", "other"] = "auto"
    mode: Literal["single_image", "multi_view"] = "multi_view"
    target_width_mm: float = Field(default=100, ge=10, le=500)
    add_base: bool = True
    detail: Literal["balanced", "high", "ultra"] = "high"

@app.get("/api/health")
async def health():
    return {"ok": True, "worker_configured": bool(os.getenv("GPU_WORKER_URL") and os.getenv("GPU_WORKER_TOKEN"))}

@app.post("/api/jobs")
async def create_job(metadata: str = Form(...), photos: list[UploadFile] = File(...)):
    if not photos or len(photos) > 30:
        raise HTTPException(400, "Nahraj 1 až 30 fotografií.")
    try:
        settings = JobMetadata.model_validate(json.loads(metadata))
        payload = []
        for photo in photos:
            if photo.content_type not in ALLOWED:
                raise HTTPException(415, f"Nepodporovaný formát: {photo.filename}")
            content = await photo.read()
            if len(content) > MAX_BYTES:
                raise HTTPException(413, f"Soubor je příliš velký: {photo.filename}")
            payload.append((photo.filename or "photo", content, photo.content_type))
        return await submit_job(payload, settings)
    except WorkerNotConfigured as exc:
        raise HTTPException(503, str(exc) + " Generování zatím není aktivní.")
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(502, f"Chyba při vytváření úlohy: {exc}")

@app.get("/api/jobs/{job_id}")
async def job_status(job_id: str):
    try:
        return await get_job(job_id)
    except WorkerNotConfigured as exc:
        raise HTTPException(503, str(exc))
    except Exception as exc:
        raise HTTPException(502, f"Nepodařilo se načíst stav úlohy: {exc}")

# Arch3D Studio

Web app starter for converting photographs of buildings into detailed 3D models intended for FDM printing.

## Current status
This is an MVP scaffold. It does **not** yet run an AI reconstruction model or produce real STL files. Real generation starts only after a cloud GPU worker is deployed and configured. No fake model downloads are provided.

## Architecture
- `frontend/`: Czech-language upload interface.
- `backend/`: FastAPI API and secure cloud-worker adapter.
- GPU inference runs separately from the web server. Configure `GPU_WORKER_URL` and `GPU_WORKER_TOKEN` as server-side environment variables.

## Reconstruction strategy
1. Single image: evaluate a suitable image-to-3D model (TRELLIS.2 is a candidate; verify its current license, hardware requirements and output quality before deployment). Hidden sides are inferred, not recovered.
2. Multiple overlapping views: COLMAP / structure-from-motion for more faithful geometry.
3. Architectural refinement: constraints for verticals, repeated windows, roof lines, radial wings, courtyard and perimeter walls.
4. Mesh processing: remove floating shells, repair normals, validate manifoldness and wall thickness.
5. Export STL in millimetres; retain GLB/OBJ for visual inspection.

## Run API locally
Python 3.11+:
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `frontend/index.html` in a browser. Set `API_BASE` in the page if the API is hosted elsewhere.

## GPU worker contract
- `POST {GPU_WORKER_URL}/jobs`: multipart image files plus JSON metadata; Bearer token auth.
- Response: `{"job_id":"...","status":"queued"}`.
- `GET {GPU_WORKER_URL}/jobs/{job_id}`: status and output URLs.
- Never expose the worker token in frontend code. Use private object storage and expiring download URLs.

## First benchmark
Plzeň prison complex: radial wings around a central domed hub, repeated windows, roof structures and perimeter wall. Compare silhouette and plan against aerial/multi-angle references. Mark inferred geometry clearly.

## Roadmap
- [ ] Private object storage and signed uploads
- [ ] On-demand cloud GPU worker and queue
- [ ] AI inference benchmark on architectural photos
- [ ] Multi-view COLMAP pipeline
- [ ] Mesh repair and watertightness validation
- [ ] STL/OBJ/GLB export and preview
- [ ] Print-scale and minimum-feature checks
- [ ] Cost estimate before each GPU job

import os
import httpx

class WorkerNotConfigured(RuntimeError):
    pass

def _config():
    url = os.getenv("GPU_WORKER_URL")
    token = os.getenv("GPU_WORKER_TOKEN")
    if not url or not token:
        raise WorkerNotConfigured("Cloud GPU worker is not configured.")
    return url.rstrip("/"), token

async def submit_job(files, metadata):
    url, token = _config()
    multipart = [("files", (name, data, mime)) for name, data, mime in files]
    async with httpx.AsyncClient(timeout=90) as client:
        response = await client.post(
            f"{url}/jobs",
            headers={"Authorization": f"Bearer {token}"},
            data={"metadata": metadata.model_dump_json()},
            files=multipart,
        )
        response.raise_for_status()
        return response.json()

async def get_job(job_id: str):
    url, token = _config()
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.get(
            f"{url}/jobs/{job_id}",
            headers={"Authorization": f"Bearer {token}"},
        )
        response.raise_for_status()
        return response.json()

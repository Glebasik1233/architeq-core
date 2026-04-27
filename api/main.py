import hmac
import hashlib
import os
from fastapi import FastAPI, Header, HTTPException, Request
from pydantic import BaseModel
from worker.tasks import process_repository_task

app = FastAPI(title="Architeq API")
GITHUB_SECRET = os.getenv("GITHUB_WEBHOOK_SECRET", "").encode()

class WebhookPayload(BaseModel):
    repository: dict
    action: str
    pull_request: dict = None

async def verify_signature(request: Request):
    signature_heder = request.headers.get("x-hub-signature-256")

    if not signature_heder:
        raise HTTPException(status_code=403)

    payload_body = await request.body()
    expected_signature = "sha256=" + hmac.new(GITHUB_SECRET, payload_body, hashlib.sha256).hexdigest()

    if not hmac.compare_digest(expected_signature, signature_heder):
        raise HTTPException(status_code=403)

    @app.post("/wbhook/github")

    async def github_webhook(payload: WebhookPayload, request: Request):
        await verify_signature(request)

        if payload.action in ["opend", "synchronize"] and payload.pull_request:
            repo_url = payload.repository.get("clone_url")
            pr_number = payload.pull_request.get("number")
            process_repository_task.delay(repo_url, pr_number)

            return {"status": "queued"}

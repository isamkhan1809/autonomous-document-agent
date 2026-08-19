from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from backend.document_loader import extract_text
from backend.agents.classifier import classify_document
from backend.agents.extractor import extract_fields
from backend.agents.validator import validate_extracted
from backend.agents.router import route_output
from backend.models import ProcessingStep
import json
import asyncio

app = FastAPI(title="Autonomous Document Agent", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "autonomous-document-agent"}


@app.post("/process")
async def process_document(file: UploadFile = File(...)):
    """Process a document through the full agent pipeline with SSE streaming."""

    content = await file.read()

    async def stream():
        try:
            # Step 1: Extract text
            yield _sse_event("step", {"agent": "Document Loader", "status": "running", "message": f"Extracting text from {file.filename}..."})
            text = extract_text(content, file.filename)
            yield _sse_event("step", {"agent": "Document Loader", "status": "complete", "message": f"Extracted {len(text)} characters."})
            await asyncio.sleep(0.1)

            # Step 2: Classify
            yield _sse_event("step", {"agent": "Classifier Agent", "status": "running", "message": "Analysing document type..."})
            classification = await classify_document(text)
            yield _sse_event("step", {
                "agent": "Classifier Agent",
                "status": "complete",
                "message": f"Classified as {classification.document_type.value} (confidence: {classification.confidence:.0%})",
                "result": classification.model_dump(),
            })
            await asyncio.sleep(0.1)

            # Step 3: Extract fields
            yield _sse_event("step", {"agent": "Extractor Agent", "status": "running", "message": f"Extracting structured fields from {classification.document_type.value}..."})
            extracted = await extract_fields(text, classification.document_type)
            yield _sse_event("step", {
                "agent": "Extractor Agent",
                "status": "complete",
                "message": f"Extracted {len(extracted.fields)} fields.",
                "result": extracted.model_dump(),
            })
            await asyncio.sleep(0.1)

            # Step 4: Validate
            yield _sse_event("step", {"agent": "Validator Agent", "status": "running", "message": "Validating extracted data against schema..."})
            validation = await validate_extracted(extracted)
            status = "complete" if validation.is_valid else "warning"
            yield _sse_event("step", {
                "agent": "Validator Agent",
                "status": status,
                "message": "Validation passed." if validation.is_valid else f"Validation issues: {', '.join(validation.errors)}",
                "result": validation.model_dump(),
            })
            await asyncio.sleep(0.1)

            # Step 5: Route
            yield _sse_event("step", {"agent": "Router Agent", "status": "running", "message": "Routing output to destination..."})
            route = await route_output(validation, classification.document_type, file.filename)
            yield _sse_event("step", {
                "agent": "Router Agent",
                "status": "complete",
                "message": route.message,
                "result": route.model_dump(),
            })

            # Final result
            yield _sse_event("complete", {
                "filename": file.filename,
                "document_type": classification.document_type.value,
                "validated_data": validation.validated_data,
                "destination": route.destination,
                "route_output": route.output,
                "success": True,
            })

        except Exception as e:
            yield _sse_event("error", {"message": str(e)})

    return StreamingResponse(stream(), media_type="text/event-stream")


def _sse_event(event: str, data: dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"

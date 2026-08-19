from openai import AsyncOpenAI
from backend.models import ClassificationResult, DocumentType
import json
import os

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))


async def classify_document(text: str) -> ClassificationResult:
    prompt = f"""You are a document classification expert. Analyse the following document text and classify it.

Document text (first 2000 chars):
{text[:2000]}

Classify into one of: invoice, contract, receipt, report, email, unknown

Respond with valid JSON only:
{{
  "document_type": "invoice|contract|receipt|report|email|unknown",
  "confidence": 0.0-1.0,
  "reasoning": "brief explanation"
}}"""

    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.1,
    )

    data = json.loads(response.choices[0].message.content)
    return ClassificationResult(
        document_type=DocumentType(data.get("document_type", "unknown")),
        confidence=float(data.get("confidence", 0.5)),
        reasoning=data.get("reasoning", ""),
    )

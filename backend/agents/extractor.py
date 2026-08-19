from openai import AsyncOpenAI
from backend.models import DocumentType, ExtractedData
from backend.schemas.invoice import InvoiceSchema
from backend.schemas.contract import ContractSchema
from backend.schemas.receipt import ReceiptSchema
import json
import os

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SCHEMA_MAP = {
    DocumentType.INVOICE: InvoiceSchema,
    DocumentType.CONTRACT: ContractSchema,
    DocumentType.RECEIPT: ReceiptSchema,
}

FIELD_DESCRIPTIONS = {
    DocumentType.INVOICE: "invoice_number, vendor_name, client_name, issue_date, due_date, line_items (list of {description, quantity, unit_price, total}), subtotal, tax, total_amount, currency, payment_terms",
    DocumentType.CONTRACT: "contract_title, party_a, party_b, effective_date, expiry_date, contract_value, currency, governing_law, key_obligations (list), termination_clause",
    DocumentType.RECEIPT: "merchant_name, transaction_date, items (list of {name, price}), subtotal, tax, total_amount, currency, payment_method, receipt_number",
}


async def extract_fields(text: str, doc_type: DocumentType) -> ExtractedData:
    fields_desc = FIELD_DESCRIPTIONS.get(doc_type, "key facts, dates, names, amounts, and important clauses")

    prompt = f"""You are a document data extraction expert. Extract structured data from this {doc_type.value}.

Document text:
{text[:4000]}

Extract these fields: {fields_desc}

Return valid JSON with the extracted fields. Use null for missing fields."""

    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.0,
    )

    fields = json.loads(response.choices[0].message.content)

    return ExtractedData(
        document_type=doc_type,
        fields=fields,
        raw_text_preview=text[:500],
    )

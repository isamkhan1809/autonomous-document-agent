from backend.models import ValidationResult, DocumentType, RouteResult
import json


async def route_output(validation: ValidationResult, doc_type: DocumentType, filename: str) -> RouteResult:
    """Route validated output to appropriate destination based on document type."""

    data = validation.validated_data

    if doc_type == DocumentType.INVOICE:
        destination = "accounting_system"
        output = {
            "action": "create_invoice_record",
            "system": "Mock Accounting API",
            "payload": data,
            "endpoint": "POST /api/accounting/invoices",
            "status": "queued",
        }
        message = f"Invoice routed to accounting system. Vendor: {data.get('vendor_name', 'Unknown')}, Total: {data.get('total_amount', 'N/A')} {data.get('currency', 'GBP')}"

    elif doc_type == DocumentType.CONTRACT:
        destination = "contract_management"
        output = {
            "action": "store_contract",
            "system": "Mock Contract Management System",
            "payload": data,
            "endpoint": "POST /api/contracts",
            "status": "queued",
        }
        message = f"Contract stored in contract management system. Parties: {data.get('party_a', 'N/A')} ↔ {data.get('party_b', 'N/A')}"

    elif doc_type == DocumentType.RECEIPT:
        destination = "expense_tracker"
        output = {
            "action": "log_expense",
            "system": "Mock Expense Tracker",
            "payload": data,
            "endpoint": "POST /api/expenses",
            "status": "queued",
        }
        message = f"Receipt logged as expense. Merchant: {data.get('merchant_name', 'Unknown')}, Amount: {data.get('total_amount', 'N/A')}"

    else:
        destination = "document_archive"
        output = {
            "action": "archive_document",
            "filename": filename,
            "payload": data,
            "status": "archived",
        }
        message = f"Document archived as {doc_type.value}."

    return RouteResult(destination=destination, output=output, message=message)

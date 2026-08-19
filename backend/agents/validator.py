from backend.models import DocumentType, ExtractedData, ValidationResult
from backend.schemas.invoice import InvoiceSchema
from backend.schemas.contract import ContractSchema
from backend.schemas.receipt import ReceiptSchema
from pydantic import ValidationError

SCHEMA_MAP = {
    DocumentType.INVOICE: InvoiceSchema,
    DocumentType.CONTRACT: ContractSchema,
    DocumentType.RECEIPT: ReceiptSchema,
}


async def validate_extracted(extracted: ExtractedData) -> ValidationResult:
    schema_class = SCHEMA_MAP.get(extracted.document_type)

    if not schema_class:
        return ValidationResult(
            is_valid=True,
            validated_data=extracted.fields,
            warnings=["No strict schema available for this document type — raw extraction returned."],
        )

    try:
        validated = schema_class(**extracted.fields)
        validated_dict = validated.model_dump(exclude_none=True)

        warnings = []
        if extracted.document_type == DocumentType.INVOICE:
            if not validated_dict.get("total_amount"):
                warnings.append("Total amount not found — manual review recommended.")
            if not validated_dict.get("vendor_name"):
                warnings.append("Vendor name missing.")

        return ValidationResult(
            is_valid=True,
            validated_data=validated_dict,
            warnings=warnings,
        )

    except ValidationError as e:
        errors = [f"{err['loc']}: {err['msg']}" for err in e.errors()]
        return ValidationResult(
            is_valid=False,
            validated_data=extracted.fields,
            errors=errors,
        )

from pydantic import BaseModel, Field
from typing import Any, Optional
from enum import Enum


class DocumentType(str, Enum):
    INVOICE = "invoice"
    CONTRACT = "contract"
    RECEIPT = "receipt"
    REPORT = "report"
    EMAIL = "email"
    UNKNOWN = "unknown"


class ClassificationResult(BaseModel):
    document_type: DocumentType
    confidence: float = Field(ge=0.0, le=1.0)
    reasoning: str


class ExtractedData(BaseModel):
    document_type: DocumentType
    fields: dict[str, Any]
    raw_text_preview: str


class ValidationResult(BaseModel):
    is_valid: bool
    validated_data: dict[str, Any]
    errors: list[str] = []
    warnings: list[str] = []


class RouteResult(BaseModel):
    destination: str
    output: dict[str, Any]
    message: str


class ProcessingStep(BaseModel):
    agent: str
    status: str
    result: Optional[Any] = None
    error: Optional[str] = None


class ProcessingResult(BaseModel):
    filename: str
    steps: list[ProcessingStep] = []
    final_output: Optional[dict[str, Any]] = None
    success: bool = False

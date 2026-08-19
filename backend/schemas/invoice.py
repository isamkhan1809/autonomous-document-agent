from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import date


class LineItem(BaseModel):
    description: str
    quantity: Optional[float] = None
    unit_price: Optional[float] = None
    total: Optional[float] = None


class InvoiceSchema(BaseModel):
    invoice_number: Optional[str] = Field(None, description="Invoice ID or number")
    vendor_name: Optional[str] = Field(None, description="Name of the vendor/supplier")
    vendor_address: Optional[str] = None
    client_name: Optional[str] = Field(None, description="Name of the client/customer")
    issue_date: Optional[str] = None
    due_date: Optional[str] = None
    line_items: list[LineItem] = []
    subtotal: Optional[float] = None
    tax: Optional[float] = None
    total_amount: Optional[float] = None
    currency: str = "GBP"
    payment_terms: Optional[str] = None
    notes: Optional[str] = None

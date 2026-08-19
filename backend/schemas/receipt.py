from pydantic import BaseModel, Field
from typing import Optional


class ReceiptSchema(BaseModel):
    merchant_name: Optional[str] = None
    merchant_address: Optional[str] = None
    transaction_date: Optional[str] = None
    transaction_time: Optional[str] = None
    items: list[dict] = []
    subtotal: Optional[float] = None
    tax: Optional[float] = None
    tip: Optional[float] = None
    total_amount: Optional[float] = None
    currency: str = "GBP"
    payment_method: Optional[str] = None
    receipt_number: Optional[str] = None

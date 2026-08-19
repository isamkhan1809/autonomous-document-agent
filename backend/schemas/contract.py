from pydantic import BaseModel, Field
from typing import Optional


class ContractSchema(BaseModel):
    contract_title: Optional[str] = None
    party_a: Optional[str] = Field(None, description="First party name")
    party_b: Optional[str] = Field(None, description="Second party name")
    effective_date: Optional[str] = None
    expiry_date: Optional[str] = None
    contract_value: Optional[float] = None
    currency: str = "GBP"
    governing_law: Optional[str] = None
    key_obligations: list[str] = []
    termination_clause: Optional[str] = None
    confidentiality: Optional[bool] = None
    auto_renewal: Optional[bool] = None

from decimal import Decimal
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, field_serializer

class OperationType(str, Enum):
    DEPOSIT = 'DEPOSIT'
    WITHDRAW = 'WITHDRAW'

    
class WalletOperationRequest(BaseModel):
    operation_type: OperationType
    amount: Decimal


class WalletResponse(BaseModel):
    id: UUID
    balance: Decimal    
    model_config = ConfigDict(from_attributes=True)


    @field_serializer('balance')
    def serialize_balance(self, value: Decimal) -> float:
        return float(value)
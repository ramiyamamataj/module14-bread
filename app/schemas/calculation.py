import uuid
from datetime import datetime
from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, ConfigDict, Field, field_validator


class CalculationType(str, Enum):
    add = "add"
    sub = "sub"
    multiply = "multiply"
    divide = "divide"


class CalculationCreate(BaseModel):
    type: CalculationType
    inputs: List[float] = Field(..., min_length=2)

    @field_validator("inputs")
    @classmethod
    def validate_inputs(cls, values: List[float], info):
        if len(values) < 2:
            raise ValueError("At least two numeric operands are required")
        calc_type = info.data.get("type")
        if calc_type == CalculationType.divide and any(v == 0 for v in values[1:]):
            raise ValueError("Cannot divide by zero")
        return values


class CalculationUpdate(BaseModel):
    type: Optional[CalculationType] = None
    inputs: Optional[List[float]] = Field(default=None, min_length=2)

    @field_validator("inputs")
    @classmethod
    def validate_update_inputs(cls, values: Optional[List[float]], info):
        if values is not None and len(values) < 2:
            raise ValueError("At least two numeric operands are required")
        calc_type = info.data.get("type")
        if values is not None and calc_type == CalculationType.divide and any(v == 0 for v in values[1:]):
            raise ValueError("Cannot divide by zero")
        return values


class CalculationRead(BaseModel):
    id: uuid.UUID
    type: str
    inputs: List[float]
    result: float
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

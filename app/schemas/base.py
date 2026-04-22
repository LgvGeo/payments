from typing import Self

from pydantic import BaseModel

from app.db.base import Base


class Schema(BaseModel):
    @classmethod
    def from_db(cls, model: Base) -> Self:
        return cls.model_validate(model, from_attributes=True)

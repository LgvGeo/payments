from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase, registry

metadata = MetaData()
registry_ = registry(metadata=metadata)


class Base(DeclarativeBase):
    registry = registry_

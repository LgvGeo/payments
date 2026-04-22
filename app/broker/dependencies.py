from typing import Annotated

from faststream import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import session_dep

DBSessionDep = Annotated[AsyncSession, Depends(session_dep)]

import uuid
from decimal import Decimal
from sqlalchemy import Numeric
from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column as mp

class Wallet(Base):
    __tablename__ = 'wallets'

    id: Mapped[uuid.UUID] = mp(
        primary_key=True,
        default=uuid.uuid4
    )

    balance: Mapped[Decimal] = mp(
        Numeric(precision=18, scale=2),
        nullable=False,
        default=0
    )
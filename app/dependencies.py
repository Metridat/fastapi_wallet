from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

from app.services.wallet import WalletService
from app.database import get_async_db


def get_wallet_service(db: AsyncSession = Depends(get_async_db)) -> WalletService:
    return WalletService(db)         



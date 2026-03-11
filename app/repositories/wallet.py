from decimal import Decimal
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.wallet_model import Wallet

class WalletRepository:

    def __init__(self, db: AsyncSession) -> None:
        self.db = db


    async def get_by_id(self, wallet_id: UUID) -> Wallet | None:
        return await self.db.scalar(select(Wallet).where(Wallet.id == wallet_id))

    async def get_by_id_for_update(self, wallet_id: UUID) -> Wallet | None:
        return await self.db.scalar(
            select(Wallet).where(Wallet.id == wallet_id).with_for_update()
        )
    
    async def update_balance(self, wallet: Wallet, amount: Decimal) -> Wallet | None:
        wallet.balance += amount
        return wallet
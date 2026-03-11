from decimal import Decimal
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.wallet import WalletRepository
from app.schemas.wallet_schema import OperationType


class WalletService:

    def __init__(self, db: AsyncSession) -> None:
        self.repo = WalletRepository(db)
        self.db = db

    async def get_balance(self, wallet_id: UUID):
        return await self.repo.get_by_id(wallet_id)

    async def perform_operation(
        self, wallet_id: UUID, operation_type: OperationType, amount: Decimal
    ):
        wallet = await self.repo.get_by_id_for_update(wallet_id)
        if wallet is None:
            return None
        if operation_type == OperationType.WITHDRAW:
            if wallet.balance < amount:
                raise ValueError("Insufficient funds")
            amount = -amount

        await self.repo.update_balance(wallet, amount)

        await self.db.commit()
        await self.db.refresh(wallet)
        return wallet

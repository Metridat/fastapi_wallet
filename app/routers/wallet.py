from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status


from app.dependencies import get_wallet_service
from app.schemas.wallet_schema import WalletOperationRequest, WalletResponse
from app.services.wallet import WalletService


router = APIRouter(
    prefix='/api/v1/wallets',
    tags=['wallets']
)

@router.get('/{wallet_id}', response_model=WalletResponse)
async def get_balance(
    wallet_id: UUID,
    service: WalletService = Depends(get_wallet_service)
):
    wallet = await service.get_balance(wallet_id)
    if wallet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Wallet not found'
        )
    return wallet


@router.post('/{wallet_id}/operation', response_model=WalletResponse)
async def perform_operation(
    wallet_id: UUID,
    request: WalletOperationRequest,
    service: WalletService = Depends(get_wallet_service)
):
    try:
        wallet = await service.perform_operation(
            wallet_id=wallet_id,
            operation_type=request.operation_type,
            amount=request.amount
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )    

    if wallet is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Wallet not found'
        )
    return wallet
from tests.conftest import AsyncSessionTest
import uuid
from decimal import Decimal

import pytest
from httpx import AsyncClient
from sqlalchemy import insert

from app.models.wallet_model import Wallet


pytestmark = pytest.mark.asyncio


async def test_get_wallet_not_found(client: AsyncClient):
    random_id = uuid.uuid4()
    response = await client.get(f"/api/v1/wallets/{random_id}")
    assert response.status_code == 404


async def test_get_wallet_success(client: AsyncClient):
    wallet_id = uuid.uuid4()
    async with AsyncSessionTest.begin() as conn:
        await conn.execute(
            insert(Wallet).values(id=wallet_id, balance=Decimal("1000.00"))
        )
    response = await client.get(f"/api/v1/wallets/{wallet_id}")
    assert response.status_code == 200
    assert float(response.json()["balance"]) == 1000.00


async def test_deposit(client: AsyncClient):
    wallet_id = uuid.uuid4()
    async with AsyncSessionTest.begin() as conn:
        await conn.execute(
            insert(Wallet).values(id=wallet_id, balance=Decimal("1000.00"))
        )
    response = await client.post(
        f"/api/v1/wallets/{wallet_id}/operation",
        json={"operation_type": "DEPOSIT", "amount": "500.00"}
    )
    assert response.status_code == 200
    assert float(response.json()["balance"]) == 1500.00


async def test_withdraw(client: AsyncClient):
    wallet_id = uuid.uuid4()
    async with AsyncSessionTest.begin() as conn:
        await conn.execute(
            insert(Wallet).values(id=wallet_id, balance=Decimal("1000.00"))
        )
    response = await client.post(
        f"/api/v1/wallets/{wallet_id}/operation",
        json={"operation_type": "WITHDRAW", "amount": "500.00"}
    )
    assert response.status_code == 200
    assert float(response.json()["balance"]) == 500.00


async def test_withdraw_insufficient_funds(client: AsyncClient):
    wallet_id = uuid.uuid4()
    async with AsyncSessionTest.begin() as conn:
        await conn.execute(
            insert(Wallet).values(id=wallet_id, balance=Decimal("100.00"))
        )
    response = await client.post(
        f"/api/v1/wallets/{wallet_id}/operation",
        json={"operation_type": "WITHDRAW", "amount": "500.00"}
    )
    assert response.status_code == 400


async def test_invalid_operation_type(client: AsyncClient):
    random_id = uuid.uuid4()
    response = await client.post(
        f"/api/v1/wallets/{random_id}/operation",
        json={"operation_type": "INVALID", "amount": "100.00"}
    )
    assert response.status_code == 422